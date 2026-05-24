# Research: sources/base-system/networkmanager/src/libnm-glib-aux/nm-shared-utils.h

Source group: `group-004038-b9879e2e819a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/libnm-glib-aux/nm-shared-utils.h`

**Purpose**
- Central utility header for `libnm-glib-aux`: shared low-level helpers, type definitions, macros, and function declarations used across NetworkManager code.
- Provides consistency wrappers around GLib/GObject/GIO, networking types, parsing, error handling, container handling, and event-loop integration.

**Important symbols / configuration**
- Optional/typed enums: `NMOptionBool`, `NMPortKind`, `NMLinkType`, `NMUtilsError`, `NMUtilsIfaceType`, multiple flag enums for split/escape/UTF-8 behavior.
- Compile-time behavior knobs:
  - `NM_MORE_ASSERTS` gates expensive assertions (for example `NM_ASSERT_ON_MAIN_THREAD` and escape assertions).
  - `_NM_CC_SUPPORT_GENERIC` affects `_NM_INT_LE_MAXINT32` implementation.
  - `G_STATIC_ASSERT(sizeof(int) == sizeof(gint32))` hard assumption.
- Core utility clusters:
  - Link/hardware/IP helpers: `NMEtherAddr`, IPv6 IID/token conversion, hex/bin conversion.
  - String/token processing: `nm_strsplit_set_full`, escaped-token APIs, quoted split, UTF-8 safe escape/unescape.
  - Error wrappers: `nm_utils_error_*`, lazy `GError` helpers, domain-specific error codes with ordering semantics.
  - GLib wrappers: `GBytes`, `GVariant`, `GArray`, `GPtrArray`, `GHashTable`, `GSource`, `GMainContext`, `GTask`.
  - Macro generators: enum/flags-to-string, DBus info struct builders, lookup table binary-search generators.
  - Process/path/system helpers: `/proc` state parsing, hostname/sysctl helpers, fd poll/read loops.

**Dependencies**
- Heavy GLib/GObject/GIO/GVariant surface area.
- Networking/system headers/types (`netinet/in.h`, `in6_addr`, `AF_INET/AF_INET6`, `pid_t`, `/proc` semantics).
- Internal NM macro ecosystem (`nm_assert`, `NM_IN_SET`, cleanup macros, thread-local utilities).

**Integration role**
- Acts as a foundational “contract” layer: common ownership patterns, null-safe wrappers, comparators, parsing rules, and async/event-loop conventions reused across modules.
- Reduces duplicated boilerplate and aligns behavior for logging, error modeling, property setting, and variant marshalling.

**Risks / sharp edges**
- Very macro-dense API: type/side-effect mistakes can compile but behave unexpectedly.
- Several APIs are intentionally “unsafe”/low-level (`*_unsafe`, array pointer math, sentinel sources) and require strict caller discipline.
- Semantics are partly encoded in comments and ordering (notably `NMUtilsError` code ranking), so refactors can silently change behavior.
- Mixed inline/declaration-only design means true behavior often lives in `.c` files; reading header alone can mislead on runtime details.

**Study notes**
- Map each major declaration group to its implementation file before deep changes.
- Prioritize understanding escaped-token and UTF-8 escape/unescape rules; they are subtle and reused broadly.
- Validate assumptions around thread/main-context ownership and source lifecycle when touching async code.

---

## `sources/base-system/networkmanager/src/libnm-glib-aux/nm-str-buf.h`

**Purpose**
- Defines `NMStrBuf`, a mutable buffer abstraction similar to `GString`, with explicit support for secure memory clearing (`nm_explicit_bzero`) when configured.
- Optimized for incremental building of strings/binary chunks with controlled allocation behavior.

**Important symbols / configuration**
- `NMStrBuf` fields/invariants:
  - Buffer pointer, logical `len`, allocated size, flags `_priv_do_bzero_mem` and `_priv_malloced`.
  - `_nm_str_buf_assert()` enforces invariants.
- Initialization paths:
  - Heap: `NM_STR_BUF_INIT`.
  - Stack/array-backed: `NM_STR_BUF_INIT_A`, `NM_STR_BUF_INIT_ARR`.
- Growth and mutation:
  - `_nm_str_buf_ensure_size`, `nm_str_buf_maybe_expand`, `nm_str_buf_set_size`, `nm_str_buf_erase`.
  - Append APIs for chars, bytes, UTF-8 codepoints, formatted output.
- Finalization/lifecycle:
  - `nm_str_buf_get_str` ensures temporary NUL terminator.
  - `nm_str_buf_finalize` transfers ownership, handling stack-backed vs heap-backed storage.
  - `nm_str_buf_destroy`, `nm_auto_str_buf`.
- Security-sensitive behavior:
  - Optional zeroing on shrink/reset/destroy/finalize copy paths when `_priv_do_bzero_mem` is true.

**Dependencies**
- Includes `nm-shared-utils.h` and `nm-secret-utils.h`.
- Uses GLib allocation/utilities and UTF-8 helpers.

**Integration role**
- Shared builder used where code needs efficient staged construction while optionally guaranteeing sensitive data cleanup.
- Bridges binary-safe accumulation with string-oriented APIs (including escaped token appends).

**Risks / sharp edges**
- Intermediate buffer is not always NUL-terminated; callers must use `nm_str_buf_get_str()`/`finalize()` when C-string semantics are required.
- Stack-backed initialization plus finalize paths are subtle; ownership and zeroing behavior must be preserved.
- `_priv_*` fields are intentionally internal; external mutation can violate invariants and corrupt memory.

**Study notes**
- When auditing callers, check whether they rely on implicit NUL termination incorrectly.
- Verify security-critical call sites set `do_bzero_mem` appropriately.
- Trace all finalize/destroy paths for ownership correctness and zeroization guarantees.

