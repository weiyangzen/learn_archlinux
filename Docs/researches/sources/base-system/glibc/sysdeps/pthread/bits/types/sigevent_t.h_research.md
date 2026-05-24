# Research: sources/base-system/glibc/sysdeps/pthread/bits/types/sigevent_t.h

Source group: `group-002983-da83aeeb80bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/pthread/bits/types/sigevent_t.h`

### Purpose
Defines `sigevent_t` (as `typedef struct sigevent`) for glibc pthread-enabled sysdeps, representing how async events (timers/AIO/etc.) deliver notification and user payload.

### Important symbols / configuration
- Include guard: `__sigevent_t_defined`.
- `sigevent_t` fields:
  - `__sigval_t sigev_value`: app-defined value carried with notification.
  - `int sigev_signo`: signal number for signal-based notification.
  - `int sigev_notify`: notification mode selector (policy encoded elsewhere).
  - `void (*sigev_notify_function)(__sigval_t)`: callback entry for function/thread-style notify.
  - `pthread_attr_t *sigev_notify_attributes`: attributes for thread-based notify (comment notes it is effectively `pthread_attr_t` usage).

### Dependencies
- `<bits/types.h>`
- `<bits/types/__sigval_t.h>` for `__sigval_t`
- `<bits/pthreadtypes.h>` for `pthread_attr_t`

### Integration role
This is a low-level ABI-facing type definition used by higher libc/POSIX interfaces that accept `struct sigevent` (e.g., timer and async notification APIs). It bridges signal payload type (`sigval`) and pthread notify attributes in one transport struct.

### Risks / gotchas
- ABI sensitivity: field order/types must remain stable.
- `sigev_notify_attributes` is a pointer; lifetime/ownership is external to this struct.
- Semantics of `sigev_notify` and valid combinations with other fields are not enforced here; validation happens in calling APIs.

### Study notes
- This header is type-only; constants/enums for notify modes and behavior rules are defined elsewhere.
- The comment “Really pthread_attr_t.” highlights internal/header-layer type plumbing rather than separate opaque type design.

