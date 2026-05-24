# Research: sources/base-system/glibc/sysdeps/hurd/include/hurd/sigpreempt.h

Source group: `group-002709-3be5d092a07c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/hurd/include/hurd/fd.h`

- **Purpose**
  - Hurd/glibc wrapper extension around `<hurd/fd.h>` that adds cancellation-safe FD/port access helpers for libc-internal use.
- **Important symbols/config**
  - `struct _hurd_fd_port_use_data`: bundles `struct hurd_fd *`, userlinks, and acquired `io_t` ports (`port`, `ctty`) for cleanup.
  - `_hurd_fd_port_use_cleanup(void *arg)`: cancellation cleanup hook.
  - `HURD_DPORT_USE_CANCEL(fd, expr)`: convenience wrapper over descriptor lookup + cancel-safe port use.
  - `HURD_FD_PORT_USE_CANCEL(fd, expr)`: core macro:
    - enters `_hurd_critical_section_lock()`
    - locks `fd->port.lock`
    - returns `EBADF` if `port == MACH_PORT_NULL`
    - acquires `ctty` and `port` references
    - registers cleanup with `__libc_cleanup_push`
    - executes `expr`
    - always runs cleanup via `__libc_cleanup_pop(1)`.
  - `_ISOMAC` gates internal-only content; `libc_hidden_proto/def` controls symbol visibility.
- **Dependencies**
  - `<hurd/fd.h>` (via `#include_next`), `<libc-lock.h>`.
  - Critical-section helpers (`_hurd_critical_section_lock/unlock`), spin locks, `_hurd_port_get`, `_hurd_port_locked_get`, cancellation cleanup primitives.
- **Integration role**
  - Used by libc Hurd-side FD operations that must safely hold/release Mach port rights across thread cancellation and signal-interruption windows.
- **Risks**
  - Macro form can surprise with expression side effects/scope expectations (`port`, `ctty` locals).
  - Correctness depends on strict cleanup discipline and lock ordering.
  - `EBADF` path assumes `fd` and internal lock fields are valid before null-port check.
- **Study notes**
  - Compare against non-`*_CANCEL` macros in base Hurd headers to see exact extra guarantees.
  - Inspect `_hurd_fd_port_use_cleanup` implementation to confirm release/unlock order.

### `sources/base-system/glibc/sysdeps/hurd/include/hurd/port.h`

- **Purpose**
  - Wrapper over `<hurd/port.h>` adding generic cancellation-safe port-cell access.
- **Important symbols/config**
  - `struct _hurd_port_use_data`: `struct hurd_port *`, associated userlink, and acquired `mach_port_t`.
  - `_hurd_port_use_cleanup(void *arg)`: cancellation cleanup entrypoint.
  - `HURD_PORT_USE_CANCEL(portcell, expr)`:
    - acquires critical-section token
    - gets port with `_hurd_port_get`
    - pushes cleanup
    - unlocks critical section
    - evaluates `expr`
    - pops cleanup with execute flag `1`
    - preserves result type via `__typeof(expr)`.
  - Hidden symbol declarations for `_hurd_port_locked_get/_set`.
- **Dependencies**
  - `<hurd/port.h>` (`include_next`), `<libc-lock.h>`, critical section helpers, cleanup macros.
- **Integration role**
  - Lower-level primitive analogous to FD wrapper, reusable for non-FD Hurd port cells in libc internals.
- **Risks**
  - Same macro-evaluation caveats as FD variant.
  - Safety assumptions depend on `_hurd_port_use_cleanup` being cancellation-robust under partial acquisition.
- **Study notes**
  - Trace all internal callers of `HURD_PORT_USE_CANCEL` to map expected local variable naming conventions and result typing usage.

### `sources/base-system/glibc/sysdeps/hurd/include/hurd/signal.h`

- **Purpose**
  - Extends Hurd signal header with libc-internal inline helpers for per-thread sigstate lookup, critical-section signal deferral, and sigstate locking.
- **Important symbols/config**
  - Global lock: `extern struct mutex _hurd_siglock` (for `_hurd_sigstates` / related globals).
  - `_hurd_self_sigstate()`:
    - fast path: TLS (`THREAD_GETMEM`)
    - slow path: `__mach_thread_self()` + `_hurd_thread_sigstate()` + TLS cache + port deallocate.
  - `_hurd_critical_section_lock()`:
    - returns `NULL` if TLS unavailable (`__LIBC_NO_TLS()`) or already in critical section.
    - otherwise acquires `critical_section_lock` and returns sigstate token.
  - `_hurd_critical_section_unlock(void *token)`:
    - no-op on `NULL`
    - releases critical lock, checks pending-unblocked signals, posts signal message if needed.
  - `_hurd_sigstate_is_global_rcv(const ss)`:
    - checks global receiver state using `_hurd_global_sigstate` plus `ss->actions[0].sa_handler == SIG_IGN`.
  - `_hurd_sigstate_lock/unlock`:
    - conditional double-locking: global sigstate lock then thread-local lock; reverse on unlock.
  - Conditional inline exposure: `__USE_EXTERN_INLINES`, `IS_IN(libc)`, optional `IS_IN(libpthread)`.
  - Many `libc_hidden_proto/def` for internal signal/RPC plumbing.
- **Dependencies**
  - `<hurd/signal.h>` (`include_next`), `<bits/types/error_t.h>`, `<sigsetops.h>`, `<tls.h>`.
  - Mach APIs (`__mach_thread_self`, `__mach_task_self`, `__mach_port_deallocate`), spin locks, signal message posting (`__msg_sig_post`), sigset operations.
- **Integration role**
  - Core synchronization contract used by Hurd libc internals, including FD/port cancel wrappers: prevent handler execution in critical regions while preserving deferred delivery semantics.
- **Risks**
  - Lock-order correctness is critical (global-before-local); misuse can deadlock.
  - TLS-initialization bypass means some early paths intentionally skip critical locking.
  - Global-receiver predicate relies on signal-action state encoding; fragile if invariants change.
  - Pending-signal repost path is latency-sensitive and easy to regress.
- **Study notes**
  - Follow `_hurd_sigstate_pending`, `__sigthreadmask`, and `_hurd_raise_signal` implementations to complete delivery-path model.
  - Verify all callers pass back exact token from lock to unlock (no aliasing/mismatch).

### `sources/base-system/glibc/sysdeps/hurd/include/hurd/sigpreempt.h`

- **Purpose**
  - Wrapper for pre-POSIX Hurd signal preemption support (`<hurd/hurd/sigpreempt.h>`), with internal matching macro and globals.
- **Important symbols/config**
  - `HURD_PREEMPT_SIGNAL_P(preemptor, signo, sigcode)`:
    - true when `signo` is enabled in preemptor bitset and `sigcode` falls in inclusive `[first, last]`.
  - `extern struct hurd_signal_preemptor *_hurdsig_preemptors;`
  - `extern sigset_t _hurdsig_preempted_set;`
  - Comment documents lock discipline: globals protected by `_hurd_siglock`.
- **Dependencies**
  - Underlying Hurd preemptor type from included header, `sigset_t`, `__sigmask`, shared `_hurd_siglock`.
- **Integration role**
  - Global policy layer deciding which low-level Hurd signal codes are preempted before normal POSIX signal semantics take over.
- **Risks**
  - Range-based `sigcode` filtering assumes stable, ordered code domains.
  - Shared mutable globals require strict lock use; races could corrupt preemption behavior.
- **Study notes**
  - Locate definition of `struct hurd_signal_preemptor` and traversal logic of `_hurdsig_preemptors` to understand precedence/ordering rules.

