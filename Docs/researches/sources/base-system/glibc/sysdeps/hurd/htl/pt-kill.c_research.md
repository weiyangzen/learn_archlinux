# Research: sources/base-system/glibc/sysdeps/hurd/htl/pt-kill.c

Source group: `group-002707-64472b99a6cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/hurd/htl/pt-kill.c`

### Purpose
Hurd/HTL-specific implementation of `pthread_kill`, mapping POSIX thread-directed signaling onto GNU Hurd signal-state machinery.

### Important symbols and configuration
- `__pthread_kill(pthread_t thread, int sig)`: core implementation.
- `__pthread_getid(thread)`: resolves opaque `pthread_t` to internal `struct __pthread *`.
- `pthread->kernel_thread == MACH_PORT_DEAD`: special-case for dead kernel thread port.
- `_hurd_thread_sigstate(pthread->kernel_thread)`: fetches per-thread Hurd signal state (`struct hurd_sigstate`).
- `struct hurd_signal_detail detail`: populated with `code = sig`, `exc = 0`, `error = 0`.
- `__spin_lock(&ss->lock)` then `_hurd_raise_signal(ss, sig, &detail)`: synchronized signal raise path.
- ABI/export glue:
  - `versioned_symbol(libc, __pthread_kill, pthread_kill, GLIBC_2_43)`
  - `compat_symbol(libpthread, __pthread_kill, pthread_kill, GLIBC_2_12)` under `OTHER_SHLIB_COMPAT`.

### Dependencies
- Public/system headers: `pthread.h`, `signal.h`, `assert.h`, `hurd/signal.h`.
- Internal glibc/Hurd headers: `pt-internal.h`, `shlib-compat.h`, `ldsodefs.h`.
- Relies on Hurd internals for thread signal state and delivery (`_hurd_thread_sigstate`, `_hurd_raise_signal`).

### Integration role
- Sits in `sysdeps/hurd/htl`, so it is the Hurd backend for `pthread_kill`.
- Ensures symbol version continuity across `libc` and older `libpthread` ABI ranges.
- Preserves expected `pthread_kill` semantics for:
  - invalid thread (`ESRCH`)
  - signal 0 probe (`0`)
  - dead-but-still-valid pthread ID (`0`, no delivery attempt).

### Risks / edge cases
- Returns success when `kernel_thread` is `MACH_PORT_DEAD`; this is intentional but can hide failed delivery from callers expecting stricter behavior.
- Locking contract is implicit: function takes `ss->lock` and directly returns `_hurd_raise_signal(...)`; correctness depends on `_hurd_raise_signal` handling lock/unlock as expected.
- `assert(ss)` means debug-time crash if sigstate retrieval fails unexpectedly; non-assert builds skip this check.

### Study notes
- Compare with Linux/NPTL `pthread_kill` to understand cross-platform semantic differences (especially dead-thread handling).
- Trace `_hurd_raise_signal` implementation to confirm lock lifecycle and delivery guarantees.
- Symbol-version macros here are key for glibc’s ABI migration (`libpthread` merge history).

