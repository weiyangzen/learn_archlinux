# Research: sources/base-system/glibc/sysdeps/unix/bsd/cmsg_nxthdr.c

Source group: `group-003048-1247930c0a96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/unix/bsd/Implies`
- **Purpose:** Declares that BSD sysdeps layer also implies `unix/inet` behavior for sockets/networking.
- **Important config:** Single line `unix/inet` drives sysdeps resolution order.
- **Dependencies:** Glibc sysdeps selection mechanism.
- **Integration role:** Ensures BSD build inherits common Unix internet/socket implementations.
- **Risks / study notes:** Wrong implies ordering can silently select unexpected implementations.

## `sources/base-system/glibc/sysdeps/unix/bsd/Makefile`
- **Purpose:** Adds BSD-specific routine build rule for socket subdir.
- **Important config:** `ifeq ($(subdir),socket) sysdep_routines += cmsg_nxthdr`.
- **Dependencies:** Glibc per-subdir make logic and symbol export setup.
- **Integration role:** Compiles BSD `cmsg_nxthdr` object into libc socket-related objects.
- **Risks / study notes:** Conditional scope means missing/renamed `subdir` would drop routine unexpectedly.

## `sources/base-system/glibc/sysdeps/unix/bsd/Versions`
- **Purpose:** Version-script entry for internal socket-control-message helper symbol.
- **Important symbols:** `__cmsg_nxthdr` under `GLIBC_2.2.5`.
- **Dependencies:** ELF symbol versioning in glibc.
- **Integration role:** Keeps ABI compatibility for inline/macro users expecting that symbol version.
- **Risks / study notes:** Version-script mistakes are ABI-breaking and hard to recover.

## `sources/base-system/glibc/sysdeps/unix/bsd/bsdtty.h`
- **Purpose:** Undefines many terminal-related macros before including ioctl definitions.
- **Important symbols/config:** Repeated `#undef` for speed constants, echo/job-control chars, control-char indexes.
- **Dependencies:** `<sys/ioctl.h>` and prior `<termios.h>`/bits headers macro namespace.
- **Integration role:** Avoids macro name collisions between termios-style and BSD ioctl-style headers.
- **Risks / study notes:** Heavy macro hygiene is fragile; repeated undef blocks suggest defensive cleanup and should be kept in sync with header sets.

## `sources/base-system/glibc/sysdeps/unix/bsd/cmsg_nxthdr.c`
- **Purpose:** Reuses Linux implementation for BSD.
- **Important symbols:** Includes `sysdeps/unix/sysv/linux/cmsg_nxthdr.c`.
- **Dependencies:** Linux-side implementation semantics must match BSD socket ancillary layout.
- **Integration role:** Minimizes duplicate logic for control message traversal.
- **Risks / study notes:** Portability assumption is explicit in comment; if BSD ABI diverges, this becomes subtle runtime breakage.

## `sources/base-system/glibc/sysdeps/unix/bsd/getpt.c`
- **Purpose:** Implements BSD PTY master discovery/open (`getpt`, `posix_openpt`).
- **Important symbols/config:** `_PATH_PTY`, `PTYNAME1`, `PTYNAME2`, `__bsd_openpt`, weak aliases.
- **Dependencies:** `__open`, `__mempcpy`, errno handling, BSD `/dev/ptyXY` naming.
- **Integration role:** Provides fallback PTY allocation path for BSD-style device naming.
- **Risks / study notes:** Linear scan over name space; behavior depends on legacy PTY node layout; stops early on `ENOENT` (assumes sparse naming semantics).

## `sources/base-system/glibc/sysdeps/unix/bsd/gtty.c`
- **Purpose:** Legacy `gtty` wrapper.
- **Important symbols:** `gtty`, `TIOCGETP`, `struct sgttyb`.
- **Dependencies:** `<sgtty.h>`, `__ioctl`.
- **Integration role:** Backward compatibility for old BSD tty API.
- **Risks / study notes:** Obsolete interface; modern termios users should not depend on sgtty semantics.

## `sources/base-system/glibc/sysdeps/unix/bsd/sigblock.c`
- **Purpose:** BSD entry point implemented via POSIX shared source.
- **Important symbols:** includes `sysdeps/posix/sigblock.c`.
- **Dependencies:** POSIX signal mask implementation.
- **Integration role:** Keeps BSD API surface with centralized behavior.
- **Risks / study notes:** Semantics depend on included POSIX file; verify BSD compatibility expectations there.

## `sources/base-system/glibc/sysdeps/unix/bsd/sigsetmask.c`
- **Purpose:** BSD `sigsetmask` through POSIX shared implementation.
- **Important symbols:** includes `sysdeps/posix/sigsetmask.c`.
- **Dependencies:** POSIX signal mask logic.
- **Integration role:** Avoids duplicate signal-mask code.
- **Risks / study notes:** Same as `sigblock`: behavior auditing must follow included file.

## `sources/base-system/glibc/sysdeps/unix/bsd/stty.c`
- **Purpose:** Legacy `stty` wrapper.
- **Important symbols:** `stty`, `TIOCSETP`, `struct sgttyb`.
- **Dependencies:** `<sgtty.h>`, `__ioctl`.
- **Integration role:** Compatibility layer for historical BSD tty parameter setting.
- **Risks / study notes:** Old API, potential mismatch vs termios expectations.

## `sources/base-system/glibc/sysdeps/unix/bsd/syscalls.list`
- **Purpose:** Declares direct syscall wrappers and strong/weak names for BSD sysdeps.
- **Important symbols/config:** mappings for `chflags`, `flock`, `getdirentries`, `wait4`, etc.; aliasing like `__flock`/`flock`.
- **Dependencies:** Glibc syscall generation machinery.
- **Integration role:** Defines libc-visible entrypoints and internal names for BSD-specific syscalls.
- **Risks / study notes:** Signature/arg-count mismatches here cause ABI/runtime faults; alias choices affect symbol exposure.

## `sources/base-system/glibc/sysdeps/unix/bsd/tcdrain.c`
- **Purpose:** Implements `tcdrain` via BSD ioctl.
- **Important symbols:** `__libc_tcdrain`, `TIOCDRAIN`, weak alias to `tcdrain`.
- **Dependencies:** `<sys/ioctl.h>`, `__ioctl`.
- **Integration role:** Termios API compatibility on BSD kernel tty controls.
- **Risks / study notes:** Assumes ioctl command presence and semantics equivalent to POSIX drain behavior.

## `sources/base-system/glibc/sysdeps/unix/bsd/tcflow.c`
- **Purpose:** Implements `tcflow` actions for output/input flow control.
- **Important symbols/config:** `TCOOFF/TCOON` -> `TIOCSTOP/TIOCSTART`; `TCIOFF/TCION` sends `VSTOP/VSTART`; `_POSIX_VDISABLE` handling.
- **Dependencies:** `__ioctl`, `__tcgetattr`, `write`, `bsdtty.h` macro cleanup.
- **Integration role:** Bridges POSIX flow-control API to BSD tty primitives.
- **Risks / study notes:** `TCIOFF/TCION` path relies on writing control chars, which may not match all driver expectations; partial write/error handling is minimal.

## `sources/base-system/glibc/sysdeps/unix/bsd/tcflush.c`
- **Purpose:** Implements `tcflush`.
- **Important symbols/config:** queue selector mapped to `FREAD/FWRITE` then `TIOCFLUSH`.
- **Dependencies:** `<termios.h>`, `<sys/file.h>`, `__ioctl`, `bsdtty.h`.
- **Integration role:** Converts POSIX flush modes into BSD ioctl argument bits.
- **Risks / study notes:** Correctness depends on BSD meaning of `FREAD/FWRITE` in `TIOCFLUSH`.

## `sources/base-system/glibc/sysdeps/unix/bsd/tcgetattr.c`
- **Purpose:** Implements `tcgetattr`.
- **Important symbols/config:** undefs conflict macros (`ECHO`, `MDMBUF`, etc.), calls `TIOCGETA`; hidden def + weak alias.
- **Dependencies:** `<termios.h>`, `<sys/ioctl.h>`, `__ioctl`.
- **Integration role:** Core termios getter for BSD port.
- **Risks / study notes:** Header macro collision handling is crucial; regression risk if termios/ioctl macro sets change.

## `sources/base-system/glibc/sysdeps/unix/bsd/tcgetpgrp.c`
- **Purpose:** Implements foreground process group query.
- **Important symbols:** `tcgetpgrp`, `TIOCGPGRP`.
- **Dependencies:** `__ioctl`, pid/integer conversion.
- **Integration role:** Job-control API wiring for BSD tty.
- **Risks / study notes:** Uses `int` temp then cast to `pid_t`; usually safe but type-width assumptions should be tracked.

## `sources/base-system/glibc/sysdeps/unix/bsd/tcsendbrk.c`
- **Purpose:** Implements `tcsendbreak`.
- **Important symbols/config:** `TIOCSBRK`/`TIOCCBRK`, default duration `400000us`, delay via `__select`.
- **Dependencies:** tty ioctls, timeval/select.
- **Integration role:** Provides break signaling using BSD tty controls.
- **Risks / study notes:** Duration semantics are implementation-defined; this chooses microsecond interpretation for positive input, which may differ from other platforms/apps’ expectations.

## `sources/base-system/glibc/sysdeps/unix/bsd/tcsetattr.c`
- **Purpose:** Implements `tcsetattr`.
- **Important symbols/config:** handles `TCSASOFT` by setting `CIGNORE`; maps actions to `TIOCSETA/TIOCSETAW/TIOCSETAF`; hidden/weak symbol setup.
- **Dependencies:** `<termios.h>`, `<sys/ioctl.h>`, `__ioctl`.
- **Integration role:** Core termios setter for BSD, including BSD-specific soft-flag behavior.
- **Risks / study notes:** Nonstandard `TCSASOFT` path is BSD-specific; callers relying on strict POSIX-only behavior may see differences.

## `sources/base-system/glibc/sysdeps/unix/bsd/tcsetpgrp.c`
- **Purpose:** Implements foreground process group assignment.
- **Important symbols:** `__tcsetpgrp`, `TIOCSPGRP`, weak alias `tcsetpgrp`.
- **Dependencies:** `__ioctl`, pid types.
- **Integration role:** Complements `tcgetpgrp` for job-control operations.
- **Risks / study notes:** Direct ioctl passthrough; permission/error semantics are kernel-defined.

## `sources/base-system/glibc/sysdeps/unix/bsd/ualarm.c`
- **Purpose:** Implements microsecond alarm API using interval timers.
- **Important symbols/config:** `ualarm`, `__setitimer(ITIMER_REAL)`, return conversion from old timer.
- **Dependencies:** `setitimer` and `itimerval`.
- **Integration role:** BSD-side implementation of legacy timing API used by older software.
- **Risks / study notes:** Stores `value/interval` only in `tv_usec` with `tv_sec=0`; large inputs beyond 1,000,000 microseconds depend on kernel normalization behavior.

## `sources/base-system/glibc/sysdeps/unix/bsd/unlockpt.c`
- **Purpose:** Implements `unlockpt` for BSD PTYs.
- **Important symbols/config:** resolves slave path via `__ptsname_r`; maps `ENOTTY` to `EINVAL`; uses `__revoke`.
- **Dependencies:** `<paths.h>` (`_PATH_TTY` sizing), ptsname implementation, BSD `revoke`.
- **Integration role:** BSD equivalent of PTY unlock step (no lock file; revoke-based behavior).
- **Risks / study notes:** Semantics differ from System V PTY locking model; callers assuming lock/unlock state machine may observe platform differences.

