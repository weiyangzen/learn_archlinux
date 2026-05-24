# Research: sources/security/openssl/crypto/async/arch/async_posix.c

Source group: `group-026821-a3892b8dad69`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/async/arch/async_null.c`

**Purpose**
- Null backend for OpenSSL async on unsupported/disabled platforms (`#ifdef ASYNC_NULL`).
- Provides stub implementations so higher-level async code can link without platform fiber/context support.

**Important Symbols / Configuration**
- `ASYNC_is_capable()` always returns `0` (feature unavailable).
- `ASYNC_set_mem_functions(...)` always returns `0` (custom async stack allocators unsupported).
- `ASYNC_get_mem_functions(...)` returns `NULL` function pointers.
- `async_local_cleanup()` is a no-op.
- Entire file active only when `ASYNC_NULL` is defined.

**Dependencies**
- Internal header: `../async_local.h` (must be first include; likely controls ABI/macros/types for async layer).

**Integration Role**
- Acts as a compatibility fallback implementation in OpenSSL’s async architecture selection.
- Ensures callers can detect no async capability through a stable API instead of compile/runtime failures.

**Risks**
- Silent fallback risk: consumers may compile successfully but lose async behavior unless they check `ASYNC_is_capable()`.
- Returning success-like defaults (`NULL` getters, no-op cleanup) can hide misconfiguration if caller assumptions are weak.

**Study Notes**
- Track where `ASYNC_is_capable()` is consumed; that is the key guard for avoiding accidental async-path execution.
- Compare with POSIX/Windows backends to understand expected non-null allocator semantics and cleanup lifecycle.

---

### `sources/security/openssl/crypto/async/arch/async_posix.c`

**Purpose**
- POSIX async backend (`#ifdef ASYNC_POSIX`) using `ucontext` APIs and allocated stacks for async fibers.

**Important Symbols / Configuration**
- `STACKSIZE 32768`: default stack size request for new async fiber stacks.
- `async_mem_lock` (`CRYPTO_RWLOCK *`): guards customization state.
- `allow_customize` (static int): permits `ASYNC_set_mem_functions` only before first stack allocation.
- `stack_alloc_impl` / `stack_free_impl`: function pointers, defaulting to `OPENSSL_malloc`/`OPENSSL_free` wrappers.
- `async_local_init()` / `async_local_deinit()`: lock lifecycle.
- `ASYNC_is_capable()`: probes `getcontext()` runtime viability.
- `async_fibre_makecontext(async_fibre *fibre)`:
  - captures context,
  - disables allocator customization on first allocation,
  - allocates stack,
  - configures `uc_stack`, `uc_link`,
  - binds entrypoint via `makecontext(..., async_start_func, 0)`.
- `async_fibre_free(...)`: frees allocated stack.
- `async_local_cleanup()`: no-op.

**Dependencies**
- POSIX/system: `<unistd.h>`, `ucontext` functions (`getcontext`, `makecontext`).
- OpenSSL core/threading/memory: `OPENSSL_init_crypto`, `CRYPTO_THREAD_*`, `OPENSSL_malloc/free`.
- Internal async contract via `../async_local.h`, including `async_fibre`, `async_start_func`, and possibly `USE_SWAPCONTEXT`.

**Integration Role**
- Main Unix-like implementation of OpenSSL async coroutine/fiber execution.
- Bridges OpenSSL async jobs to low-level user-context switching with per-fiber stacks.

**Risks**
- `ucontext` portability/deprecation risk on modern platforms; capability check mitigates only runtime invalidity of `getcontext`.
- Fixed default `STACKSIZE` may be insufficient for some workloads if not overridden early.
- `ASYNC_set_mem_functions` locking pattern checks `allow_customize` under lock but writes function pointers outside lock; assumes setup-time usage and no concurrent mutators.
- If callers try to customize allocators after first fiber creation, operation fails (`allow_customize=0`) and must be handled.

**Study Notes**
- Investigate call order guaranteeing `async_local_init()` before `ASYNC_set_mem_functions`/fiber creation.
- Verify how `USE_SWAPCONTEXT` path interacts with `env_init` to understand switching behavior.
- Follow allocator customization API docs to confirm intended thread-safety and one-time initialization constraints.

---

### `sources/security/openssl/crypto/async/arch/async_win.c`

**Purpose**
- Windows async backend (`#ifdef ASYNC_WIN`) using Win32 Fiber APIs.

**Important Symbols / Configuration**
- `ASYNC_is_capable()` returns `1` (assumes Windows fiber support present).
- `ASYNC_set_mem_functions(...)` returns `0`; custom async stack allocator unsupported on Windows backend.
- `ASYNC_get_mem_functions(...)` returns `NULL` pointers.
- `async_local_cleanup()`:
  - gets thread-local async context (`async_get_ctx()`),
  - if dispatcher fiber was created via conversion (`converted`), calls `ConvertFiberToThread()`,
  - clears dispatcher fiber pointer.
- `async_fibre_init_dispatcher(async_fibre *fibre)`:
  - attempts `ConvertThreadToFiberEx(..., FIBER_FLAG_FLOAT_SWITCH)` on newer targets,
  - falls back to `ConvertThreadToFiber`,
  - if conversion fails, tries `GetCurrentFiber()` and marks `converted=0`,
  - otherwise marks `converted=1`.
- `async_start_func_win(PVOID)` trampoline calls shared `async_start_func()`.

**Dependencies**
- Win32: `<windows.h>`, Fiber APIs (`ConvertThreadToFiber[Ex]`, `ConvertFiberToThread`, `GetCurrentFiber`).
- OpenSSL internal support: `"internal/cryptlib.h"` and `../async_local.h`.

**Integration Role**
- Provides thread-to-fiber bootstrap and cleanup for OpenSSL async job dispatcher on Windows.
- Uses shared async core entrypoint (`async_start_func`) via Windows callback signature adapter.

**Risks**
- `ASYNC_is_capable()` unconditional `1` may mask runtime/environment edge cases, though practical on supported Windows.
- No allocator customization may surprise consumers expecting parity with POSIX API surface.
- Cleanup correctness depends on `converted` flag integrity; incorrect state could leak conversion state or mis-call `ConvertFiberToThread`.

**Study Notes**
- Check where worker fibers (not just dispatcher) are created/freed in Windows path for full lifecycle mapping.
- Confirm threading model: `async_get_ctx()` appears TLS-based; cleanup likely per-thread and must run on owning thread.

