# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/pthread_stack_min.h

Source group: `group-003072-83b68e9fc6f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/a.out.h`
- **Purpose:** Include guard enforcement only; blocks direct inclusion of this internal header.
- **Important symbols/config:** Repeated `#ifndef __A_OUT_GNU_H__` + `#error`.
- **Dependencies/integration:** Must be reached via `<a.out.h>`.
- **Risks/study notes:** Triple-duplicated guard/error block looks redundant (likely generated or merge artifact), but behavior is unchanged.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/cloexec.h`
- **Purpose:** Architecture-local close-on-exec bit value.
- **Important symbols/config:** `#define __O_CLOEXEC 010000000`.
- **Dependencies/integration:** Consumed by fd-creating APIs and other bits headers that need Alpha’s flag encoding.
- **Risks/study notes:** Must stay numerically consistent with `fcntl`/`epoll`/`eventfd` CLOEXEC constants.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/dirent.h`
- **Purpose:** Alpha layout for `struct dirent`/`dirent64`.
- **Important symbols/config:** `d_ino` width depends on `__USE_FILE_OFFSET64`; fixed `d_name[256]`; `_DIRENT_MATCHES_DIRENT64=1`.
- **Dependencies/integration:** Used by `<dirent.h>` and ABI-visible to user binaries.
- **Risks/study notes:** Fixed-size name field and padding choices are ABI-critical; changing breaks directory iteration ABI.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/elfclass.h`
- **Purpose:** Declares native ELF class/type quirks for Alpha.
- **Important symbols/config:** `__ELF_NATIVE_CLASS __WORDSIZE`; `typedef uint64_t Elf_Symndx`.
- **Dependencies/integration:** Included through `<link.h>`; affects dynamic loader/ELF tooling expectations.
- **Risks/study notes:** Alpha-specific `.hash` handling uses 64-bit symbol indices; easy cross-arch pitfall.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/epoll.h`
- **Purpose:** Alpha `epoll_create1` flag constants.
- **Important symbols/config:** `EPOLL_CLOEXEC = 010000000`.
- **Dependencies/integration:** Via `<sys/epoll.h>`.
- **Risks/study notes:** Must align with kernel ABI and other CLOEXEC users.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/errno.h`
- **Purpose:** Error-number mapping for Linux/Alpha.
- **Important symbols/config:** Imports `<linux/errno.h>`; backfills `ENOTSUP`, `ECANCELED`, `EOWNERDEAD`, `ENOTRECOVERABLE`, `ERFKILL`, `EHWPOISON`.
- **Dependencies/integration:** Core to libc errno namespace exposed via `<errno.h>`.
- **Risks/study notes:** Compatibility shims for older kernel headers; numeric mismatches would silently break error handling.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/eventfd.h`
- **Purpose:** Alpha `eventfd` flag definitions.
- **Important symbols/config:** `EFD_SEMAPHORE`, `EFD_CLOEXEC`, `EFD_NONBLOCK`.
- **Dependencies/integration:** Included by `<sys/eventfd.h>`.
- **Risks/study notes:** Flag values mirror open/socket nonblock/cloexec conventions; mismatch affects syscall behavior.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/fcntl.h`
- **Purpose:** Alpha-specific `O_*`, `F_*`, and lock structs.
- **Important symbols/config:** Open flags (`O_SYNC`, `__O_TMPFILE`, etc.), `struct flock`/`flock64`, `__O_LARGEFILE=0`.
- **Dependencies/integration:** Includes generic `<bits/fcntl-linux.h>` after Alpha overrides.
- **Risks/study notes:** ABI-sensitive constants/struct layout; note Alpha’s always-64-bit `off_t` assumption.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/inotify.h`
- **Purpose:** Alpha `inotify_init1` flags.
- **Important symbols/config:** `IN_CLOEXEC`, `IN_NONBLOCK`.
- **Dependencies/integration:** Via `<sys/inotify.h>`.
- **Risks/study notes:** Needs value parity with kernel syscall interface.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/ioctls.h`
- **Purpose:** IOCTL constants with Alpha user/kernel layout fixes.
- **Important symbols/config:** Includes `<asm/ioctls.h>`, redefines `TCGETS/TCSETS*` with `char[44]`, includes `<linux/sockios.h>`.
- **Dependencies/integration:** Pulled by `<sys/ioctl.h>`.
- **Risks/study notes:** Explicitly documents kernel/user termios struct mismatch; wrong sizes corrupt ioctl payload interpretation.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/mman.h`
- **Purpose:** Alpha mmap/mlock/madvise constants.
- **Important symbols/config:** Linux flags (`MAP_*`, `MCL_*`), overrides `MAP_FIXED`, `MS_SYNC`, `MS_INVALIDATE`, `MADV_DONTNEED`.
- **Dependencies/integration:** Includes `<bits/mman-linux.h>` then patches skewed legacy values.
- **Risks/study notes:** Mixed generic+override model is fragile; incorrect constant values break syscall semantics.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/netdb.h`
- **Purpose:** Defines `struct netent` for network database APIs.
- **Important symbols/config:** `unsigned long int n_net` with in-file caveat.
- **Dependencies/integration:** Exposed through `<netdb.h>`.
- **Risks/study notes:** Comment flags type-width assumption risk; portability concern for strict 32-bit network numbers.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/procfs-prregset.h`
- **Purpose:** Procfs register-set typedef aliases.
- **Important symbols/config:** `__prgregset_t -> gregset_t`, `__prfpregset_t -> fpregset_t`.
- **Dependencies/integration:** Included via `<sys/procfs.h>`.
- **Risks/study notes:** Thin alias layer; any upstream type shape change propagates directly.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/procfs.h`
- **Purpose:** Alpha ELF/procfs register set sizes and types.
- **Important symbols/config:** `ELF_NGREG 33`, `ELF_NFPREG 32`, `elf_gregset_t`, `elf_fpregset_t`.
- **Dependencies/integration:** Used by procfs/core-dump tooling ABI.
- **Risks/study notes:** Contains explicit OSF/1 compatibility note; register count changes would break debugger/core compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/pthread_stack_min.h`
- **Purpose:** Defines minimum thread stack size.
- **Important symbols/config:** `PTHREAD_STACK_MIN 24576`.
- **Dependencies/integration:** Consumed by pthread attribute validation.
- **Risks/study notes:** Too-small/too-large value impacts portability and runtime safety margins.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/resource.h`
- **Purpose:** Alpha resource-limit enums/types/APIs (`rlimit`, `rusage`, priority).
- **Important symbols/config:** `enum __rlimit_resource`, `RLIM_INFINITY` selection by `__USE_FILE_OFFSET64`, `struct rlimit{,64}`, GNU `prlimit{,64}` redirection.
- **Dependencies/integration:** Core `<sys/resource.h>` ABI surface.
- **Risks/study notes:** Feature-test macro paths are complex; redirection mistakes can create subtle ABI/API mismatches.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/sigaction.h`
- **Purpose:** Alpha `struct sigaction` and signal action flags.
- **Important symbols/config:** Unionized handler vs `sa_sigaction` under POSIX feature macros; `SA_*` and `SIG_BLOCK/UNBLOCK/SETMASK`.
- **Dependencies/integration:** Included by `<signal.h>`.
- **Risks/study notes:** Feature-macro-dependent struct view is easy to misuse in mixed-standards builds.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/signalfd.h`
- **Purpose:** Alpha `signalfd` creation flags.
- **Important symbols/config:** `SFD_CLOEXEC`, `SFD_NONBLOCK`.
- **Dependencies/integration:** Via `<sys/signalfd.h>`.
- **Risks/study notes:** Must stay synchronized with kernel flag ABI.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/signum-arch.h`
- **Purpose:** Alpha-specific signal numbering adjustments.
- **Important symbols/config:** Non-generic mappings like `SIGEMT=7`, `SIGINFO=29`, `SIGPWR=SIGINFO`, `__SIGRTMIN=32`, `__SIGRTMAX=64`.
- **Dependencies/integration:** Merged into `<signal.h>` constants.
- **Risks/study notes:** OSF/1-compat numbering differs from common Linux assumptions; hardcoded signal numbers in apps are risky.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/sigstack.h`
- **Purpose:** Alternate signal stack size constants.
- **Important symbols/config:** `MINSIGSTKSZ=4096`, `SIGSTKSZ=16384`.
- **Dependencies/integration:** Used by `sigaltstack` callers.
- **Risks/study notes:** Stack-size constants affect handler reliability under deep call paths.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/socket-constants.h`
- **Purpose:** Alpha-specific `SOL_SOCKET`/`SO_*` numeric values.
- **Important symbols/config:** High-numbered options (`SO_ERROR=4103`, etc.) and `SOL_SOCKET=65535`.
- **Dependencies/integration:** Exposed through `<sys/socket.h>`.
- **Risks/study notes:** Values differ from other arch conventions; cross-arch constant assumptions can break setsockopt/getsockopt.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/socket_type.h`
- **Purpose:** Defines `enum __socket_type` for Alpha.
- **Important symbols/config:** Base types (`SOCK_STREAM`...`SOCK_PACKET`) plus `SOCK_CLOEXEC`/`SOCK_NONBLOCK`.
- **Dependencies/integration:** Used by `socket`/`socketpair` APIs via `<sys/socket.h>`.
- **Risks/study notes:** `SOCK_NONBLOCK` high-bit value and flag OR semantics are ABI-sensitive.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/statfs.h`
- **Purpose:** `struct statfs`/`statfs64` layout for Alpha.
- **Important symbols/config:** Counter field widths depend on `__USE_FILE_OFFSET64`; feature macros `_STATFS_F_NAMELEN`, `_STATFS_F_FRSIZE`.
- **Dependencies/integration:** Exported by `<sys/statfs.h>`.
- **Risks/study notes:** Struct layout and 32/64 counter split must match kernel translation paths exactly.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/struct_stat.h`
- **Purpose:** Defines ABI layout of `struct stat`/`stat64`.
- **Important symbols/config:** Conditional `st_ino`/`st_blocks` sizing, timestamp representation by `__USE_XOPEN2K8`, reserved padding fields.
- **Dependencies/integration:** Included via `<sys/stat.h>` and `<fcntl.h>`.
- **Risks/study notes:** One of the most ABI-sensitive headers; padding/timestamp choices directly impact binary compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/termios-c_cc.h`
- **Purpose:** Index constants for `termios.c_cc[]`.
- **Important symbols/config:** `VEOF..VTIME` mappings.
- **Dependencies/integration:** Used with Alpha `struct termios`.
- **Risks/study notes:** Index ordering must match kernel/userspace termios layout.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/termios-c_cflag.h`
- **Purpose:** Control-mode (`c_cflag`) bitmasks.
- **Important symbols/config:** `CSIZE`, `CS5..CS8`, `CSTOPB`, `CREAD`, parity bits, optional `CMSPAR/CRTSCTS`.
- **Dependencies/integration:** Pulled by `<termios.h>`.
- **Risks/study notes:** Octal bit encodings are arch-specific; miscopy across arch headers is a common bug class.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/termios-c_iflag.h`
- **Purpose:** Input-mode (`c_iflag`) bitmasks.
- **Important symbols/config:** `IGNBRK`, `ICRNL`, `IXON/IXOFF`, `IUTF8`, etc.
- **Dependencies/integration:** Termios parsing/config APIs.
- **Risks/study notes:** Includes guard error string says `c_iflags.h` (plural), but file is `c_iflag.h`; harmless but slightly inconsistent.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/termios-c_lflag.h`
- **Purpose:** Local-mode (`c_lflag`) bitmasks.
- **Important symbols/config:** `ISIG`, `ICANON`, `ECHO*`, `NOFLSH`, `TOSTOP`, optional misc bits.
- **Dependencies/integration:** Canonical/raw terminal mode behavior.
- **Risks/study notes:** Some values are high bits (`0x80000000`), so signedness mistakes in user code can bite.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/termios-c_oflag.h`
- **Purpose:** Output-mode (`c_oflag`) bitmasks and delay classes.
- **Important symbols/config:** `OPOST`, `ONLCR`, `TABDLY`, `CRDLY`, `VTDLY`, misc `XTABS`.
- **Dependencies/integration:** Terminal output processing behavior.
- **Risks/study notes:** Many legacy delay flags are feature-macro-gated; behavior may differ by standards mode.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/termios-cbaud.h`
- **Purpose:** Baud-rate encoding constants.
- **Important symbols/config:** Optional `CBAUD/CIBAUD`, extended `__B57600` through `__B4000000`, `__BOTHER`.
- **Dependencies/integration:** Mapped to termios speed APIs/macros.
- **Risks/study notes:** Uses internal `__B*` values; public `B*` exposure occurs elsewhere, so tracing requires following include chain.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/termios-struct.h`
- **Purpose:** Alpha `struct termios` definition.
- **Important symbols/config:** `NCCS 32`, `c_cc` before `c_line`, `c_ispeed/c_ospeed` unions and `_HAVE_STRUCT_TERMIOS_C_*`.
- **Dependencies/integration:** Central ABI struct for termios syscalls/wrappers.
- **Risks/study notes:** Explicitly diverges from Linux generic field order; layout mismatches are catastrophic for ioctl/syscall interop.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/timerfd.h`
- **Purpose:** Alpha `timerfd_create` flag constants.
- **Important symbols/config:** `TFD_CLOEXEC`, `TFD_NONBLOCK`.
- **Dependencies/integration:** Through `<sys/timerfd.h>`.
- **Risks/study notes:** Must match common CLOEXEC/NONBLOCK ABI values.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/typesizes.h`
- **Purpose:** Canonical underlying type mappings for Alpha libc typedefs.
- **Important symbols/config:** `__*_T_TYPE` macros, `__OFF_T_MATCHES_OFF64_T=1`, `__RLIM_T_MATCHES_RLIM64_T=1`, `__STATFS_MATCHES_STATFS64=0`, `__FD_SETSIZE=1024`.
- **Dependencies/integration:** Consumed by `<bits/types.h>` and then most libc headers.
- **Risks/study notes:** Foundation ABI contract; small macro changes ripple widely across structs/syscalls.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/alpha/bits/wordsize.h`
- **Purpose:** Declares machine word size and time64 compatibility mode.
- **Important symbols/config:** `__WORDSIZE 64`, `__WORDSIZE_TIME64_COMPAT32 0`.
- **Dependencies/integration:** Used by many headers to choose type widths and ABI paths.
- **Risks/study notes:** Confirms native 64-bit ABI without 32-bit time-compat mode; affects large-file/time feature logic across the tree.

