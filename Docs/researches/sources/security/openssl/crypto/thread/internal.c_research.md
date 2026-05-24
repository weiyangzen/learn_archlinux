# Research: sources/security/openssl/crypto/thread/internal.c

Source group: `group-026932-5551092c91ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/thread/api.c`

**Purpose**
- Public-facing thread capability/max-thread API surface.
- Reports compile-time thread support flags and provides `set/get max threads` wrappers over per-`OSSL_LIB_CTX` thread state.

**Important symbols / configuration**
- `OSSL_get_thread_support_flags()`: returns bitmask of supported features.
- Compile-time gates:
  - `OPENSSL_NO_THREAD_POOL`
  - `OPENSSL_NO_DEFAULT_THREAD_POOL`
- Flags set conditionally:
  - `OSSL_THREAD_SUPPORT_FLAG_THREAD_POOL`
  - `OSSL_THREAD_SUPPORT_FLAG_DEFAULT_SPAWN`
- `OSSL_set_max_threads`, `OSSL_get_max_threads`:
  - Stub to `0` when thread pool/default pool is disabled.
  - Real implementation uses `OSSL_LIB_CTX_GET_THREADS(ctx)` and `tdata->lock`.

**Dependencies**
- Public headers: `<openssl/configuration.h>`, `<openssl/thread.h>`
- Internal thread context/locking via `<internal/thread.h>`.

**Integration role**
- Acts as a boundary between API callers and internal thread-context bookkeeping.
- Compile-time feature switches ensure callers can detect unavailable runtime behavior via flags/stub return values.

**Risks**
- Silent “disabled” behavior (`0` return) can be misread as runtime failure vs feature not built.
- No explicit error differentiation in getters/setters when `ctx`/thread data is unavailable.

**Study notes**
- Track where `OSSL_THREAD_SUPPORT_FLAG_*` is consumed to see how callers branch on capability.
- Compare this API contract with docs/tests for expected semantics of return `0`.

---

## `sources/security/openssl/crypto/thread/arch.c`

**Purpose**
- Common native-thread lifecycle orchestration around platform-specific spawn/join primitives.

**Important symbols / configuration**
- `ossl_crypto_thread_native_start(...)`
  - Allocates `CRYPTO_THREAD`, initializes `lock`, `statelock`, `condvar`, stores routine/data/joinable.
  - Calls `ossl_crypto_thread_native_spawn(handle)`.
- `ossl_crypto_thread_native_join(...)`
  - Waits for `CRYPTO_THREAD_FINISHED | CRYPTO_THREAD_JOINED`.
  - Coordinates concurrent join attempts with `CRYPTO_THREAD_JOIN_AWAIT` and condition-variable signaling.
  - On success sets joined state and optionally returns `thread->retval`.
- `ossl_crypto_thread_native_clean(...)`
  - Frees resources only if finished or joined state is observed.

**Dependencies**
- `<internal/thread_arch.h>` for `CRYPTO_THREAD` structure, state macros, and platform hooks:
  - `ossl_crypto_thread_native_spawn`
  - `ossl_crypto_thread_native_perform_join`
- Mutex/condvar alloc/free/wait/signal helpers.
- `OPENSSL_zalloc`, `OPENSSL_free`.

**Integration role**
- Provides architecture-independent synchronization/state machine; platform files implement OS-specific thread operations.

**Risks**
- Join state machine is subtle; correctness relies on state/condvar protocol and macro semantics.
- Cleanup depends on state flags; misuse by callers can cause leaks (clean too early returns `0`).
- Potential race complexity around concurrent joiners if signaling/state transitions are modified.

**Study notes**
- Read `arch/thread_posix.c` and `arch/thread_win.c` to verify assumptions about `thread->handle` ownership and join semantics.
- Map state macro definitions to understand exact bit transitions and error flags.

---

## `sources/security/openssl/crypto/thread/build.info`

**Purpose**
- Build-graph definition for thread module sources across `libcrypto`, `libssl` (QUIC-related), and FIPS provider static archive.

**Important symbols / configuration**
- `$THREADS_ARCH` includes:
  - `arch.c`
  - `arch/thread_win.c`, `arch/thread_posix.c`, `arch/thread_none.c`
- Conditional build on `disabled{'thread-pool'}` and `disabled{quic}`:
  - If thread-pool enabled: `$THREADS = api.c internal.c $THREADS_ARCH`
  - Else: `$THREADS = api.c arch/thread_win.c`
- Source assignment targets:
  - `SOURCE[../../libcrypto]=$THREADS`
  - `SOURCE[../../providers/libfips.a]=$THREADS`
  - `libssl` receives `$THREADS_ARCH` as shared/static source depending on condition.

**Dependencies**
- OpenSSL unified build metadata system (`build.info` DSL).
- Feature toggles from OpenSSL configure-time options.

**Integration role**
- Controls which thread implementations are linked per component and feature set; directly determines whether internal thread APIs are fully available.

**Risks**
- In `thread-pool` disabled branch, only `arch/thread_win.c` is listed in `$THREADS`; portability/intent should be verified against full tree (could be deliberate or surprising at first glance).
- Misconfigured feature flags may compile stubs while callers expect full behavior.

**Study notes**
- Validate generated build files for Linux/Windows configs to confirm actual selected source set.
- Cross-check with CI matrix to ensure all conditional combinations are exercised.

---

## `sources/security/openssl/crypto/thread/internal.c`

**Purpose**
- Internal runtime thread-pool-like admission control and thread-context lifecycle for `OSSL_LIB_CTX`.
- Wraps native thread start/join/clean with active-thread accounting and condition-variable throttling.

**Important symbols / configuration**
- Enabled path under `!OPENSSL_NO_DEFAULT_THREAD_POOL`:
  - `_ossl_get_avail_threads(tdata)`: `max_threads - active_threads` (lock-held helper).
  - `ossl_get_avail_threads(ctx)`: locked public internal accessor.
  - `ossl_crypto_thread_start(ctx, start, data)`:
    - waits while no slots (`cond_finished`), increments `active_threads`, starts native thread.
  - `ossl_crypto_thread_join(handle, retval)`:
    - native join then decrements `active_threads`, signals `cond_finished`.
  - `ossl_crypto_thread_clean(handle)`: delegates clean.
- Disabled path (`OPENSSL_NO_DEFAULT_THREAD_POOL`):
  - all above return no-op/`0`/`NULL`.
- Context lifecycle:
  - `ossl_threads_ctx_new(ctx)`: allocates `openssl_threads_st`, creates `lock` + `cond_finished`.
  - `ossl_threads_ctx_free(vdata)`: frees lock/condvar/object.

**Dependencies**
- Internal headers: `<internal/thread.h>`, `<internal/thread_arch.h>`
- Core types/APIs: `OSSL_LIB_CTX`, `OSSL_LIB_CTX_GET_THREADS`, mutex/condvar helpers, native thread wrappers.
- Memory helpers: `OPENSSL_zalloc`, `OPENSSL_free`.

**Integration role**
- Connects high-level per-library-context thread limits (`max_threads`) to low-level thread execution.
- Supplies synchronization primitive (`cond_finished`) used to block spawners until joins free capacity.

**Risks**
- Capacity accounting correctness depends on callers always performing `join` after successful `start`; otherwise `active_threads` can remain elevated and block future starts.
- `max_threads`/`active_threads` arithmetic uses unsigned values; logic assumes invariants prevent underflow.
- `tdata == NULL` re-check inside locked section in `start` is redundant-looking and may hint at defensive but potentially confusing code flow.

**Study notes**
- Trace where `tdata->max_threads` is initialized/defaulted to understand startup behavior.
- Inspect call paths to ensure thread handles are consistently joined/cleaned in error paths.
- Review tests around `OPENSSL_NO_DEFAULT_THREAD_POOL` to confirm no-op semantics are intentional and documented.

