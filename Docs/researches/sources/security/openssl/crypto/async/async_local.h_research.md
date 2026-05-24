# Research: sources/security/openssl/crypto/async/async_local.h

Source group: `group-026820-4a61cb50107c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/async/async.c`
- **Purpose:** Core async job runtime for libcrypto: per-thread async context, job pool management, fibre context switching, pause/resume/finish state transitions, and thread cleanup.
- **Important symbols/configuration:**
  - Job states: `ASYNC_JOB_RUNNING`, `PAUSING`, `PAUSED`, `STOPPING`.
  - Context/pool lifecycle: `async_ctx_new/free`, `ASYNC_init_thread`, `async_delete_thread_state`.
  - Execution engine: `ASYNC_start_job`, `async_start_func`, `ASYNC_pause_job`.
  - Pause control: `ASYNC_block_pause` / `ASYNC_unblock_pause` via `ctx->blocked`.
  - `_FORTIFY_SOURCE` is undefined for this file to avoid cross-stack `longjmp` fortify crashes.
- **Dependencies:**
  - `async_local.h` fibre abstraction and internal structs.
  - Thread-local APIs: `CRYPTO_THREAD_get/set_local_ex`, async TLS keys.
  - OpenSSL init/error/context APIs: `OPENSSL_init_crypto`, `ERR_raise`, `OSSL_LIB_CTX_set0_default`, `ossl_lib_ctx_get_concrete`.
- **Integration role:** Implements the public async API behavior used by callers that offload crypto work and poll wait fds through `ASYNC_WAIT_CTX`; ties async runtime into OpenSSL per-thread init/cleanup hooks.
- **Risks / gotchas:**
  - Highly stateful control flow; incorrect status transitions can leak jobs or return wrong result codes.
  - Cross-fibre default `OSSL_LIB_CTX` save/restore is subtle and correctness-critical.
  - `blocked` counter imbalance can permanently suppress pauses.
  - Disabling fortify protections is a deliberate safety/perf tradeoff in this translation unit.
- **Study notes:** Read `ASYNC_start_job()` as the primary state machine; trace lifecycle: pool acquire -> run fibre -> pause/resume or stop -> release to pool.

### `sources/security/openssl/crypto/async/async_err.c`
- **Purpose:** Generated error-string registration for async subsystem reason codes.
- **Important symbols/configuration:**
  - `ASYNC_str_reasons[]` maps reason IDs to messages.
  - `ossl_err_load_ASYNC_strings()` lazy-loads strings if not already present.
  - Guarded by `#ifndef OPENSSL_NO_ERR`.
- **Dependencies:** `openssl/err.h`, `openssl/asyncerr.h`, internal `crypto/asyncerr.h`.
- **Integration role:** Supplies human-readable async errors for `ERR_raise()` paths in async runtime code.
- **Risks / gotchas:** Generated file must stay in sync with reason-code definitions; otherwise diagnostics become incomplete/mismatched.
- **Study notes:** Minimal logic; useful mainly to correlate runtime failures (`FAILED_TO_SWAP_CONTEXT`, `INVALID_POOL_SIZE`, etc.) with error queue output.

### `sources/security/openssl/crypto/async/async_local.h`
- **Purpose:** Internal async platform abstraction and core struct definitions shared by async implementation files.
- **Important symbols/configuration:**
  - Platform switches: `ASYNC_WIN`, `ASYNC_POSIX`, fallback `ASYNC_NULL`.
  - Fibre primitive type `async_fibre` and ops: `async_fibre_swapcontext`, `makecontext`, `free`, dispatcher init.
  - Conditional `USE_SWAPCONTEXT` for CET/IA64/BTI-sensitive platforms.
  - Core structs: `async_ctx_st`, `async_job_st`, `async_wait_ctx_st`, `async_pool_st`, `fd_lookup_st`.
- **Dependencies:**
  - OS headers (`windows.h`, `ucontext.h`, `setjmp.h`, `pthread.h`, etc.) selected by compile-time guards.
  - Public async headers plus internal crypto headers.
- **Integration role:** Defines the ABI contract used by `async.c`, `async_wait.c`, and arch-specific implementations (`arch/async_posix.c`, `arch/async_win.c`, `arch/async_null.c`).
- **Risks / gotchas:**
  - Preprocessor complexity can hide platform-specific behavior differences.
  - Context-switch backend (`swapcontext` vs `_setjmp/_longjmp`) materially affects correctness on modern CPU/security features.
  - `ASYNC_NULL` mode compiles but effectively disables async switching (`swapcontext` always fails/0).
- **Study notes:** Start from platform branch selection, then map how each backend satisfies the same fibre API used in `async.c`.

### `sources/security/openssl/crypto/async/async_wait.c`
- **Purpose:** Implements `ASYNC_WAIT_CTX` management: tracking wait fds, callback/status metadata, and delta reporting for added/removed fds across pauses.
- **Important symbols/configuration:**
  - CRUD-like APIs: `ASYNC_WAIT_CTX_set_wait_fd`, `get_fd`, `clear_fd`, `get_all_fds`, `get_changed_fds`.
  - Metadata APIs: `set/get_callback`, `set/get_status`.
  - Internal maintenance: `async_wait_ctx_reset_counts` clears add/del flags and purges deleted entries.
- **Dependencies:** `async_local.h` for internal list structs and `openssl/err.h` include context.
- **Integration role:** Companion to async job pausing; consumers use this context to integrate async jobs with event loops/pollers.
- **Risks / gotchas:**
  - `set_wait_fd` does not enforce unique `key`; duplicate keys can create ambiguous lookup behavior.
  - `clear_fd` expects caller-managed cleanup for explicit clears; misuse can leak external resources.
  - Linked-list operations rely on correct add/del flag transitions to avoid stale fd entries.
- **Study notes:** Focus on semantics of `numadd/numdel` and how `ASYNC_pause_job()` triggers `async_wait_ctx_reset_counts()` after a context yield.

### `sources/security/openssl/crypto/async/build.info`
- **Purpose:** Build recipe fragment wiring async sources into `libcrypto`.
- **Important symbols/configuration:**
  - `LIBS=../../libcrypto`
  - `SOURCE[../../libcrypto]= async.c async_wait.c async_err.c arch/async_posix.c arch/async_win.c arch/async_null.c`
- **Dependencies:** OpenSSL’s build system (`build.info` parsing) and arch-specific source selection at compile time.
- **Integration role:** Ensures core async logic and all backend implementations are part of libcrypto build.
- **Risks / gotchas:** If source list drifts from header/platform guards, dead code or missing backend implementations can appear on specific targets.
- **Study notes:** Cross-check this list with `async_local.h` platform branches to verify every branch has a backing `arch/*.c` implementation.

