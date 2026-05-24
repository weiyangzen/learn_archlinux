# Research: sources/base-system/lvm2/libdaemon/client/daemon-client.c

Source group: `group-003837-87c832f9123f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/lvm2/libdaemon/client/Makefile.in`
- **Purpose:** Builds the client-side `libdaemon` static library.
- **Important symbols/configuration:**
  - `LIB_STATIC = libdaemonclient.a`
  - `SOURCES = daemon-io.c config-util.c daemon-client.c`
  - Includes shared build template: `$(top_builddir)/make.tmpl`
- **Dependencies:** Autotools substitution vars (`@srcdir@`, `@top_srcdir@`, `@top_builddir@`), common project make template.
- **Integration role:** Defines this directory’s compilation unit and links core client transport + config helpers into one archive consumed by higher LVM/libdaemon code.
- **Risks:** Static-only output here may hide ABI drift until link time in downstream consumers.
- **Study notes:** Start dependency tracing from `make.tmpl` to understand flags/macros affecting all three sources.

## FILE: `sources/base-system/lvm2/libdaemon/client/config-util.c`
- **Purpose:** Utility layer for request/reply text buffering and `dm_config_tree` construction/comparison/mutation.
- **Important symbols/configuration:**
  - Buffer API: `buffer_append_vf`, `buffer_append_f`, `buffer_append`, `buffer_realloc`, `buffer_line`, `buffer_init`, `buffer_destroy`
  - Config mutation/build helpers: `set_flag`, `chain_node`, `make_config_node`, `make_text_node`, `make_int_node`, `config_make_nodes[_v]`
  - Parsing helper: `config_tree_from_string_without_dup_node_check`
  - Diff/comparison: `compare_value`, `compare_config`, `_close_enough`
  - Format contract in varargs builders: expects entries like `"key = %s"` / `"key = " FMTd64` / `%t`; hard-rejects plain `%d`.
- **Dependencies:** `daemon-io.h`; libdevmapper config APIs (`dm_config_*`), pool alloc (`dm_pool_strdup`), logging (`log_error`), util macros (`return_NULL`, `FMTd64`), libc `fabs/DBL_EPSILON`.
- **Integration role:** Shared serialization and config-tree manipulation backend used by client request creation and reply parsing path.
- **Risks:**
  - `set_flag` assumes string semantics in list values; weak type validation.
  - Float comparison uses `DBL_EPSILON` absolute tolerance only; can misbehave for large-magnitude floats.
  - Recursive `compare_value/config` can grow stack with very deep trees.
  - `config_tree_from_string_without_dup_node_check` explicitly disables duplicate-node checks; parser accepts potentially ambiguous input.
- **Study notes:** Track call sites of `%t` cloning and duplicate-node parsing to assess trust boundaries and possible malformed-input behavior.

## FILE: `sources/base-system/lvm2/libdaemon/client/config-util.h`
- **Purpose:** Public declarations for buffer and config helper routines.
- **Important symbols/configuration:**
  - `struct buffer { int allocated; int used; char *mem; }`
  - Prototypes for buffer lifecycle, vararg append/build helpers, config tree/node helpers, and comparators.
- **Dependencies:** `libdm/libdevmapper.h`, `stdarg.h`, `stdint.h`.
- **Integration role:** Shared interface included by both transport (`daemon-io`) and request logic (`daemon-client`).
- **Risks:** Manual memory ownership across API boundaries (`buffer_destroy`, tree destroy) requires strict caller discipline.
- **Study notes:** Use as canonical map of client utility surface before reading implementations.

## FILE: `sources/base-system/lvm2/libdaemon/client/daemon-client.c`
- **Purpose:** High-level synchronous Unix-socket client for daemon RPC-style request/reply.
- **Important symbols/configuration:**
  - Connection lifecycle: `daemon_open`, `daemon_close`
  - Messaging: `daemon_send`, `daemon_send_simple[_v]`
  - Request object lifecycle: `daemon_request_make`, `daemon_request_extend[_v]`, `daemon_request_destroy`
  - Reply cleanup: `daemon_reply_destroy`
  - Handshake: sends `"hello"` and validates `response`, `protocol`, `version`.
- **Dependencies:** `daemon-io` for framed I/O; `config-util` for buffer and config nodes; libdevmapper config read/write (`dm_config_write_node`, parse helpers), logging, Unix socket syscalls.
- **Integration role:** Main orchestrator that converts structured requests to wire format, performs framed transport, parses reply tree, and exposes typed reply access via header inlines.
- **Risks:**
  - Fully synchronous/blocking I/O path; stalled daemon blocks caller.
  - `daemon_info.autostart` is documented but not implemented in this file, so caller expectations depend on external logic.
  - Protocol/version mismatch handling is strict; compatibility changes can cause hard failures.
  - Error propagation mixes `errno` and parsed reply error values; consumers must handle both carefully.
- **Study notes:** Follow `daemon_send` branches for two request modes: raw-buffer passthrough vs `cft` serialization.

## FILE: `sources/base-system/lvm2/libdaemon/client/daemon-client.h`
- **Purpose:** Public client API and data structures for daemon communication.
- **Important symbols/configuration:**
  - Types: `daemon_handle`, `daemon_info`, `daemon_request`, `daemon_reply`
  - API: open/send/simple-send/request-build/cleanup/close
  - Inline reply extractors: `daemon_reply_int`, `daemon_reply_str`
  - Contract docs for request composition and synchronous behavior.
- **Dependencies:** `config-util.h` and libdevmapper config tree APIs.
- **Integration role:** Stable interface consumed by higher-level LVM components to perform daemon transactions.
- **Risks:** API passes structs by value (including pointers); misuse can cause double-free or stale-pointer issues if lifecycle rules are ignored.
- **Study notes:** The comments define wire-level request shape and are useful for reverse-engineering protocol grammar.

## FILE: `sources/base-system/lvm2/libdaemon/client/daemon-io.c`
- **Purpose:** Low-level framed socket I/O primitives with retry loops and delimiter protocol.
- **Important symbols/configuration:**
  - Message framing delimiter: trailing `"\n##\n"` on writes, required on reads.
  - Safety limit: `DAEMON_MAX_MSG_SIZE` (16 MiB) in `buffer_read`.
  - APIs: `buffer_read`, `buffer_write`
  - Retry policy for transient errors: `EAGAIN`, `EINTR`, `EIO` with `poll(..., -1)`.
- **Dependencies:** `daemon-io.h`, libc/syscalls (`read`, `write`, `poll`, errno).
- **Integration role:** Transport foundation used by `daemon-client` for blocking send/receive of one complete logical message.
- **Risks:**
  - Infinite wait potential due to blocking `poll` timeout `-1`.
  - Delimiter-based framing assumes payload cannot end with ambiguous unescaped delimiter sequence.
  - On read overflow (`>16 MiB`) returns `EOVERFLOW`; callers must surface this clearly.
- **Study notes:** This is the key place for timeout/DoS hardening if client responsiveness requirements change.

## FILE: `sources/base-system/lvm2/libdaemon/client/daemon-io.h`
- **Purpose:** Header for framed daemon I/O primitives.
- **Important symbols/configuration:** Declares `buffer_read` and `buffer_write`; includes `config-util.h` for `struct buffer`.
- **Dependencies:** Shared buffer type from config utility layer.
- **Integration role:** Thin boundary between transport internals and higher-level daemon client logic.
- **Risks:** No timeout/cancellation parameters in API; behavior is always blocking by implementation.
- **Study notes:** Minimal surface; real semantics are entirely in `daemon-io.c`, so treat this header as contract stub.

