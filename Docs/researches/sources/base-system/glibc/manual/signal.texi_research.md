# Research: sources/base-system/glibc/manual/signal.texi

Source group: `group-002422-f48e1adfd679`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/manual/signal.texi`

**Purpose**
- Core GNU C Library manual chapter for Unix/POSIX signal handling.
- Defines conceptual model (generation, pending, delivery, default/handler/ignore actions) and practical APIs for handling, blocking, waiting, and sending signals.
- Serves as both reference and guidance, with portability notes and anti-pattern warnings.

**Important Symbols / Configuration**
- Signal constants and categories: `SIG*` macros (`SIGTERM`, `SIGINT`, `SIGKILL`, `SIGCHLD`, `SIGPIPE`, `SIGUSR1/2`, etc.), `NSIG`.
- Action APIs/types: `signal`, `sigaction`, `struct sigaction`, `sighandler_t`, `SIG_DFL`, `SIG_IGN`, `SIG_ERR`.
- Mask/set APIs: `sigset_t`, `sigemptyset`, `sigfillset`, `sigaddset`, `sigdelset`, `sigismember`, `sigprocmask`, `sigpending`.
- Wait/suspend APIs: `pause`, `sigsuspend`.
- Send APIs: `raise`, `kill`, `tgkill`, `killpg`.
- Alt stack APIs: `sigaltstack`, legacy `sigstack`, `stack_t`, `SIGSTKSZ`, `MINSIGSTKSZ`.
- Behavior flags/macros: `SA_RESTART`, `SA_SIGINFO`, `SA_NOCLDSTOP`, `SA_NOCLDWAIT`, `SA_NODEFER`, `SA_ONSTACK`, `SA_RESETHAND`.
- Compatibility knobs: `sysv_signal`, `ssignal`, `siginterrupt`, feature-test note around `_XOPEN_SOURCE`.
- Safety/attributes are documented inline (`@safety{...}`), including MT/AS/AC safety caveats.

**Dependencies**
- Headers explicitly referenced: `signal.h`, `string.h`, `unistd.h` (plus `stdio.h`, `setjmp.h` in examples).
- Cross-manual dependencies: job control, process creation/exec/wait, I/O primitives, resource limits, sockets/pipes, special terminal characters.
- Kernel/OS behavior dependencies are called out (POSIX vs BSD vs SVID vs GNU/Hurd/Linux differences).

**Integration Role**
- Sits as a major chapter in the glibc manual (`@chapter Signal Handling`) with many `@node`/`@menu` links, so it is a navigation hub for signal semantics across libc docs.
- Connects API reference with operational patterns (cleanup-on-termination, EINTR handling, SIGCHLD loops, critical sections).
- Encodes portability contracts and expected semantics for consumers of glibc documentation.

**Risks / Pitfalls Highlighted**
- `signal` semantic differences across systems; mixed `signal` + `sigaction` usage can corrupt expectations.
- Async-signal-safety hazards: non-reentrant functions, `malloc/free`, stdio usage, and `errno` clobbering in handlers.
- Timing/race errors: `pause` check-then-sleep race, non-atomic shared state, merged same-type signals.
- Misuse of blocking: trying to block/ignore `SIGKILL`/`SIGSTOP`; blocking fatal program-error signals can make state unrecoverable.
- Threading caveat: `sigprocmask` behavior is unspecified in multithreaded processes; use `pthread_sigmask`.
- EINTR/restart complexity around interrupted primitives and partial I/O transfer behavior.

**Study Notes**
- Prefer `sigaction` over `signal` for robust/portable async handling.
- Keep handlers minimal: set `volatile sig_atomic_t` flags; do heavy work in main flow.
- Use canonical patterns from examples:
  - block+critical section with `sigprocmask`,
  - reliable wait loop with `sigsuspend`,
  - SIGCHLD drain loop with `waitpid(..., WNOHANG|WUNTRACED)`,
  - restore default and re-raise for correct termination status/core behavior.
- Treat this file as normative behavior guidance plus portability caveats, not just API signatures.

