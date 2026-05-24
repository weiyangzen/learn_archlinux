# Research: sources/base-system/glibc/sysdeps/htl/bits/types/struct___pthread_barrierattr.h

Source group: `group-002704-7df7f51732b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/htl/bits/types/__pthread_key.h`
- **Purpose:** Defines internal thread-specific data key type for HTL-backed glibc.
- **Important symbols/config:** `typedef int __pthread_key;` with include guard `_BITS_TYPES___PTHREAD_KEY_H`.
- **Dependencies:** None beyond standard C type availability.
- **Integration role:** Underlies pthread TSD APIs (`pthread_key_t` plumbing via internal `__pthread_key` aliases).
- **Risks:** Hard-coding to `int` makes ABI width fixed; changing it would break binary compatibility.
- **Study notes:** Trace where public `pthread_key_t` maps to this typedef in HTL headers.

### FILE: `sources/base-system/glibc/sysdeps/htl/bits/types/__pthread_t.h`
- **Purpose:** Defines internal thread handle scalar type.
- **Important symbols/config:** `typedef long int __pthread_t;`.
- **Dependencies:** Architecture-dependent `long` width.
- **Integration role:** Basis for internal/public pthread thread ID type mapping.
- **Risks:** Assumes `long` is sufficient to carry thread identity; width differs between ILP32/LP64.
- **Study notes:** Compare with non-HTL sysdeps to understand portability/ABI choices.

### FILE: `sources/base-system/glibc/sysdeps/htl/bits/types/__thrd_t.h`
- **Purpose:** Defines C11 thread handle internal type (`thrd_t` backend).
- **Important symbols/config:** `typedef long int __thrd_t;`.
- **Dependencies:** Same width/ABI dependency on `long`.
- **Integration role:** Bridges C11 `<threads.h>` thread IDs to HTL internals.
- **Risks:** If `__pthread_t` and `__thrd_t` diverge semantically, shared `long` representation can hide mismatches.
- **Study notes:** Inspect conversion points between pthread and C11 thread APIs.

### FILE: `sources/base-system/glibc/sysdeps/htl/bits/types/struct___pthread_attr.h`
- **Purpose:** Defines internal layout of thread attributes object.
- **Important symbols/config:** `struct __pthread_attr` fields for scheduling (`__schedparam`, `__schedpolicy`), stack (`__stackaddr`, `__stacksize`), guard size, detach/inherit/contention enums.
- **Dependencies:** `<stddef.h>` for `size_t`; forward-declared enums (`__pthread_detachstate`, etc.).
- **Integration role:** Storage contract used by pthread attribute init/get/set and thread creation paths.
- **Risks:** Forward-declared enums rely on consistent definitions elsewhere; struct layout is ABI-sensitive.
- **Study notes:** Map each field to `pthread_attr_*` APIs and check which are actually supported in HTL.

### FILE: `sources/base-system/glibc/sysdeps/htl/bits/types/struct___pthread_barrier.h`
- **Purpose:** Defines runtime state for POSIX barriers.
- **Important symbols/config:** Lock (`__lock`), waiter queue (`__queue`), counters (`__pending`, `__count`), attribute pointer (`__attr`), opaque hook (`__data`).
- **Dependencies:** `__pthread_spinlock_t`; forward use of `struct __pthread` and `struct __pthread_barrierattr`.
- **Integration role:** Core synchronization object used by barrier wait/init/destroy operations.
- **Risks:** Queue/counter consistency is concurrency-critical; misuse of `__data` can introduce hidden coupling.
- **Study notes:** Follow barrier wait implementation to see how `__pending` rolls over and how waiters are released.

### FILE: `sources/base-system/glibc/sysdeps/htl/bits/types/struct___pthread_barrierattr.h`
- **Purpose:** Defines barrier attribute storage.
- **Important symbols/config:** `struct __pthread_barrierattr { enum __pthread_process_shared __pshared; };`
- **Dependencies:** Forward declaration of process-shared enum.
- **Integration role:** Carries process-sharing policy through barrier init.
- **Risks:** Minimal surface, but enum value compatibility with other sysdeps is required.
- **Study notes:** Verify HTL support level for `PTHREAD_PROCESS_SHARED` vs `PRIVATE`.

### FILE: `sources/base-system/glibc/sysdeps/htl/bits/types/struct___pthread_cond.h`
- **Purpose:** Defines condition variable runtime structure and static initializer.
- **Important symbols/config:** Fields `__lock`, waiter `__queue`, attr pointer `__attr`, waiter refs `__wrefs`, opaque `__data`; macro `__PTHREAD_COND_INITIALIZER`.
- **Dependencies:** `__pthread_spinlock_t`, `__PTHREAD_SPIN_LOCK_INITIALIZER`, forward `struct __pthread_condattr`.
- **Integration role:** Backing state for cond wait/signal/broadcast.
- **Risks:** `__wrefs` lifecycle correctness is critical for destruction/wakeup safety; initializer must match exact field order.
- **Study notes:** Inspect condvar destroy/wait code paths that consume `__wrefs` and queue.

### FILE: `sources/base-system/glibc/sysdeps/htl/bits/types/struct___pthread_condattr.h`
- **Purpose:** Defines condition variable attributes.
- **Important symbols/config:** Fields `__pshared` and `__clock` (`__clockid_t` from `<bits/types.h>`).
- **Dependencies:** `<bits/types.h>`; process-shared enum declaration.
- **Integration role:** Provides clock selection and sharing mode for timed waits.
- **Risks:** Clock ID validity/translation affects timeout behavior; cross-process semantics may be partially supported.
- **Study notes:** Check `pthread_condattr_setclock` handling in HTL for accepted clocks.

### FILE: `sources/base-system/glibc/sysdeps/htl/bits/types/struct___pthread_mutexattr.h`
- **Purpose:** Defines mutex attribute object layout.
- **Important symbols/config:** `__prioceiling`, `__protocol`, `__pshared`, `__mutex_type`.
- **Dependencies:** Forward-declared enums for protocol/share/type.
- **Integration role:** Consumed by mutex init to configure locking semantics.
- **Risks:** Priority protocol fields may be unsupported or partially implemented in HTL; ABI ties enum sizes/order.
- **Study notes:** Audit mutexattr setters/getters vs actual runtime behavior for protocol/ceiling.

### FILE: `sources/base-system/glibc/sysdeps/htl/bits/types/struct___pthread_once.h`
- **Purpose:** Defines one-time initialization control object.
- **Important symbols/config:** `struct __pthread_once { int __run; __pthread_spinlock_t __lock; };` and `__PTHREAD_ONCE_INIT` macro (`0, __PTHREAD_SPIN_LOCK_INITIALIZER`).
- **Dependencies:** Spinlock type and initializer macro.
- **Integration role:** Used by `pthread_once` to serialize first-run initialization.
- **Risks:** Macro is fragment-style (no braces), so it depends on embedding context; misuse can cause initializer bugs.
- **Study notes:** Confirm how public `PTHREAD_ONCE_INIT` wraps this internal macro.

### FILE: `sources/base-system/glibc/sysdeps/htl/bits/types/struct___pthread_rwlock.h`
- **Purpose:** Defines reader-writer lock runtime state and static initializer.
- **Important symbols/config:** Two spinlocks (`__held`, `__lock`), reader count `__readers`, reader/writer queues, attr pointer, opaque `__data`; macro `__PTHREAD_RWLOCK_INITIALIZER`.
- **Dependencies:** Spinlock definitions, forward `struct __pthread`, `struct __pthread_rwlockattr`.
- **Integration role:** Core object backing rwlock lock/unlock and fairness behavior.
- **Risks:** Dual-lock plus queues increases deadlock/starvation risk if ordering/fairness logic is wrong; initializer must remain layout-consistent.
- **Study notes:** Review writer-vs-reader preference policy in HTL implementation files.

### FILE: `sources/base-system/glibc/sysdeps/htl/bits/types/struct___pthread_rwlockattr.h`
- **Purpose:** Defines rwlock attribute storage.
- **Important symbols/config:** Single field `__pshared`.
- **Dependencies:** Forward enum `__pthread_process_shared`.
- **Integration role:** Controls process-shared/private rwlock behavior at init time.
- **Risks:** Small surface but depends on correct propagation into rwlock runtime object.
- **Study notes:** Check whether HTL exposes or restricts process-shared rwlocks in practice.

