# Research: sources/base-system/systemd/src/libsystemd/sd-json/json-internal.h

Source group: `group-008709-c46ba946f84e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/libsystemd/sd-json/json-internal.h`
- **Purpose:** Private parser-facing header for sd-json internals; not for normal consumers.
- **Important symbols/configuration:** `JsonValue` union for scalar token payloads; `JSON_VALUE_NULL`; magic `sd_json_variant*` sentinels for common constants/empties; token enum (`JSON_TOKEN_*`); `json_tokenize(...)` prototype.
- **Dependencies:** `sd-forward.h` types, compile-time assertions (`assert_cc`), errno constants (`-EINVAL`).
- **Integration role:** Shared contract between tokenizer/parser implementation and tests; sentinel variants reduce allocations for frequent literals.
- **Risks:** Relies on low-address pointer sentinels (`<4096`) and allocator/page-zero assumptions; dual representation (magic vs heap variant) can create subtle equality/lifetime edge cases if conversion paths are inconsistent.
- **Study notes:** Track where magic variants are normalized/refcounted; verify token/value coupling (e.g., integer vs unsigned vs real) at parser boundaries.

### `sources/base-system/systemd/src/libsystemd/sd-json/json-stream.c`
- **Purpose:** Transport engine for delimiter-framed JSON over fds, with buffering, polling/event-loop integration, optional SCM_RIGHTS passing, timeout handling, and peer credential helpers.
- **Important symbols/configuration:** defaults (`BUFFER_MAX` 16 MiB, `READ_SIZE` 64 KiB, `QUEUE_MAX` 64 Ki items); `JsonStreamQueueItem`; delimiter handling (`NULL` => NUL); phase-aware event selection; connect-in-progress flag; bounded reads; sensitive-buffer wiping; fd-passing toggles.
- **Dependencies:** POSIX I/O (`poll/ppoll`, `recv/send/sendmsg`, `recvmsg`, `fstat`, `socket/connect`), `sd-event`, and many systemd utility helpers (`fd-util`, `socket-util`, `memory-util`, `process-util`, `time-util`, etc.).
- **Integration role:** Core reusable transport used by higher-level protocols (notably varlink/QMP-style JSON messaging); consumer supplies phase/dispatch callbacks and drives state machine around `read/write/parse/wait`.
- **Risks:**  
  - Parse failure is treated as unrecoverable for buffered input (buffer dropped).  
  - FD/message boundary correctness depends on queueing rules; especially important for `SOCK_SEQPACKET`/`SOCK_DGRAM`.  
  - Async `connect()` state must be honored to avoid premature I/O attempts.  
  - SCM truncation (`MSG_CTRUNC`) intentionally drops fds but keeps bytes, shifting error handling to upper layer.  
  - Memory pressure/DoS possible if limits are raised or delimiters never arrive.
- **Study notes:** Understand lifecycle as `init -> attach/connect -> enqueue/write/read/parse -> should_disconnect -> done`; timeout applies only in `JSON_STREAM_PHASE_AWAITING_REPLY`; event prepare callback re-arms timeout and adjusts POLLIN/POLLOUT dynamically.

### `sources/base-system/systemd/src/libsystemd/sd-json/json-stream.h`
- **Purpose:** Public-internal API contract for `JsonStream` transport object, flags, phases, and callback-driven integration points.
- **Important symbols/configuration:** `JsonStreamFlags`, `JsonStreamPhase`, `JsonStreamParams`, `JsonStream` state fields (buffers, fds, queue, cached creds, event sources), logging helpers.
- **Dependencies:** `sd-json`, `sd-event`, socket/ucred types, systemd list/log infra.
- **Integration role:** Defines what consumers must provide (phase + dispatch callbacks) and how they interact with transport APIs (`enqueue`, `read`, `parse`, `write`, `wait`, timeout, fd passing, peer identity).
- **Risks:** API has ownership-sensitive behavior (fd donation, queued-fd transfer semantics); only specific flags are mutable via `json_stream_set_flags`; misuse of phases can cause wrong poll behavior or missed timeouts.
- **Study notes:** Keep callback contracts explicit in consumers; pair `json_stream_take_input_fd()`/`json_stream_close_input_fds()` with message handling to avoid fd leaks.

### `sources/base-system/systemd/src/libsystemd/sd-json/json-util.c`
- **Purpose:** JSON <-> C conversion helpers, validators, structured dispatch callbacks, object builders, and variant comparison logic.
- **Important symbols/configuration:**  
  - Dispatchers: `json_dispatch_*` for paths, filenames, versions, uid/gid names, IPs, env arrays, access modes, job IDs, etc.  
  - PidRef mapping: `json_variant_new_pidref` and `json_dispatch_pidref` with `SD_JSON_STRICT`/`SD_JSON_RELAX` behavior.  
  - Device and fd metadata builders: `json_variant_new_devnum`, `json_variant_new_fd_info`.  
  - Ordering helper: `json_variant_compare`.
- **Dependencies:** Broad systemd utility layer (`parse-util`, `path-util`, `user-util`, `pidref`, `stat`, `mountpoint`, `in-addr`, etc.) plus `sd-json`.
- **Integration role:** Shared decoding/validation building blocks for `sd_json_dispatch` tables across subsystems; centralizes input validation and logging style.
- **Risks:** Relaxed mode intentionally accepts looser data (e.g., automatic/remote pidrefs), which can reduce identity guarantees; many functions use “null resets field” semantics that can mask missing vs explicit-null if callers do not distinguish.
- **Study notes:** Reuse dispatch helpers instead of custom parsing; pick strict vs relax flags intentionally per trust boundary; audit callers of pidref dispatch for expected authentication level.

### `sources/base-system/systemd/src/libsystemd/sd-json/json-util.h`
- **Purpose:** Macro-heavy helper header for variant replacement, iteration, dispatch/log ergonomics, and private JSON build extensions.
- **Important symbols/configuration:** `JSON_VARIANT_REPLACE`, `json_variant_unref_and_replace`, array/object iteration macros, `JSON_DISPATCH_ENUM_DEFINE`, `json_log`/`json_log_oom`, `JSON_VARIANT_STRING_CONST` pointer-tag trick, large `_JSON_BUILD_*` private extension enum + convenience macros.
- **Dependencies:** `sd-json` public API, systemd logging/string helpers, internal forward declarations.
- **Integration role:** Provides common metaprogramming primitives used by many sd-json call sites to keep encoding/dispatch code compact and consistent.
- **Risks:** Macro misuse can obscure control flow/types; pointer-tagged constant-string variant macro depends on alignment assumptions; private build enum must stay synchronized with builder implementation.
- **Study notes:** When extending JSON builders/dispatch patterns, update both macro declarations and implementation-side switch handling; validate new macros against strict aliasing/alignment expectations.

