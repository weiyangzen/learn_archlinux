# Research: sources/base-system/glibc/manual/platform.texi

Source group: `group-002420-e7af7814360f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/manual/nss.texi`
- **Purpose:** Main glibc manual chapter for NSS: architecture, `nsswitch.conf` policy model, and backend/module ABI expectations.
- **Important symbols/configuration:** NSS databases (`passwd`, `group`, `hosts`, etc.); service entries (`files`, `db`, `dns`, `nis`, `nisplus`); action clauses (`[STATUS=ACTION]` with `success|notfound|unavail|tryagain` and `return|continue|merge`); backend naming (`libnss_<service>.so.2`, `_nss_<service>_<op>`); `enum nss_status`.
- **Dependencies:** `/etc/nsswitch.conf`; dynamic loader resolution of `libnss_*`; libc reentrant lookup APIs and `errno`/`h_errno` propagation conventions.
- **Integration role:** Defines how libc lookup entry points dispatch to pluggable NSS backends and how status codes drive fallback/termination.
- **Risks:** Misordered/incorrect action clauses can silently change resolution behavior; `merge` is narrowly valid; missing/incompatible NSS modules break lookups.
- **Study notes:** Pay attention to default behavior when `nsswitch.conf` is absent and to glibc-specific (non-Solaris-compatible) internal ABI details.

## `sources/base-system/glibc/manual/nsswitch.texi`
- **Purpose:** Embedded example/default `nsswitch.conf` snippet referenced by the NSS chapter.
- **Important symbols/configuration:** Sample ordering like `passwd/group: db files`, `hosts: files dns`.
- **Dependencies:** Assumes `libnss_db`, `libnss_files`, and `libnss_dns` availability.
- **Integration role:** Concrete policy example for NSS parser/dispatch semantics.
- **Risks:** Blind reuse on systems lacking `db` backend can cause `unavail` paths and slower fallback behavior.
- **Study notes:** Useful baseline for distro policy comparisons during name-resolution debugging.

## `sources/base-system/glibc/manual/pattern.texi`
- **Purpose:** Pattern/text-matching chapter covering `fnmatch`, `glob/glob64`, POSIX regex (`reg*`), and `wordexp`.
- **Important symbols/configuration:** `fnmatch` flags (`FNM_*` incl. GNU extensions), `glob_t`/`glob64_t` and `GLOB_*` flags, `regex_t`/`regmatch_t` APIs, `WRDE_*` flags/errors.
- **Dependencies:** `fnmatch.h`, `glob.h`, `regex.h`, `wordexp.h`; locale/collation behavior; filesystem calls; shell-like expansion behavior for `wordexp`.
- **Integration role:** Documents matching/expansion primitives used across shells, utilities, and config parsers.
- **Risks:** `wordexp` can execute commands unless constrained (`WRDE_NOCMD`); safety/cancellation caveats; subtle flag interactions (`GLOB_APPEND`, `GLOB_DOOFFS`, etc.).
- **Study notes:** Keep POSIX vs GNU extension behavior separate; ensure locale consistency between regex compile/execute phases.

## `sources/base-system/glibc/manual/pipe.texi`
- **Purpose:** IPC chapter for anonymous pipes, FIFOs, and `popen`/`pclose`.
- **Important symbols/configuration:** `pipe`, `mkfifo`, `popen`, `pclose`, `PIPE_BUF`, `SIGPIPE`/`EPIPE`.
- **Dependencies:** `unistd.h`, `stdio.h`, `sys/stat.h`; process model (`fork`/`exec`) and filesystem namespace for FIFOs.
- **Integration role:** Bridges low-level FD-based IPC with stdio-managed subprocess communication.
- **Risks:** FIFO/pipe deadlocks from endpoint coordination mistakes; unexpected process termination via `SIGPIPE`; write interleaving beyond `PIPE_BUF`.
- **Study notes:** `popen` simplifies flow but trades away explicit fd/process control.

## `sources/base-system/glibc/manual/platform.texi`
- **Purpose:** Architecture-specific API appendix (PowerPC, RISC-V, x86).
- **Important symbols/configuration:** PowerPC timebase/PPR helpers; RISC-V `__riscv_flush_icache`; x86 feature-leaf/query helpers (`CPU_FEATURE_PRESENT`, `CPU_FEATURE_ACTIVE`) and feature catalog.
- **Dependencies:** Arch-specific headers (`sys/platform/ppc.h`, `sys/cachectl.h`, `sys/platform/x86.h`); ISA/OS support.
- **Integration role:** Exposes low-level platform capabilities for runtime tuning and feature-gated code paths.
- **Risks:** Non-portable by design; “present” vs “active” distinction can be misread; feature sets evolve across glibc versions.
- **Study notes:** Use as reference for guarded optimizations, not as generic cross-platform API surface.

## `sources/base-system/glibc/manual/probes.texi`
- **Purpose:** Manual for glibc SystemTap probes, especially malloc and non-local jump instrumentation.
- **Important symbols/configuration:** `memory_*` probe families (heap/arena/tcache/mallopt), `setjmp`/`longjmp`/`longjmp_target` probe points and argument contracts.
- **Dependencies:** SystemTap probe tooling plus glibc internal implementation details.
- **Integration role:** Observability/debugging interface for runtime diagnostics without relying on stable source-level internals.
- **Risks:** Probe names/arguments are not guaranteed stable across releases; scripts need version awareness.
- **Study notes:** Event timing matters (e.g., pre/post effects around heap ops and jump restoration stages).

## `sources/base-system/glibc/manual/process.texi`
- **Purpose:** Process lifecycle chapter: creation, execution replacement, IDs, waiting, and exit-status handling.
- **Important symbols/configuration:** `system`; `fork`/`_Fork`/`vfork`; exec family (`execve`, `execvp`, `fexecve`, etc.); IDs (`getpid`, `getppid`, `gettid`, `pthread_gettid_np`); wait macros/APIs (`waitpid`, `wait4`, `WIF*`, `WEXITSTATUS`).
- **Dependencies:** `unistd.h`, `sys/types.h`, `sys/wait.h`, `pthread.h`; Linux-specific behavior for some ID/pidfd-related content.
- **Integration role:** Core libc contract over kernel process semantics and parent/child orchestration patterns.
- **Risks:** `vfork` misuse can corrupt parent execution; cancellation points (`system`, waits) require cleanup discipline; PID/TID reuse hazards.
- **Study notes:** `_Fork` is highlighted for async-signal-safety contexts; exec inheritance rules (FDs/signals/IDs) are critical for secure subprocess design.

