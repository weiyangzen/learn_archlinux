# Research: sources/base-system/sudo/src/regress/intercept/test_ptrace.c

Source group: `group-008398-98cbe192f841`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/src/regress/intercept/test_ptrace.c`

**Purpose**
- Linux regression test harness for sudo’s intercept path, specifically seccomp `SECCOMP_RET_TRAP` + `ptrace` handling.
- Runs a child shell under seccomp, has parent tracer seize/manage it, and exercises stop/continue + policy decisions.

**Important symbols / configuration**
- `#define HAVE_PTRACE_INTERCEPT` + `#include "exec_ptrace.c"`: pulls ptrace/intercept implementation directly into this test TU.
- `intercept_check_policy(...)`: fake policy engine; denies only when target command is the same inode/device as `/usr/bin/who`, otherwise allows (`POLICY_TEST`).
- `intercept_closure_reset(...)`: clears closure state but preserves `closure->details`.
- `init_debug_files(...)` + `-d` flag: maps debug levels to `exec@diag|info|debug`, output to `/dev/stderr`.
- `have_seccomp_action("trap")`: hard gate that kernel supports required seccomp behavior.
- Child setup: `prctl(PR_SET_NO_NEW_PRIVS, 1)` then `set_exec_filter()`, then `execl(shell, base, NULL)`.
- Parent setup: `exec_ptrace_seize(child, intercept_sv[0])`, then event loop with `waitpid(-1, ..., __WALL|WNOHANG)` and `exec_ptrace_stopped(...)`.
- Signal model: `SIGCHLD` handler flips `got_sigchld`; main loop uses `sigsuspend()`.

**Dependencies**
- Strongly Linux-specific APIs: seccomp, ptrace, `prctl`, `__WALL`, Unix `socketpair`.
- Sudo internals/macros: debug framework, fatal/warn helpers, i18n wrappers, suspend helpers, intercept types (`struct intercept_closure`, `struct command_details`).
- Runtime dependency on `/usr/bin/who` for the synthetic deny path.

**Integration role**
- Serves as a focused regression exerciser for sudo intercept internals, validating tracer/tracee control flow and policy callback behavior outside full sudo execution.
- Useful for validating behavior changes in `exec_ptrace.c` and seccomp filter plumbing.

**Risks / fragility**
- Path assumption: `/usr/bin/who` may not exist or may differ in non-standard systems, altering deny-case coverage.
- Include-by-source (`exec_ptrace.c`) couples tightly to internals and compile context.
- Signal/wait logic is subtle; missed `SIGCHLD`/unexpected child states can cause hard-to-debug hangs.
- Linux-only; not portable by design.

**Study notes**
- Read alongside `exec_ptrace.c` to map exact state transitions in `exec_ptrace_seize`, `exec_ptrace_stopped`, and `set_exec_filter`.
- Track parent/child handshake via `intercept_sv` to understand when tracer grants child progress.
- For behavior checks, test both default shell and a command symlinked to `/usr/bin/who` to hit allow/deny branches.

