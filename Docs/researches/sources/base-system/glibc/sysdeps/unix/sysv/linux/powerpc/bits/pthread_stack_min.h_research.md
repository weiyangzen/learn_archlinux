# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/pthread_stack_min.h

Source group: `group-003141-f7b6ae7977be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/environments.h`
- **Purpose:** Declares POSIX/XBS data-model availability macros for Linux PowerPC ABIs (ILP32/LP64 with off_t variants) and compiler/linker flags for each environment.
- **Important symbols/configuration:** `__WORDSIZE` split; `_POSIX_V7_*`, `_POSIX_V6_*`, `_XBS5_*`; `__ILP32_OFF32_CFLAGS`, `__ILP32_OFFBIG_CFLAGS`, `__LP64_OFF64_CFLAGS` and matching LDFLAGS.
- **Dependencies:** `<bits/wordsize.h>`, intended via `<unistd.h>`.
- **Integration role:** Drives compile-time/`sysconf` capability reporting and ABI build-mode selection for tests/tooling.
- **Risks:** Misreading “undefined means runtime check” can cause wrong feature assumptions; comments mention optional environments that differ by runtime availability.
- **Study notes:** Track how `_FILE_OFFSET_BITS=64` interacts with `_POSIX_V7_ILP32_OFFBIG` and runtime probing.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/fcntl.h`
- **Purpose:** PowerPC-specific `fcntl` constants and lock-structure layout (`flock`, `flock64`).
- **Important symbols/configuration:** `__O_DIRECTORY`, `__O_NOFOLLOW`, `__O_DIRECT`, conditional `__O_LARGEFILE`; conditional remap of `F_GETLK/F_SETLK/F_SETLKW` on 64-bit without `__USE_FILE_OFFSET64`; `struct flock` field type switch on `__USE_FILE_OFFSET64`.
- **Dependencies:** `<bits/wordsize.h>`, `<bits/fcntl-linux.h>`, type defs from libc internals.
- **Integration role:** ABI-sensitive file-lock API contract between user programs and kernel.
- **Risks:** Incorrect feature macros (`__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`) can silently change struct layout and command numbers.
- **Study notes:** Verify lock syscall compatibility paths for mixed 32/64-bit builds.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/ioctl-types.h`
- **Purpose:** Defines ioctl-related legacy terminal structs/constants for PowerPC.
- **Important symbols/configuration:** `struct winsize`; modem bit flags `TIOCM_*`; line discipline IDs `N_TTY`..`N_HCI`.
- **Dependencies:** `<asm/ioctls.h>`, inclusion via `<sys/ioctl.h>`.
- **Integration role:** Provides userspace-visible ioctl payload/constant ABI.
- **Risks:** Numeric constants must match kernel headers exactly; legacy line-discipline values are brittle if copied across arches.
- **Study notes:** Compare to kernel UAPI when auditing ioctl compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/ipc-perm.h`
- **Purpose:** Defines PowerPC Linux `struct ipc_perm`.
- **Important symbols/configuration:** ownership/mode fields (`uid/gid/cuid/cgid/mode`), sequence (`__seq`), reserved/padding fields.
- **Dependencies:** `<sys/ipc.h>` include discipline; libc internal typedefs (`__key_t`, `__uid_t`, etc.).
- **Integration role:** Shared SysV IPC metadata layout for shm/msg/sem control ops.
- **Risks:** Any field-size/padding drift breaks syscall ABI decoding.
- **Study notes:** Reserved 64-bit fields suggest forward ABI stability strategy.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/mman.h`
- **Purpose:** PowerPC/Linux memory-mapping and `mlockall` flag constants not namespace-safe in kernel headers.
- **Important symbols/configuration:** `PROT_SAO`; Linux flags `MAP_*` including `MAP_SYNC`, `MAP_FIXED_NOREPLACE`; `MCL_CURRENT/FUTURE/ONFAULT`.
- **Dependencies:** `<bits/mman-linux.h>`, inclusion via `<sys/mman.h>`.
- **Integration role:** Arch-specific extension layer on top of generic Linux mmap API.
- **Risks:** Flag collisions or stale values would misconfigure mappings; `MAP_FIXED_NOREPLACE` semantics are safety-critical.
- **Study notes:** Cross-check arch-specific `PROT_*` behavior (not all architectures implement `PROT_SAO`).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/ppc.h`
- **Purpose:** Declares PowerPC-specific libc facility entrypoint(s).
- **Important symbols/configuration:** `uint64_t __ppc_get_timebase_freq(void)`.
- **Dependencies:** Must be included through `<sys/platform/ppc.h>`; uses `__BEGIN_DECLS`/`__END_DECLS`.
- **Integration role:** Exposes platform timing primitive needed by PPC-aware code.
- **Risks:** API consumers may assume availability outside proper header path.
- **Study notes:** Locate implementation and call-sites to understand timebase-frequency source (firmware/kernel/auxv).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/procfs.h`
- **Purpose:** Provides procfs register-set types for PowerPC, with fallback definitions if asm ELF headers are absent.
- **Important symbols/configuration:** `ELF_NGREG`, `ELF_NFPREG`, `ELF_NVRREG` (32 vs 64-bit difference), `elf_gregset_t`, `elf_fpregset_t`, aligned `elf_vrreg_t`.
- **Dependencies:** `<signal.h>`, `<sys/ucontext.h>` and indirectly asm headers.
- **Integration role:** Enables debugger/core/proc tooling interoperability for register dumps.
- **Risks:** Incorrect register counts/alignment would corrupt ptrace/core interpretation.
- **Study notes:** Pay attention to `ELF_NVRREG` width difference and Altivec 16-byte alignment.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/pthread_stack_min.h`
- **Purpose:** Sets minimum thread stack size for PPC.
- **Important symbols/configuration:** `PTHREAD_STACK_MIN 131072`.
- **Dependencies:** Consumed via pthread headers.
- **Integration role:** Baseline safety floor for thread creation defaults/validation.
- **Risks:** Too-small value would cause runtime instability; too-large value increases memory footprint.
- **Study notes:** Comment ties value to 64K pages (minimum two pages).

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/rseq.h`
- **Purpose:** Defines architecture-specific restartable-sequences signature marker.
- **Important symbols/configuration:** `RSEQ_SIG 0x0fe5000b` (`twui r5,11` encoding notes for endian/word variants).
- **Dependencies:** `<sys/rseq.h>` include path and kernel rseq ABI expectations.
- **Integration role:** Required marker before rseq abort handlers in generated code.
- **Risks:** Wrong signature breaks rseq correctness and can create hard-to-debug failures.
- **Study notes:** Endianness comments clarify instruction byte layout vs same logical trap opcode.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/sigstack.h`
- **Purpose:** Defines signal alternate stack size constants for PPC.
- **Important symbols/configuration:** `MINSIGSTKSZ` and `SIGSTKSZ`, with larger defaults on `__powerpc64__`.
- **Dependencies:** Inclusion allowed via `<signal.h>` or `<sys/ucontext.h>`.
- **Integration role:** Affects `sigaltstack` sizing and signal-handler reliability.
- **Risks:** Undersized alt stacks can crash on deep handlers/unwinding; architecture split matters.
- **Study notes:** 64-bit values are doubled relative to 32-bit defaults.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/socket-constants.h`
- **Purpose:** Declares PowerPC socket option numbers, especially time-related dual old/new constants.
- **Important symbols/configuration:** `SOL_SOCKET`, classic `SO_*`; `__TIMESIZE` split; `_OLD/_NEW` time options; `__USE_TIME64_REDIRECTS` selects exported names.
- **Dependencies:** Inclusion via `<sys/socket.h>`, time-size macros from libc configuration.
- **Integration role:** Preserves kernel ABI while supporting Y2038-safe time64 interfaces.
- **Risks:** Mismatch in redirect macro use can pick wrong `getsockopt/setsockopt` option number.
- **Study notes:** Critical file for understanding time32/time64 socket ABI translation on 32-bit.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/struct_stat.h`
- **Purpose:** Defines `struct stat`/`stat64` layouts for PPC across word size, large-file mode, and time64 redirects.
- **Important symbols/configuration:** `__WORDSIZE`, `__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`, `__USE_TIME64_REDIRECTS`, `__USE_XOPEN2K8`; feature macros `_STATBUF_ST_BLKSIZE`, `_STATBUF_ST_RDEV`, `_STATBUF_ST_NSEC`.
- **Dependencies:** `<bits/wordsize.h>`, `<bits/struct_stat_time64_helper.h>`, `<sys/stat.h>/<fcntl.h>`.
- **Integration role:** Core filesystem metadata ABI boundary for `stat*` family.
- **Risks:** Extremely ABI-sensitive padding/order; macro combinations alter field types and timestamp representation. There is a misleading comment label (`#else /* __WORDSIZE == 32 */`) that appears inconsistent with branch meaning.
- **Study notes:** Map exact layout per ABI variant before any compatibility work; watch compatibility `st_atime` macro aliases.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/termios-c_cc.h`
- **Purpose:** Defines `termios.c_cc[]` index constants for control characters.
- **Important symbols/configuration:** `VINTR`..`VDISCARD` indices.
- **Dependencies:** `<termios.h>`.
- **Integration role:** Stable userspace index contract for terminal line discipline behavior.
- **Risks:** Index mismatch would scramble terminal control semantics.
- **Study notes:** Keep aligned with kernel tty API expectations and legacy aliases elsewhere.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/termios-c_cflag.h`
- **Purpose:** Defines `termios.c_cflag` bit masks and character size/parity/flow-control flags.
- **Important symbols/configuration:** `CSIZE/CS5..CS8`, `CSTOPB`, `CREAD`, `PARENB`, `PARODD`, `HUPCL`, `CLOCAL`; misc-only `ADDRB`, `CMSPAR`, `CRTSCTS`.
- **Dependencies:** `<termios.h>`, `__USE_MISC`.
- **Integration role:** Controls UART framing and modem-line behavior via `tcsetattr`.
- **Risks:** Octal bitmask interpretation errors are common in porting.
- **Study notes:** `CMSPAR`/`CRTSCTS` availability depends on non-POSIX feature mode.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/termios-c_iflag.h`
- **Purpose:** Defines `termios.c_iflag` input processing bits.
- **Important symbols/configuration:** `IGNBRK`, `BRKINT`, `ICRNL`, `IXON`, `IXOFF`, `IUTF8`, etc.
- **Dependencies:** `<termios.h>`.
- **Integration role:** Governs incoming byte translation and flow control.
- **Risks:** Legacy flags like `IUCLC` may be unsupported in some tty stacks; portability assumptions can fail.
- **Study notes:** Header error text references `termios-c_iflags.h` (plural), likely a minor message typo.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/termios-c_lflag.h`
- **Purpose:** Defines `termios.c_lflag` local-mode behavior bits.
- **Important symbols/configuration:** `ISIG`, `ICANON`, `ECHO*`, `NOFLSH`, `TOSTOP`, `IEXTEN`; conditional `XCASE`, misc-only `EXTPROC`, `PENDIN`, etc.
- **Dependencies:** `<termios.h>`, `__USE_MISC`, `__USE_XOPEN`.
- **Integration role:** Canonical/raw mode and shell-interaction semantics.
- **Risks:** High-bit flags (e.g., `NOFLSH`, `PENDIN`) can surprise code assuming small masks.
- **Study notes:** Feature-test macros materially change visibility of legacy controls.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/termios-c_oflag.h`
- **Purpose:** Defines `termios.c_oflag` output transformation bits and delay masks.
- **Important symbols/configuration:** `OPOST`, `ONLCR`, `OCRNL`, `OFILL`, `VTDLY`; conditional delay groups `NLDLY`, `TABDLY`, `CRDLY`, `FFDLY`, `BSDLY`; misc `XTABS`.
- **Dependencies:** `<termios.h>`, `__USE_MISC`/`__USE_XOPEN`.
- **Integration role:** Controls output post-processing and terminal-era delay behaviors.
- **Risks:** Mostly legacy semantics; modern ptys may ignore many delay flags.
- **Study notes:** Presence of multiple delay enums indicates strong backward-compat focus.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/termios-cbaud.h`
- **Purpose:** Defines baud-rate encoding bits and extended baud constants for PPC.
- **Important symbols/configuration:** misc-only `CBAUD`, `CBAUDEX`, `CIBAUD`, `IBSHIFT`; extended internal speeds `__B57600`..`__B4000000`, `__BOTHER`.
- **Dependencies:** `<termios.h>`, `__USE_MISC`.
- **Integration role:** Backend numeric mapping for `B*` speed macros and custom baud handling.
- **Risks:** `__B*` internal values are ABI-coupled; direct use by apps is non-portable.
- **Study notes:** `__BOTHER` indicates support for arbitrary baud via termios extensions.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/termios-misc.h`
- **Purpose:** Provides non-POSIX legacy terminal structs and packet-mode constants.
- **Important symbols/configuration:** `struct sgttyb`, `tchars`, `ltchars`; `TIOCPKT_*`; legacy `_V*` control-char indexes.
- **Dependencies:** `<termios.h>`, gated by `__USE_MISC`.
- **Integration role:** Compatibility layer for older BSD/Unix tty APIs.
- **Risks:** Legacy interfaces can conflict with modern expectations; should be isolated in compatibility code.
- **Study notes:** Mirrors older ioctl-era APIs still exposed for source compatibility.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/timesize.h`
- **Purpose:** Sets default ABI `time_t` bit width for PPC at glibc build time.
- **Important symbols/configuration:** `__TIMESIZE __WORDSIZE`.
- **Dependencies:** `<bits/wordsize.h>`.
- **Integration role:** Central switch used by time64 transition logic across headers.
- **Risks:** Consumers must distinguish build-time default vs redirected time64 APIs.
- **Study notes:** On 32-bit PPC, this implies default 32-bit `time_t` unless redirected paths are used.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/typesizes.h`
- **Purpose:** Defines underlying primitive types for libc typedefs on PPC and ABI-equivalence markers.
- **Important symbols/configuration:** many `__*_T_TYPE` macros; LP64 match macros (`__OFF_T_MATCHES_OFF64_T`, `__INO_T_MATCHES_INO64_T`, `__STATFS_MATCHES_STATFS64`, etc.); `__FD_SETSIZE 1024`.
- **Dependencies:** Included from `<bits/types.h>` via `<sys/types.h>`.
- **Integration role:** Foundation for consistent typedef ABI across libc headers/functions.
- **Risks:** Any mismatch propagates broadly to syscall wrappers and struct layouts.
- **Study notes:** LP64 block explicitly documents where 32/64 dual APIs collapse to one ABI.

### `sources/base-system/glibc/sysdeps/unix/sysv/linux/powerpc/bits/wordsize.h`
- **Purpose:** Determines PPC word size and related compatibility markers from predefined compiler macros.
- **Important symbols/configuration:** `__WORDSIZE` from `__powerpc64__`; 32-bit compatibility flags `__WORDSIZE32_SIZE_ULONG`, `__WORDSIZE32_PTRDIFF_LONG`; `__WORDSIZE_TIME64_COMPAT32 1`.
- **Dependencies:** Preprocessor architecture macros.
- **Integration role:** Root architecture discriminator used by many other `bits/` headers in this group.
- **Risks:** Mis-detected target architecture would cascade into wrong struct/constant ABI.
- **Study notes:** `__WORDSIZE_TIME64_COMPAT32` indicates explicit support for 32-bit time compatibility paths.

