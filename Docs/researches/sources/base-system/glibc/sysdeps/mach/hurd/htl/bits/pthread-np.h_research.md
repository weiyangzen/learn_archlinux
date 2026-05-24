# Research: sources/base-system/glibc/sysdeps/mach/hurd/htl/bits/pthread-np.h

Source group: `group-002794-9f9199c7b85c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/mach/hurd/htl/bits/pthread-np.h`

### Purpose
Declares Hurd/Mach-specific **non-portable pthread extensions** (`*_np`) for condition-variable waits that integrate with Hurd-specific cancellation behavior.

### Important symbols / configuration
- Include guard: `_BITS_PTHREAD_NP_H`.
- Public NP APIs:
  - `pthread_hurd_cond_wait_np(pthread_cond_t*, pthread_mutex_t*)`
  - `pthread_hurd_cond_timedwait_np(pthread_cond_t*, pthread_mutex_t*, const struct timespec*)`
- Contract comments:
  - First is “same as `pthread_cond_wait`” but with Hurd-specific cancellation.
  - Second is “same as `pthread_cond_timedwait`” but with Hurd-specific cancellation.
  - Both reference `hurd_thread_cancel` semantics.
- Header policy: must be included via `<pthread.h>`, not directly.

### Dependencies
- Type dependencies: `pthread_cond_t`, `pthread_mutex_t`, `struct timespec`.
- Implicit dependency on pthread declarations and feature plumbing provided by `<pthread.h>`.
- Runtime/semantic dependency on Hurd cancellation implementation (`hurd_thread_cancel`), defined elsewhere.

### Integration role
- Acts as the Hurd/HTL ABI surface for cancellation-aware condvar wait operations.
- Bridges POSIX-like synchronization calls with Hurd-specific thread-cancellation model in glibc’s `sysdeps/mach/hurd/htl` layer.

### Risks / caveats
- **Portability risk**: `_np` APIs are non-standard and Hurd-specific.
- **Behavioral divergence risk**: cancellation behavior may differ from generic POSIX expectations.
- **Usage risk**: direct inclusion bypassing `<pthread.h>` can break expected declarations/feature macros.

### Study notes
- This file is declaration-only; no implementation details or error semantics are present here.
- To fully understand behavior, review:
  - implementation of these two symbols in Hurd HTL sources,
  - `hurd_thread_cancel` semantics,
  - how `<pthread.h>` exposes/guards NP interfaces.

