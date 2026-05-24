# Research: sources/base-system/glibc/sysdeps/unix/syscall-template.S

Source group: `group-003045-b0040aea2ae3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/Implies`
- **Purpose:** Declares that `sysdeps/unix` implies `posix` sysdeps selection.
- **Important symbols/config:** Single token `posix`; used by glibc sysdeps resolution.
- **Dependencies:** glibc build sysdeps resolver.
- **Integration role:** Ensures POSIX-layer defaults are included when Unix sysdeps are active.
- **Risks:** Wrong/improper implication would change selected implementations globally.
- **Study notes:** Small but high-impact in build-time feature composition.

### `sources/base-system/glibc/sysdeps/unix/Makefile`
- **Purpose:** Core Unix sysdeps build logic, especially syscall-stub generation pipeline.
- **Important symbols/config:** `compile-syscall`, `sysd-syscalls`, `unix-syscalls`, `unix-extra-syscalls`, `unix-stub-syscalls`, `stub-syscalls.c`.
- **Dependencies:** `make-syscalls.sh`, per-dir `syscalls.list`, optional `arch-syscall.h`, libc module stamps, assembler+CPP toolchain.
- **Integration role:** Collects syscall metadata, generates make rules and fallback stubs, and feeds assembly template compilation.
- **Risks:** Generated-code path is complex; versioned symbol alias generation and ENOSYS stub generation are easy regression points.
- **Study notes:** Key orchestration file for how `syscalls.list` becomes real objects.

### `sources/base-system/glibc/sysdeps/unix/confstr.h`
- **Purpose:** Defines default `_CS_PATH` string.
- **Important symbols/config:** `CS_PATH "/bin:/usr/bin"`.
- **Dependencies:** `confstr` implementation elsewhere consuming this macro.
- **Integration role:** Provides POSIX path default for Unix base.
- **Risks:** Path policy mismatch can affect process spawning/search assumptions.
- **Study notes:** Tiny config header with user-visible behavior impact.

### `sources/base-system/glibc/sysdeps/unix/get_child_max.c`
- **Purpose:** Runtime resolver for POSIX `{CHILD_MAX}` when not compile-time constant.
- **Important symbols/config:** `__get_child_max`, `RLIMIT_NPROC`, `__getrlimit`, `RLIM_INFINITY`.
- **Dependencies:** resource limit APIs and kernel support for `RLIMIT_NPROC`.
- **Integration role:** Supplies limit fallback logic for sysconf-like queries.
- **Risks:** Returns `-1` when unavailable/infinite; callers must interpret correctly.
- **Study notes:** Behavior gated by `#ifndef CHILD_MAX` and `#ifdef RLIMIT_NPROC`.

### `sources/base-system/glibc/sysdeps/unix/getlogin.c`
- **Purpose:** Non-reentrant `getlogin` via tty→utmp lookup.
- **Important symbols/config:** static `name[UT_NAMESIZE+1]`, `__ttyname_r`, `__setutent/__getutline_r/__endutent`.
- **Dependencies:** utmp database and fd `0` being a tty.
- **Integration role:** Traditional login-name API with static storage semantics.
- **Risks:** Not thread-safe (static buffer, unlocked utmp traversal); fd0 dependency often surprises callers; errno remap `ESRCH→ENOENT`.
- **Study notes:** Explicitly follows historical behavior of using stdin terminal, not controlling terminal abstraction.

### `sources/base-system/glibc/sysdeps/unix/getlogin_r.c`
- **Purpose:** Reentrant/thread-safer login-name lookup.
- **Important symbols/config:** `__getlogin_r`, utmp private lock `__libc_utmp_lock`, `ERANGE` handling, weak alias to `getlogin_r`.
- **Dependencies:** `utmp-private.h`, libc internal utmp entry points, `__ttyname_r`.
- **Integration role:** Thread-safe variant used by callers needing explicit buffer control.
- **Risks:** Still depends on utmp freshness and fd0 tty; buffer sizing errors return `ERANGE`.
- **Study notes:** Lock covers set/get/end utmp sequence to avoid races.

### `sources/base-system/glibc/sysdeps/unix/getpagesize.c`
- **Purpose:** Provides `getpagesize`.
- **Important symbols/config:** `__getpagesize`; fallback precedence `EXEC_PAGESIZE` > `NBPG*CLSIZE` > `NBPC`; weak alias `getpagesize`.
- **Dependencies:** platform macros from `<sys/param.h>`.
- **Integration role:** Legacy page-size API compatibility.
- **Risks:** Macro-based values may differ from runtime `sysconf` on unusual systems.
- **Study notes:** Pure compile-time derivation, no syscall path here.

### `sources/base-system/glibc/sysdeps/unix/grantpt.c`
- **Purpose:** Implements `grantpt` ownership/mode adjustment for PTY slave.
- **Important symbols/config:** `pts_name`, `__ptsname_internal`, `TTY_GROUP`, `HAVE_PT_CHOWN`, `_PATH_PT_CHOWN`, helper exit codes.
- **Dependencies:** pty naming/stat/chown/chmod, group lookup (`getgrnam_r`), optional privileged helper binary.
- **Integration role:** Security-sensitive PTY setup step before `unlockpt`/slave use.
- **Risks:** Complex fallback/error mapping; helper execution path (`fork/exec/wait`) and mode/group policy differences when `pt_chown` unavailable.
- **Study notes:** Includes conservative behavior when kernel is expected to enforce PTY permissions.

### `sources/base-system/glibc/sysdeps/unix/ifreq.c`
- **Purpose:** Builds interface list via `SIOCGIFCONF`.
- **Important symbols/config:** `__ifreq`, dynamic `ifc.ifc_buf` growth loop, `_HAVE_SA_LEN` conditional counting.
- **Dependencies:** socket ioctl path, `__opensock`, `realloc`, optional variable-length sockaddr handling.
- **Integration role:** Internal helper for network-interface enumeration.
- **Risks:** ioctl buffer sizing heuristics can be fragile on odd kernels; realloc failure returns empty result.
- **Study notes:** Caller receives ownership of returned allocated `ifreq` buffer.

### `sources/base-system/glibc/sysdeps/unix/make-syscalls.sh`
- **Purpose:** Generates make rules for thin assembly syscall wrappers from `syscalls.list`.
- **Important symbols/config:** argument signature grammar (`E`, `V`, `U`, etc.), call-number detection via `SYS_ify`, versioned alias emission, `unix-stub-syscalls`.
- **Dependencies:** `sed`, shell tools, `asm_CPP`, `sysdep.h`, per-dir syscall lists.
- **Integration role:** Central codegen layer connecting declarative syscall metadata to build artifacts.
- **Risks:** String/sed-heavy logic is brittle; version/compat alias handling is subtle and ABI-critical.
- **Study notes:** Understand this script together with `syscall-template.S` and `sysdeps/unix/Makefile`.

### `sources/base-system/glibc/sysdeps/unix/setxid.h`
- **Purpose:** Unix default for inline setxid syscall macro.
- **Important symbols/config:** `INLINE_SETXID_SYSCALL(name, nr, args...)` → `INLINE_SYSCALL`.
- **Dependencies:** `sysdep.h` inline syscall machinery.
- **Integration role:** Shared abstraction for set*id wrappers across sysdeps.
- **Risks:** Arch/sysdeps overrides may differ; wrong mapping affects credential-change behavior.
- **Study notes:** Minimal shim; real behavior lives in arch `INLINE_SYSCALL`.

### `sources/base-system/glibc/sysdeps/unix/sockatmark.c`
- **Purpose:** Implements `sockatmark` using ioctl.
- **Important symbols/config:** `SIOCATMARK`, `__ioctl`.
- **Dependencies:** socket/ioctl support in kernel.
- **Integration role:** OOB mark status API for stream sockets.
- **Risks:** Returns raw ioctl-provided mark; ioctl failure path only gives `-1`/errno.
- **Study notes:** Straight passthrough wrapper, no cancellation logic.

### `sources/base-system/glibc/sysdeps/unix/syscall-template.S`
- **Purpose:** Assembly template included by generated stub units.
- **Important symbols/config:** required defines `SYSCALL_NAME`, `SYSCALL_NARGS`, `SYSCALL_SYMBOL`, `SYSCALL_NOERRNO`, `SYSCALL_ERRVAL`, optional `SYSCALL_ULONG_ARG_{1,2}`.
- **Dependencies:** arch `sysdep.h` macros (`PSEUDO`, `ret`, variants), generated compile stream from `make-syscalls.sh`.
- **Integration role:** Single template that standardizes normal/noerrno/errval syscall wrapper shapes and hidden defs.
- **Risks:** ABI-sensitive; wrong macro setup can silently alter calling or errno behavior.
- **Study notes:** Key split: three wrapper classes (normal, noerrno, errval).

### `sources/base-system/glibc/sysdeps/unix/syscall.S`
- **Purpose:** Implements generic `syscall(2)` entry using indirect syscall convention.
- **Important symbols/config:** `SYS_syscall` default `0`, `SYSCALL(syscall, 1)`.
- **Dependencies:** architecture `SYSCALL/PSEUDO_END` macro semantics and kernel support for syscall-number-in-arg convention.
- **Integration role:** Fallback libc `syscall` function when arch uses this mechanism.
- **Risks:** Assumes syscall `0` indirect behavior; not universally valid outside matching arch conventions.
- **Study notes:** Very small assembly wrapper, highly architecture-contract dependent.

### `sources/base-system/glibc/sysdeps/unix/syscalls.list`
- **Purpose:** Declarative inventory of Unix syscall wrappers to generate.
- **Important symbols/config:** columns `File/Caller/Syscall/Args/Strong/Weak`; signatures (e.g., `Ci:...`, `Ei:`), alias sets.
- **Dependencies:** consumed by `make-syscalls.sh`; symbols/macros interpreted via template+sysdep macros.
- **Integration role:** Primary data source defining which wrappers exist and naming/ABI aliasing.
- **Risks:** Incorrect signature or aliasing breaks ABI, cancellation behavior, or errno handling.
- **Study notes:** `C`-prefixed signatures mark cancellable wrapper generation intent in surrounding machinery.

### `sources/base-system/glibc/sysdeps/unix/sysdep.h`
- **Purpose:** Unix-layer syscall macro framework bridging generic and arch-specific syscall machinery.
- **Important symbols/config:** `SYSCALL`, `INLINE_SYSCALL_CALL`, `INTERNAL_SYSCALL_CALL`, cancellation families (`SYSCALL_CANCEL`, `INTERNAL_SYSCALL_CANCEL`), 7-arg cancellation support guards.
- **Dependencies:** `<sysdeps/generic/sysdep.h>`, arch-provided low-level macros, `<sys/syscall.h>`, thread/cancellation internals.
- **Integration role:** Foundation header used by C and assembly syscall wrappers throughout Unix sysdeps.
- **Risks:** Macro complexity is high; duplication/conditional paths can cause subtle compile/ABI/cancellation regressions.
- **Study notes:** Central file for understanding glibc syscall invocation layers (normal, internal, no-cancel, cancel-aware).

