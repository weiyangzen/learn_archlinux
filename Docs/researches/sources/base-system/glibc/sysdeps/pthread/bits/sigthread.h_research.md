# Research: sources/base-system/glibc/sysdeps/pthread/bits/sigthread.h

Source group: `group-002982-12f52f18f089`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/pthread/bits/sigthread.h`

### Purpose
- Declares thread-aware signal APIs for glibc’s pthread/signal interface layer.
- Provides per-thread signal mask control and targeted signal delivery, rather than process-wide-only signal handling.
- Acts as an internal `bits/` header included via public headers (`<signal.h>` / pthread context), not for direct user inclusion.

### Important symbols and configuration
- Include guard: `_BITS_SIGTHREAD_H`.
- Inclusion constraint:
  - Compile-time error unless `_SIGNAL_H` or `_PTHREAD_H` is already defined.
- Core declarations:
  - `int pthread_sigmask(int __how, const __sigset_t *__newmask, __sigset_t *__oldmask) __THROW;`
  - `int pthread_kill(pthread_t __threadid, int __signo) __THROW;`
- GNU extension gate:
  - Under `__USE_GNU`:
    - `int pthread_sigqueue(pthread_t __threadid, int __signo, const union sigval __value) __THROW;`
- Uses `__THROW` ABI/exception annotation style common in glibc headers.

### Dependencies
- Requires signal/pthread header inclusion context (`_SIGNAL_H` / `_PTHREAD_H`).
- Includes `<bits/types/__sigset_t.h>` for internal signal-set type.
- Depends on `pthread_t` and `union sigval` types being available via surrounding public headers.

### Integration role
- Bridges POSIX threads and signal subsystems in glibc API surface.
- Enables libc and applications to:
  - Adjust calling thread signal masks (`pthread_sigmask`).
  - Send signals to specific threads (`pthread_kill`).
  - Optionally queue signal payloads to threads in GNU mode (`pthread_sigqueue`).
- Supports correct multithreaded signal semantics expected by higher-level runtime code.

### Risks / edge considerations
- Direct inclusion is prohibited; bypassing expected include order can break type availability and portability.
- `pthread_sigqueue` is GNU-specific (`__USE_GNU`), so feature-test macros affect API visibility and portability.
- Misuse risks are semantic/runtime (wrong signal numbers, mask operations, async-signal interactions), not evident in this declaration-only file.
- ABI sensitivity: internal names/types/macros (`__sigset_t`, `__THROW`) are glibc-specific implementation details.

### Study notes
- This file is declarative only; behavior is implemented elsewhere.
- Key takeaway for architecture research: glibc isolates thread-signal API declarations in a `bits/` layer with strict include discipline and feature gating.
- For deeper analysis, pair with implementation sites of `pthread_sigmask`, `pthread_kill`, and `pthread_sigqueue` plus feature-test macro handling in public headers.

