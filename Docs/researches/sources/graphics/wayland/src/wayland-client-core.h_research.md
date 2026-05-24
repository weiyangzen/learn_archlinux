# Research: sources/graphics/wayland/src/wayland-client-core.h

Source group: `group-022261-a6b57328da16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/wayland/src/.gitignore`
- **Purpose:** Excludes generated artifacts in `src/` from VCS.
- **Important symbols/configuration:** `*.dtd.embed`, `/wayland-version.h`.
- **Dependencies:** Build pipeline generates these files (`embed.py`, Meson `configure_file`).
- **Integration role:** Keeps tree clean when scanner/headers are generated locally.
- **Risks:** If generation paths change, ignore rules can become stale and leak generated files into commits.
- **Study notes:** Match this with `meson.build` custom/configured outputs.

### `sources/graphics/wayland/src/connection.c`
- **Purpose:** Core wire transport and message marshalling layer (bytes + FD passing + closure encode/decode).
- **Important symbols/configuration:**  
  `wl_connection`, ring buffer helpers, `MAX_FDS_OUT`, `WL_BUFFER_DEFAULT_MAX_SIZE`, `wl_connection_{read,flush,queue,write}`, `wl_closure_{marshal,demarshal,send,queue,invoke,destroy}`, signature parsing (`get_next_argument`, `arg_count_for_signature`), `wl_check_env_token`.
- **Dependencies:** POSIX sockets (`sendmsg/recvmsg`, SCM_RIGHTS), `wayland-os` CLOEXEC helpers, `libffi` for dynamic dispatch, internal map/object/message types from `wayland-private.h`.
- **Integration role:** Shared private substrate used by both client and server sides for protocol framing, object argument resolution, and FD lifecycle.
- **Risks:**  
  FD ownership is subtle (dup/close paths, overflow close-on-drop behavior).  
  Buffer growth/limits can fail with `E2BIG`/`EOVERFLOW`.  
  Signature mismatch can corrupt dispatch or trigger aborts.
- **Study notes:** Track lifecycle in order: `marshal -> copy_fds -> serialize -> queue/flush` and `read -> demarshal -> lookup -> invoke/dispatch`.

### `sources/graphics/wayland/src/embed.py`
- **Purpose:** Tiny build utility to emit binary file contents as a C `static const char[]`.
- **Important symbols/configuration:** CLI form `embed.py <filename> <ident>`.
- **Dependencies:** Python 3 stdlib only.
- **Integration role:** Used in scanner build to embed `wayland.dtd` into generated header.
- **Risks:** No escaping concerns since output is hex bytes; but output can be large and increases compile unit size.
- **Study notes:** Output format is intentionally simple and deterministic for Meson `custom_target(capture: true)`.

### `sources/graphics/wayland/src/event-loop.c`
- **Purpose:** Server-side event loop abstraction over `epoll`, including fd events, timers, signals, idle jobs, and re-check sources.
- **Important symbols/configuration:**  
  `wl_event_loop`, `wl_event_source`, `wl_timer_heap`, `wl_event_loop_dispatch`, `wl_event_loop_add_{fd,timer,signal,idle}`, `wl_event_source_{fd_update,remove,check}`.
- **Dependencies:** Linux APIs (`epoll`, `timerfd`, `signalfd`), `timespec-util.h`, Wayland list/signal internals.
- **Integration role:** Central dispatcher for compositor/server runtime; ensures timer ordering and cleanup sequencing.
- **Risks:**  
  Timer heap invariants (`heap_idx`, arm/disarm) are correctness-critical.  
  Misuse of `wl_event_source_remove` timing can cause undefined behavior for idle callbacks.  
  Error returns from source dispatch are mostly logged, not propagated deeply.
- **Study notes:** Understand dispatch order: idle-before-wait, timer batch, fd dispatch, destroy list, idle again, post-dispatch check loop.

### `sources/graphics/wayland/src/meson.build`
- **Purpose:** Build graph for scanner tool, internal static libs, generated protocol headers/code, and client/server shared libs.
- **Important symbols/configuration:**  
  Options gate: must enable `scanner` or `libraries`.  
  `wayland-version.h` generation.  
  `wayland_private` static lib (`connection.c`, `wayland-os.c`).  
  `wayland-scanner` custom target flow, DTD embedding, pkg-config metadata, cross-build scanner selection.
- **Dependencies:** `expat`, optional `libxml-2.0`, `ffi`, `epoll`, `rt`, optional `m` and threads.
- **Integration role:** Connects source modules to installable artifacts (`libwayland-client`, `libwayland-server`, headers, scanner binary).
- **Risks:** Option/cross-build matrix complexity; scanner/tool mismatch can break header/code generation in cross environments.
- **Study notes:** Follow `wayland_scanner_for_build` decision logic; it drives all protocol-generated files.

### `sources/graphics/wayland/src/scanner.c`
- **Purpose:** Protocol XML parser + C code generator for client/server headers and marshalling metadata/code.
- **Important symbols/configuration:**  
  Modes: `client-header`, `server-header`, `enum-header`, `private-code`, `public-code`.  
  Optional strict DTD validation (`-s`) with embedded DTD (`HAVE_LIBXML`).  
  AST-like structs: `protocol/interface/message/arg/enumeration/entry`.  
  Emit paths: `emit_header`, `emit_enum_header`, `emit_code`.
- **Dependencies:** Expat (required parse engine), libxml2 (optional DTD verify), `wayland-util` lists/arrays.
- **Integration role:** Produces generated protocol headers/C consumed by both client/server libraries and downstream projects.
- **Risks:**  
  Codegen correctness depends on XML/schema validation and identifier validation.  
  Complex rules around `new_id`, nullable args, enum references, since/deprecated versions can fail generation hard.  
  Large character data buffer is fixed-size (overflow exits).
- **Study notes:** Read in phases: parse callbacks -> semantic validation -> emitters; this file is both compiler frontend and backend.

### `sources/graphics/wayland/src/timespec-util.h`
- **Purpose:** Inline helpers for `timespec` arithmetic/conversion and protocol encoding.
- **Important symbols/configuration:** `timespec_{add,sub,add_msec,to_msec,to_usec,to_proto,from_proto,sub_saturate}`, `NSEC_PER_SEC`.
- **Dependencies:** libc `time.h`, integer types, assertions.
- **Integration role:** Shared utility for timeout/deadline math in event and client dispatch paths.
- **Risks:** Arithmetic edge cases and normalization are easy to get wrong; callers must ensure non-negative/normalized values where required.
- **Study notes:** Check assumptions around saturating behavior and conversion truncation (always floor).

### `sources/graphics/wayland/src/wayland-client-core.h`
- **Purpose:** Public core client API declarations (display/proxy/queue lifecycle, dispatch, marshaling, read/flush API).
- **Important symbols/configuration:**  
  Opaque types `wl_proxy`, `wl_display`, `wl_event_queue`; `WL_MARSHAL_FLAG_DESTROY`; full dispatch/read/prepare APIs.
- **Dependencies:** `wayland-util.h`, generated `wayland-version.h`, forward `struct timespec`.
- **Integration role:** Stable consumer-facing ABI surface used by applications/toolkits/bindings.
- **Risks:** API misuse can deadlock (prepare_read/read/cancel contract) or race (queue assignment without wrappers).
- **Study notes:** Treat this as contract; implementation details live mainly in `wayland-client.c`.

### `sources/graphics/wayland/src/wayland-client.c`
- **Purpose:** Full implementation of client-side connection, proxy/object map management, event queues, marshaling, dispatch, and thread coordination.
- **Important symbols/configuration:**  
  `wl_display`, `wl_proxy`, `wl_event_queue` internals; zombie object handling; `wl_proxy_marshal_*`; queue dispatch/read APIs; wrapper proxy APIs; debug via `WAYLAND_DEBUG`, `NO_COLOR`, `FORCE_COLOR`.
- **Dependencies:** `connection.c` APIs, `wayland-os` socket helpers, pthread mutex/cond, poll/ppoll, protocol listener for `wl_display`.
- **Integration role:** Primary runtime for Wayland clients; bridges application API to wire protocol.
- **Risks:**  
  Concurrency protocol is strict (`prepare_read`/`read_events`/`cancel_read`).  
  Proxy lifetime/refcount + zombie bookkeeping is subtle; mistakes risk UAF/leaks.  
  Partial reads, oversize message guard, and EPIPE handling affect robustness.
- **Study notes:** Follow three critical flows: connect/init, marshal/send, read/queue/dispatch with locks.

### `sources/graphics/wayland/src/wayland-client.h`
- **Purpose:** Convenience umbrella header for client core + generated client protocol.
- **Important symbols/configuration:** Includes `wayland-client-core.h` and `wayland-client-protocol.h`; warning discourages use in favor of core header.
- **Dependencies:** Generated protocol header must exist.
- **Integration role:** Backward-compatible include path for users wanting both API and protocol symbols.
- **Risks:** Pulls larger surface than needed; tighter coupling to generated protocol content.
- **Study notes:** Prefer `wayland-client-core.h` in library code requiring only core ABI.

### `sources/graphics/wayland/src/wayland-os.c`
- **Purpose:** OS abstraction layer for CLOEXEC-safe fd/socket/syscall operations with platform fallbacks.
- **Important symbols/configuration:**  
  `wl_os_socket_cloexec`, `wl_os_dupfd_cloexec`, `wl_os_recvmsg_cloexec`, `wl_os_epoll_create_cloexec`, `wl_os_accept_cloexec`, `wl_os_socket_peercred`, `wl_os_mremap_maymove`.
- **Dependencies:** POSIX/Linux/FreeBSD syscalls; compile-time feature macros from `config.h`.
- **Integration role:** Hardens fd hygiene and portability used by connection/event-loop/server/client layers.
- **Risks:** Fallback paths rely on errno semantics and manual cloexec setting; ancillary FD handling must avoid descriptor leaks.
- **Study notes:** Review conditional branches per platform macro to understand runtime behavior on non-Linux systems.

### `sources/graphics/wayland/src/wayland-os.h`
- **Purpose:** Public/internal declarations for `wayland-os.c` helpers and compatibility macros.
- **Important symbols/configuration:** Function prototypes plus Linux fallback macro defs (`SOCK_CLOEXEC`, `F_DUPFD_CLOEXEC`, `MSG_CMSG_CLOEXEC`).
- **Dependencies:** socket/types headers.
- **Integration role:** Shared include for modules needing low-level safe syscall wrappers.
- **Risks:** Consumers should not bypass these wrappers or lose CLOEXEC safety guarantees.
- **Study notes:** Comments clearly mark some symbols as test/internal plumbing.

### `sources/graphics/wayland/src/wayland-private.h`
- **Purpose:** Internal shared header for non-public Wayland runtime internals and cross-module contracts.
- **Important symbols/configuration:**  
  Object/map/closure structures; constants (`WL_CLOSURE_MAX_ARGS`, buffer defaults, ID ranges); argument type enums; internal APIs for map, connection, closure, logging.
- **Dependencies:** `wayland-util.h`, std headers.
- **Integration role:** Glue between `connection.c`, `wayland-client.c`, server code, and utility modules.
- **Risks:** Changes here have broad blast radius across private ABI; many invariants are implicit (IDs, flags bit sharing, buffer guarantees).
- **Study notes:** This is the best index of core internal concepts; map/closure/connection APIs define most internal boundaries.

