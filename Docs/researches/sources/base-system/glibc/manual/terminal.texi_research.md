# Research: sources/base-system/glibc/manual/terminal.texi

Source group: `group-002426-b1f5f897350b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/manual/terminal.texi`

**Purpose**
- Defines glibc manual coverage for low-level terminal/TTY interfaces: detection, mode control (`termios`), line discipline, flow control, special chars, noncanonical reads, passphrase input, and pseudo-terminals.

**Important Symbols / Configuration**
- Core APIs: `isatty`, `ttyname`, `ttyname_r`, `tcgetattr`, `tcsetattr`, `tcsendbreak`, `tcdrain`, `tcflush`, `tcflow`.
- Core data/types/macros: `struct termios`, `tcflag_t`, `cc_t`, `NCCS`, `c_iflag/c_oflag/c_cflag/c_lflag/c_cc`.
- Key mode bits:
  - Input: `INPCK`, `IGNPAR`, `PARMRK`, `ISTRIP`, `IXON`, `IXOFF`, `ICRNL`, etc.
  - Output: `OPOST`, `ONLCR`, `OXTABS`, etc.
  - Control: `CLOCAL`, `HUPCL`, `CREAD`, `CSIZE`/`CS5..CS8`, `PARENB`, `PARODD`.
  - Local: `ICANON`, `ECHO`, `ISIG`, `IEXTEN`, `TOSTOP`, BSD extras.
- Speed interfaces:
  - POSIX `speed_t` (`cfgetispeed`, `cfsetospeed`, etc., `B*` constants).
  - GNU `baud_t` numeric interface (`cfgetibaud`, `cfsetbaud`, `BAUD_MAX`).
- PTY lifecycle: `posix_openpt`/`getpt` -> `grantpt` -> `unlockpt` -> `ptsname`/`ptsname_r`; BSD `openpty`/`forkpty`.

**Dependencies**
- Headers: `unistd.h`, `termios.h`, `stdlib.h`, `fcntl.h`, `sgtty.h`, `pty.h`.
- Heavy cross-links to job control, signals, low-level I/O, feature-test macros, and standards sections.
- Mix of POSIX, BSD, GNU, and Linux/Hurd-specific behavior.

**Integration Role**
- Acts as canonical behavioral contract for terminal APIs in the manual.
- Documents portability boundaries (POSIX vs BSD/GNU extension) and safety annotations (`@safety`) used consistently across manual quality/process.

**Risks / Gotchas**
- Terminal attributes are device-wide, persistent, and shared across FDs/processes; easy to cause global side effects.
- Non-portable flags (`IXANY`, `CIGNORE`, many BSD bits) can silently break cross-platform assumptions.
- `tcsetattr` from background jobs can trigger `SIGTTOU`.
- `getpass` is marked thread-unsafe and behavior differs across libcs.
- `openpty`/`forkpty` `name` argument is explicitly warned as overflow-prone.
- MIN/TIME noncanonical behavior is subtle and easy to mis-handle.

**Study Notes**
- First-pass mental model: `ICANON` + `ECHO` + `ISIG` define user-visible behavior; `c_cc[]` defines control chars.
- Use “read-modify-write existing termios” pattern, never blind overwrite.
- For PTY work, memorize the safe sequence and prefer `ptsname_r` over static-buffer variants.

---

## FILE: `sources/base-system/glibc/manual/texis.awk`

**Purpose**
- AWK helper that emits a Make-style variable assignment listing `.texi` inputs and transitive `@include` files.

**Important Symbols / Configuration**
- `BEGIN` block drives all logic.
- Prints:
  - Header: `texis = \`
  - Then each input file and discovered include with trailing `\`.
- Uses stack-like array `input[s]` and nested loop:
  - For each CLI file (`ARGV[1..ARGC-1]`), repeatedly `getline < input[s]`.
  - On `@include`, pushes included filename (`$2`) and scans it.

**Dependencies**
- Requires awk with `getline < file` and `close(file)` semantics.
- Depends on Texinfo include lines being simple `@include <path>` tokenization (`$1/$2` split).

**Integration Role**
- Likely used in build tooling to generate dependency lists for manual sources (inference from `texis = \` output format).

**Risks / Gotchas**
- No cycle detection: recursive include loops can cause repeated traversal/non-termination risk.
- Relative include paths are resolved by current working directory/runtime context, not source-file directory.
- Whitespace/quoting variations in `@include` lines may be missed due to strict `$1 == "@include"` parsing.

**Study Notes**
- Simple DFS-like include expansion via manual stack; concise but intentionally minimal parser.
- Good candidate for hardening if include graph complexity grows (visited set + path normalization).

---

## FILE: `sources/base-system/glibc/manual/threads.texi`

**Purpose**
- Main glibc threading chapter: ISO C threads (`threads.h`), POSIX threads (`pthread`), synchronization primitives, GNU extensions, and Linux restartable sequences notes.

**Important Symbols / Configuration**
- ISO C coverage:
  - Return enums: `thrd_success`, `thrd_error`, etc.
  - Thread APIs: `thrd_create/join/detach/exit/sleep/yield`.
  - One-time init: `once_flag`, `call_once`.
  - Mutex/CV/TLS: `mtx_*`, `cnd_*`, `tss_*`, `thread_local`.
- POSIX coverage:
  - Core lifecycle (`pthread_create/join/detach`), attrs, keys, semaphores, barriers, spinlocks, mutexes.
  - POSIX.1-2024 explicit-clock waits: `pthread_cond_clockwait`, `pthread_rwlock_clock*`, `sem_clockwait`.
- GNU/Linux extensions:
  - `pthread_*_np` defaults/sigmask/affinity/join variants/thread naming.
  - `__libc_single_threaded` optimization hook.
  - RSEQ integration: `struct rseq`, `__rseq_offset`, `__rseq_size`, `RSEQ_SIG`.

**Dependencies**
- Headers across domains: `threads.h`, `pthread.h`, `semaphore.h`, `sys/single_threaded.h`, `sys/rseq.h`.
- Uses `@manpagefunctionstub` for many POSIX APIs, indicating split ownership between manual and man-pages content.

**Integration Role**
- Bridges standards (C11/C23, POSIX 2008/2024) with glibc-specific behavior and safety metadata.
- Serves as top-level navigation hub into deeper thread/sync docs.

**Risks / Gotchas**
- Many APIs explicitly document undefined behavior on misuse (double join/detach, destroying in-use locks/CVs/barriers).
- Safety annotations show AS/AC caveats for several calls; cancellation and signal contexts are non-trivial.
- Chapter contains intentionally incomplete areas (`FIXME` list of undocumented pthread APIs), so documentation coverage is uneven.
- Mixed standard/extension APIs increase portability risk if code assumes GNU/Linux-only behavior.

**Study Notes**
- Treat this file as taxonomy + contracts, not full operational guidance for every pthread call.
- Focus review on places where semantics differ by clock source, cancellation behavior, or lifecycle ownership.
- For portability, separate ISO C thread API usage from GNU `_np`/Linux-specific features early in design.

