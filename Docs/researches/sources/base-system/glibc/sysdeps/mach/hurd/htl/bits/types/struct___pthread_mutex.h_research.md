# Research: sources/base-system/glibc/sysdeps/mach/hurd/htl/bits/types/struct___pthread_mutex.h

Source group: `group-002795-a653c57b5c26`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/mach/hurd/htl/bits/types/struct___pthread_mutex.h`

### Purpose
Defines the internal/user-visible layout of `struct __pthread_mutex` for glibc’s Hurd HTL threading implementation, plus compile-time static initializer macros for normal, error-checking, and recursive mutex types.

### Important symbols and configuration
- `struct __pthread_mutex` fields:
  - `__lock`: lock word/state.
  - `__owner_id`: current owner thread ID tracking.
  - `__cnt`: recursion/count-related state.
  - `__shpid`: process/shared identity field (for sharing semantics).
  - `__type`: mutex kind encoding.
  - `__flags`: extra behavior flags.
  - trailing union:
    - `__reserved[2]` for ABI-stable storage.
    - `__pointer_aligned` to enforce pointer alignment.
- Static initializers:
  - `__PTHREAD_MUTEX_INITIALIZER` uses `__PTHREAD_MUTEX_TIMED`.
  - `__PTHREAD_ERRORCHECK_MUTEX_INITIALIZER` uses `__PTHREAD_MUTEX_ERRORCHECK + 1`.
  - `__PTHREAD_RECURSIVE_MUTEX_INITIALIZER` uses `__PTHREAD_MUTEX_RECURSIVE + 1`.
- Explicit ABI note: `+1` is kept for binary compatibility with the old `libpthread` implementation.

### Dependencies
- Includes `bits/types/struct___pthread_mutexattr.h` for mutex type constants such as:
  - `__PTHREAD_MUTEX_TIMED`
  - `__PTHREAD_MUTEX_ERRORCHECK`
  - `__PTHREAD_MUTEX_RECURSIVE`

### Integration role
- Serves as a low-level ABI contract between headers and pthread runtime code in this sysdeps target (`mach/hurd/htl`).
- Static initializer macros are consumed by higher-level pthread APIs/macros (e.g., public `PTHREAD_*_INITIALIZER` mappings) to produce correctly initialized objects at compile time.

### Risks / compatibility concerns
- Field order/size/alignment are ABI-sensitive; any change can break binary compatibility.
- The `+1` encoding quirk is fragile but necessary for legacy interoperability.
- Misuse of `__type` or mismatch with constants in related headers can silently alter mutex semantics.
- Union reuse means reserved storage must remain consistent with expected alignment and future extension constraints.

### Study notes
- Cross-check with:
  - corresponding mutexattr/type definitions (`struct___pthread_mutexattr.h`),
  - pthread lock/unlock implementation in the same `htl` sysdeps tree,
  - public `pthread_mutex_t` mapping for this target.
- Focus on how `__owner_id`, `__cnt`, and `__type` are interpreted in fast-path vs error-check/recursive paths.

