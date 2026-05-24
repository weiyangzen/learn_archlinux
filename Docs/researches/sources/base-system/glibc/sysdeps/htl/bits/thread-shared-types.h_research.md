# Research: sources/base-system/glibc/sysdeps/htl/bits/thread-shared-types.h

Source group: `group-002703-5ed95ba37f24`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/htl/bits/cancelation.h`
- **Purpose**: Defines internal HTL cleanup-handler stack primitives used by pthread cancellation/cleanup macros.
- **Important symbols/configuration**:
  - `struct __pthread_cancelation_handler` (handler function, arg, next pointer).
  - `__pthread_get_cleanup_stack()` returns thread-local cleanup stack head pointer.
  - `__pthread_cleanup_push(rt, rtarg)` / `__pthread_cleanup_pop(execute)` macro pair manage scoped push/pop and optional execution.
- **Dependencies**: Relies on TLS-backed cleanup stack provider (`__pthread_get_cleanup_stack`) elsewhere; no external includes here.
- **Integration role**: Low-level building block for higher pthread cancellation APIs; macro scoping pattern emulates POSIX cleanup push/pop semantics.
- **Risks**:
  - Macro pairing must remain balanced in same lexical scope.
  - `execute` path calls handler directly; misuse can double-run cleanup or miss cleanup.
  - Uses stack-local `__handler`; invalid if macro contract is violated.
- **Study notes**: Note spelling `cancelation` (single “l”) is intentional in this codepath and appears in type names.

### `sources/base-system/glibc/sysdeps/htl/bits/pthread-np.h`
- **Purpose**: Placeholder header for non-portable pthread extensions in this HTL variant.
- **Important symbols/configuration**: Only include guard `_BITS_PTHREAD_NP_H`; no APIs declared.
- **Dependencies**: Intended indirect inclusion through `<pthread.h>`.
- **Integration role**: Keeps interface structure consistent across sysdeps even when no NP extensions are provided here.
- **Risks**: Consumers expecting GNU-specific `pthread_*_np` declarations from this path will not find them.
- **Study notes**: Empty headers like this are often compatibility stubs to satisfy include topology.

### `sources/base-system/glibc/sysdeps/htl/bits/pthread.h`
- **Purpose**: Defines internal thread identity comparison helper for HTL pthread type.
- **Important symbols/configuration**:
  - `extern int __pthread_equal(__pthread_t, __pthread_t);`
  - Optional inline implementation under `__USE_EXTERN_INLINES` as direct `==` comparison.
- **Dependencies**: Includes `<bits/types/__pthread_t.h>`.
- **Integration role**: Backend primitive likely used by public `pthread_equal` wrappers/macros.
- **Risks**:
  - ABI/API must keep semantics aligned with public `pthread_equal`.
  - Equality assumes `__pthread_t` is directly comparable by value.
- **Study notes**: Inline path suggests performance-sensitive hot path with fallback external symbol.

### `sources/base-system/glibc/sysdeps/htl/bits/pthreadtypes.h`
- **Purpose**: Central typedef/enumeration hub for pthread types and attributes in Hurd/HTL.
- **Important symbols/configuration**:
  - Direct-include guard error unless via `<sys/types.h>` or `<pthread.h>`.
  - Maps internal structs/types to POSIX names (`pthread_t`, `pthread_mutex_t`, `pthread_cond_t`, etc.).
  - Defines internal enum constants for process-shared, scheduling inheritance, contention scope, detach state, mutex protocol/type/robustness.
  - Feature-test gates:
    - `__USE_XOPEN2K` for spinlocks/barriers.
    - `__USE_UNIX98 || __USE_XOPEN2K` for rwlocks.
- **Dependencies**:
  - `<bits/thread-shared-types.h>`, `<features.h>`, `<bits/types.h>`, many `<bits/types/...>` struct/type headers.
  - `<bits/pthread.h>` for `__pthread_t` support.
- **Integration role**: Core type contract between libc internals and user-visible pthread API headers.
- **Risks**:
  - Layout/typedef mismatches would break ABI.
  - Feature macro gating can cause subtle API visibility differences across compile modes.
  - Enum numeric values (e.g., `__PTHREAD_MUTEX_ROBUST = 0x100`) are compatibility-sensitive.
- **Study notes**: This file is primarily ABI surface definition, not behavior; cross-check with architecture-specific `bits/types/*` layouts.

### `sources/base-system/glibc/sysdeps/htl/bits/semaphore.h`
- **Purpose**: Defines opaque `sem_t` representation and constants for HTL semaphores.
- **Important symbols/configuration**:
  - Direct include blocked unless through `<semaphore.h>`.
  - `__SIZEOF_SEM_T` set to `20`.
  - `sem_t` as opaque union (`char[20]` + `long int` alignment).
  - `SEM_FAILED ((sem_t *) 0)`.
- **Dependencies**: Includes `<bits/types/__pthread_spinlock_t.h>` and `<bits/pthread.h>` (likely for internal semaphore implementation coupling).
- **Integration role**: Provides stable user-visible semaphore object size/alignment for ABI while hiding internals.
- **Risks**:
  - `__SIZEOF_SEM_T` is ABI-critical; changing it is breaking.
  - Hidden internal layout must fit this fixed envelope.
- **Study notes**: Opaque-union pattern mirrors glibc strategy for binary compatibility across internal implementation changes.

### `sources/base-system/glibc/sysdeps/htl/bits/thread-shared-types.h`
- **Purpose**: Shared threading type glue used by both POSIX threads and C11 threads in HTL.
- **Important symbols/configuration**:
  - Includes arch-specific pthread type sizing/alignment via `bits/pthreadtypes-arch.h`.
  - Defines `__tss_t` as `int`.
  - Defines `__once_flag` union with:
    - `struct __pthread_once __data`
    - aligned int member using `__ONCE_ALIGNMENT`
    - size buffer `__SIZEOF_PTHREAD_ONCE_T`
  - `__ONCE_FLAG_INIT` macro initializes with `__PTHREAD_ONCE_INIT`.
- **Dependencies**: `bits/pthreadtypes-arch.h`, `bits/types/struct___pthread_once.h`, `bits/types/__thrd_t.h`.
- **Integration role**: Bridges C11 `once_flag`/TSS abstractions to pthread-backed primitives.
- **Risks**:
  - Size/alignment macros must match architecture definitions exactly.
  - Any mismatch in `__once_flag` representation can break one-time init correctness.
- **Study notes**: Good file to trace when mapping `<threads.h>` constructs onto pthread internals in glibc HTL.

