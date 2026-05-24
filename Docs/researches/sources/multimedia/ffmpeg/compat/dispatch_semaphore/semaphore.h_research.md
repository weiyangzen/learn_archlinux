# Research: sources/multimedia/ffmpeg/compat/dispatch_semaphore/semaphore.h

Source group: `group-023270-93c22a74975c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/ffmpeg/compat/dispatch_semaphore/semaphore.h`

**Purpose**
- Provides a compatibility shim so FFmpeg code written against POSIX semaphores can compile/use Apple Grand Central Dispatch semaphores (`dispatch_semaphore_t`) instead.

**Important Symbols / Configuration**
- `#define sem_t dispatch_semaphore_t`
- Macro remaps:
  - `sem_post(psem)` → `dispatch_semaphore_signal(*psem)`
  - `sem_wait(psem)` → `dispatch_semaphore_wait(*psem, DISPATCH_TIME_FOREVER)`
  - `sem_timedwait(psem, val)` → `dispatch_semaphore_wait(*psem, dispatch_walltime(val, 0))`
  - `sem_destroy(psem)` → `dispatch_release(*psem)`
- `compat_sem_init(dispatch_semaphore_t *psem, int unused, int val)`
  - Creates semaphore with `dispatch_semaphore_create(val)`.
  - Returns `0` on success, `-1` on failure, and sets `errno = ENOMEM` on alloc failure.
- `#define sem_init compat_sem_init`

**Dependencies**
- `<dispatch/dispatch.h>` for GCD semaphore/time APIs.
- `<errno.h>` for POSIX-style error signaling.

**Integration Role**
- Acts as a drop-in header-level adapter in FFmpeg’s compat layer where POSIX semaphore APIs are expected but native semaphores may be unavailable or undesirable on the target platform.
- Keeps higher-level FFmpeg threading/synchronization call sites mostly unchanged.

**Risks / Caveats**
- This is macro-based API substitution; pointer semantics (`*psem`) must match calling code expectations.
- `sem_timedwait` uses `dispatch_walltime(val, 0)`; behavior depends on `val` being a compatible time structure for this call path.
- `sem_destroy` maps to `dispatch_release`, which is tied to manual reference management conventions; misuse could cause lifecycle issues.
- Return/error behavior may not exactly mirror all edge-case POSIX semaphore semantics.

**Study Notes**
- Verify where this header is selected in build config (Apple/Darwin paths).
- Cross-check callers for assumptions about exact `sem_*` return codes and timeout semantics.
- Compare with other FFmpeg semaphore compat headers to understand platform-specific divergence.

