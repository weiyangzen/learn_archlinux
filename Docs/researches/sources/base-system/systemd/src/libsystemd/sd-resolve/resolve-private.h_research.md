# Research: sources/base-system/systemd/src/libsystemd/sd-resolve/resolve-private.h

Source group: `group-008717-6632882c18c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/src/libsystemd/sd-resolve/resolve-private.h`

- **Purpose**: Internal helper API for `sd-resolve` async calls with optional `destroy_callback` plumbing, plus type-checking convenience macros wrapping function-pointer casts.
- **Important symbols/config**:
  - `resolve_getaddrinfo_with_destroy_callback(...)`
  - `resolve_getnameinfo_with_destroy_callback(...)`
  - `resolve_getaddrinfo(...)` macro uses `typeof(userdata)` to enforce callback/destroy signature compatibility at compile time.
  - `resolve_getnameinfo(...)` macro intends same for nameinfo path.
- **Dependencies**: Public `sd-resolve.h`; GNU C extensions (`typeof`, statement-expression `({ ... })`), so portability is compiler-specific.
- **Integration role**: Thin internal layer used by `sd-resolve.c` to expose public API while preserving typed user callbacks and lifecycle hooks.
- **Risks / notable issue**:
  - The `resolve_getnameinfo` macro calls `resolve_getaddrinfo_with_destroy_callback(...)` instead of `resolve_getnameinfo_with_destroy_callback(...)`. In this excerpt, that looks like a likely bug (wrong callee/signature).
  - Macro-heavy API can obscure debug traces and type errors across toolchains.
- **Study notes**:
  - Verify whether this is a transcription bug or real upstream defect.
  - Check where this macro is used; if unused, defect impact may be latent.

---

### `sources/base-system/systemd/src/libsystemd/sd-resolve/sd-resolve.c`

- **Purpose**: Implements asynchronous DNS resolution (`getaddrinfo` / `getnameinfo`) via worker threads and socketpair-based request/response IPC, with optional `sd-event` integration.
- **Important symbols/config**:
  - Capacity/tuning: `WORKERS_MIN=1`, `WORKERS_MAX=16`, `QUERIES_MAX=256`, `BUFSIZE=10240`.
  - Core types: `sd_resolve`, `sd_resolve_query`, `QueryType`, packet structs (`RHeader`, `AddrInfoRequest/Response`, `NameInfoRequest/Response`).
  - Lifecycle/API: `sd_resolve_new/default/ref/unref`, `sd_resolve_getaddrinfo`, `sd_resolve_getnameinfo`, `sd_resolve_wait`, `sd_resolve_process`, query floating/ref model.
  - Event-loop bridge: `sd_resolve_attach_event`, `io_callback`, `sd_resolve_detach_event`.
  - Safety checks: `resolve_pid_changed()` forbids use after `fork()`, extensive `assert_return` validation.
- **Dependencies**:
  - libc/pthreads/network APIs: `socketpair`, `sendmsg/recv`, `getaddrinfo/getnameinfo`, `pthread_*`, `poll`.
  - systemd internals: `alloc-util`, `fd-util`, `iovec-util`, `dns-def`, `socket-util`, `sd-event`, list/ref macros.
  - Relies on global `errno` and `h_errno` propagation to callbacks.
- **Integration role**:
  - Acts as a compatibility async resolver for code that wants non-blocking DNS without directly managing threads.
  - Can be polled manually (`get_fd/get_events/process/wait`) or wired into systemd’s event loop.
- **Risks**:
  - Datagram packet serialization has strict size limits (`BUFSIZE`); large `addrinfo` result sets can fail with `-ENOBUFS`.
  - Worker model still depends on blocking NSS/libc calls; timeout/cancellation granularity is coarse.
  - Concurrency/correctness relies on ID ring bookkeeping (`query_array[id % QUERIES_MAX]`) and manual ref/floating semantics; misuse can cause stale-query behavior.
  - `h_errno` handling is legacy/thread-sensitive; correctness depends on libc semantics.
  - Post-fork guard returns `-ECHILD`; callers must recreate resolver after `fork()`.
- **Study notes**:
  - Trace query flow end-to-end: alloc -> send request -> worker handle -> serialize reply -> `handle_response` -> callback -> query cleanup.
  - Compare with newer systemd resolver stack (`sd-resolve` vs `systemd-resolved` APIs) to understand current usage/deprecation status.
  - Review memory-sanitizer hooks (`msan_unpoison`) and custom free path `resolve_freeaddrinfo()` for ownership guarantees.

---

### `sources/base-system/systemd/src/libsystemd/sd-resolve/test-resolve.c`

- **Purpose**: Functional test/example exercising both async directions: name→address (`getaddrinfo`) and address→name/service (`getnameinfo`), including floating-query behavior.
- **Important symbols/config**:
  - `TEST_TIMEOUT_USEC` = 20s.
  - Handlers: `getaddrinfo_handler`, `getnameinfo_handler`.
  - Uses `sd_resolve_default`, one floating query (`ret_query=NULL`), two tracked queries (`q1`, `q2`), loop with `sd_resolve_wait`.
- **Dependencies**:
  - Network formatting/utilities: `sockaddr_pretty`, `strna`, `sockaddr_len`.
  - Test/log infra: `tests.h`, `test_setup_logging`, `assert_se`, `log_*`.
- **Integration role**:
  - Demonstrates expected client usage pattern and validates resolver behavior in CI-like environments.
  - Serves as regression guard for callback invocation and wait-loop semantics.
- **Risks**:
  - External DNS dependency makes deterministic success hard; mitigated by explicit timeout path that treats timeout as acceptable.
  - Uses `inet_addr` for IPv4 input; legacy parsing semantics.
- **Study notes**:
  - Good reference for API ergonomics: floating vs non-floating queries, timeout handling, callback output expectations.
  - CI behavior intentionally prefers “no hang” over strict DNS success, which is important when interpreting test pass/fail.

