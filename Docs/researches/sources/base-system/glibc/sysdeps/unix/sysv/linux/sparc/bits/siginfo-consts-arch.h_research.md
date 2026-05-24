# Research: sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/siginfo-consts-arch.h

Source group: `group-003190-0ad459c3e41f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/a.out.h`
- Purpose: SPARC/Linux a.out capability marker for `<a.out.h>`.
- Important symbols/configuration: `__NO_A_OUT_SUPPORT` is set on `__WORDSIZE == 64`, signaling no a.out support on sparc64.
- Dependencies: include guard requires indirect include via `<a.out.h>`; depends on `<bits/wordsize.h>`.
- Integration role: consumed by generic a.out-facing libc code to gate features per ABI.
- Risks: code assuming a.out support on sparc64 will fail at compile-time/feature-detect time.
- Study notes: this is a policy header, not format definitions.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/cloexec.h`
- Purpose: defines SPARC value for close-on-exec open flag internals.
- Important symbols/configuration: `__O_CLOEXEC = 0x400000`.
- Dependencies: none beyond inclusion chain from fcntl/open-related headers.
- Integration role: shared numeric constant used by wrappers exposing `O_CLOEXEC`-style APIs.
- Risks: mismatch with kernel ABI would break atomic CLOEXEC semantics.
- Study notes: same bit value recurs across epoll/eventfd/signalfd/socket flag families.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/environments.h`
- Purpose: declares POSIX/XBS environment-model availability (ILP32/LP64 + off_t width) for SPARC.
- Important symbols/configuration: conditional definitions for `_POSIX_V7_*`, `_POSIX_V6_*`, `_XBS5_*`; compiler/linker model flags like `__ILP32_OFF32_CFLAGS="-m32"` and `__LP64_OFF64_CFLAGS="-m64"`.
- Dependencies: must come via `<unistd.h>`; depends on `__WORDSIZE`.
- Integration role: drives compile-time feature macros and runtime `sysconf` checks for optional models.
- Risks: undefined macros indicate runtime-determined support; consumers must not treat “undefined” as “unsupported.”
- Study notes: this file encodes multi-ABI policy and toolchain switches in one place.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/epoll.h`
- Purpose: SPARC epoll creation flag definitions.
- Important symbols/configuration: `EPOLL_CLOEXEC = 0x400000` via enum + macro self-define pattern.
- Dependencies: direct use forbidden; include through `<sys/epoll.h>`.
- Integration role: ABI-accurate constants for `epoll_create1`.
- Risks: wrong bit breaks CLOEXEC race-avoidance behavior.
- Study notes: enum+macro pattern preserves both enum semantics and `#ifdef` friendliness.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/errno.h`
- Purpose: maps Linux/SPARC errno numbers and backfills missing constants from older kernel headers.
- Important symbols/configuration: includes `<linux/errno.h>` then defines fallback `ENOTSUP`, `ECANCELED=127`, `EOWNERDEAD=132`, `ENOTRECOVERABLE=133`, `ERFKILL=134`, `EHWPOISON=135`.
- Dependencies: must be included via `<errno.h>`.
- Integration role: stabilizes libc errno namespace across kernel header vintages.
- Risks: hardcoded fallback numbers must match kernel ABI expectations.
- Study notes: compatibility glue, not primary errno source.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/eventfd.h`
- Purpose: SPARC eventfd flag constants.
- Important symbols/configuration: `EFD_SEMAPHORE=0x1`, `EFD_CLOEXEC=0x400000`, `EFD_NONBLOCK=0x004000`.
- Dependencies: include path enforced through `<sys/eventfd.h>`.
- Integration role: constants for `eventfd`/`eventfd2` wrappers.
- Risks: bit mismatches can silently alter descriptor mode.
- Study notes: CLOEXEC/NONBLOCK bits match other fd-creation APIs on this arch.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/fcntl.h`
- Purpose: SPARC-specific `O_*`, `F_*`, locking structs, and ABI-dependent largefile behavior.
- Important symbols/configuration: open flags (`O_SYNC=0x802000`, `__O_TMPFILE=0x2010000`), `__O_LARGEFILE` conditional on word size, lock commands (`F_GETLK*`), `struct flock`/`struct flock64`.
- Dependencies: requires `<fcntl.h>`, depends on `<bits/wordsize.h>`, and includes generic `<bits/fcntl-linux.h>`.
- Integration role: primary arch numeric map for file-descriptor/open/locking syscalls.
- Risks: `__USE_FILE_OFFSET64` and `__USE_LARGEFILE64` change struct field types and command visibility; ABI mismatch is high-impact.
- Study notes: read together with `bits/typesizes.h` to understand actual field widths.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/inotify.h`
- Purpose: SPARC flags for `inotify_init1`.
- Important symbols/configuration: `IN_CLOEXEC=0x400000`, `IN_NONBLOCK=0x004000`.
- Dependencies: include via `<sys/inotify.h>`.
- Integration role: fd creation flags aligned with other Linux APIs.
- Risks: wrong constants break expected fd mode setup.
- Study notes: follows same bit conventions as socket/eventfd/signalfd/timerfd.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/ioctls.h`
- Purpose: exports ioctl request constants, with SPARC-specific termios request overrides.
- Important symbols/configuration: pulls `<asm/ioctls.h>`, then redefines `TCGETS/TCSETS/TCSETSW/TCSETSF` using `_IOR/_IOW(..., char[36])`; also includes `<linux/sockios.h>`.
- Dependencies: must come via `<sys/ioctl.h>`.
- Integration role: reconciles kernel ioctl numbers with glibc user-space data layout.
- Risks: termios struct-size drift is explicitly handled here; incorrect request encoding can corrupt ioctl interactions.
- Study notes: this header is a key example of libc/kern uapi impedance matching.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/ipc-perm.h`
- Purpose: defines SPARC layout of `struct ipc_perm`.
- Important symbols/configuration: includes key IDs (`uid/gid/cuid/cgid`), mode, sequence, pad, and two 64-bit reserved fields.
- Dependencies: include via `<sys/ipc.h>`; depends on base typedefs like `__uid_t`.
- Integration role: ABI contract for SysV IPC metadata in shm/msg/sem control calls.
- Risks: padding/reserved fields are layout-critical across kernel/userspace boundary.
- Study notes: treat as binary layout spec, not a portable logical model.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/mman.h`
- Purpose: SPARC-specific `mmap/mlockall` flags layered over generic Linux memory-map declarations.
- Important symbols/configuration: `MAP_*` extensions (`MAP_GROWSDOWN`, `MAP_HUGETLB`, `MAP_FIXED_NOREPLACE`, etc.), `MCL_*`, and `MAP_RENAME` aliasing to `MAP_ANONYMOUS`.
- Dependencies: include via `<sys/mman.h>`; includes `<bits/mman-linux.h>`.
- Integration role: arch numeric additions used by `mmap`, `mlockall`, and related wrappers.
- Risks: Linux-specific flags are non-portable; aliases like `MAP_RENAME` are compatibility artifacts.
- Study notes: distinguish generic Linux definitions vs SPARC overrides/aliases.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/poll.h`
- Purpose: defines poll event bits for SPARC.
- Important symbols/configuration: base `POLLIN/POLLPRI/POLLOUT/POLLERR/POLLHUP/POLLNVAL`; gated X/Open bits (`POLLRDNORM`, etc.); GNU extensions (`POLLMSG`, `POLLREMOVE`, `POLLRDHUP`).
- Dependencies: include via `<sys/poll.h>` and feature-test macros.
- Integration role: event mask ABI for `poll` and code mapping to epoll-like semantics.
- Risks: feature-test macro gating affects visibility and source compatibility.
- Study notes: `events` vs implicit `revents` semantics are documented in-header.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/procfs-extra.h`
- Purpose: on sparc64, provides 32-bit procfs/corefile structures for tooling compatibility (notably BFD).
- Important symbols/configuration: `ELF_NGREG32=38`, `elf_fpregset_t32`, `elf_prstatus32`, `elf_prpsinfo32`, typedef aliases.
- Dependencies: include via `<sys/procfs.h>`; active only when `__WORDSIZE==64`.
- Integration role: lets 64-bit userspace parse 32-bit core dumps.
- Risks: partial/legacy structure comments (“Lots missing”) indicate limited semantic coverage beyond required compatibility fields.
- Study notes: this is cross-ABI introspection support, not runtime process control ABI.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/procfs-id.h`
- Purpose: sets `pr_uid/pr_gid` underlying types in procfs structures by ABI width.
- Important symbols/configuration: 64-bit uses `unsigned int`; 32-bit uses `unsigned short int`.
- Dependencies: include via `<sys/procfs.h>` and `__WORDSIZE`.
- Integration role: keeps procfs struct layout ABI-correct between sparc32/sparc64.
- Risks: type-width differences are easy to mishandle in parsers/serializers.
- Study notes: pair this with `bits/procfs.h` and `bits/procfs-extra.h` when decoding core metadata.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/procfs.h`
- Purpose: core register-set type definitions for SPARC procfs/ELF notes.
- Important symbols/configuration: `ELF_NGREG` is `36` on 64-bit, `38` on 32-bit; `elf_fpregset_t` layout differs heavily by word size; `elf_gregset_t`.
- Dependencies: include via `<sys/procfs.h>`; includes `<signal.h>`, `<sys/ucontext.h>`, `<bits/wordsize.h>`.
- Integration role: common type layer for debugger/corefile/process-state interfaces.
- Risks: major ABI split between sparc32 and sparc64 register layouts.
- Study notes: register count and floating-point representation are architecture-specific and non-portable.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/pthread_stack_min.h`
- Purpose: defines minimum thread stack size constant for Linux/SPARC.
- Important symbols/configuration: `PTHREAD_STACK_MIN = 24576`.
- Dependencies: included through pthread/public headers.
- Integration role: baseline constraint for pthread stack attribute validation.
- Risks: applications assuming smaller stacks may fail with `EINVAL`.
- Study notes: this is libc policy value, not necessarily kernel-enforced minimum.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/resource.h`
- Purpose: SPARC/Linux resource-limit, rusage, priority enums/types/prototypes.
- Important symbols/configuration: `enum __rlimit_resource`, `RLIM_INFINITY` variants by wordsize/file-offset mode, `struct rlimit/rlimit64`, `enum __rusage_who`, `enum __priority_which`, GNU `prlimit/prlimit64`.
- Dependencies: include via `<sys/resource.h>`; depends on `<bits/types.h>` and feature macros (`__USE_GNU`, largefile/time settings).
- Integration role: user-space ABI for `getrlimit/setrlimit/getrusage/getpriority/prlimit`.
- Risks: macro redirection (`prlimit` -> `prlimit64`) and type switching (`rlim_t`) can cause subtle ABI/source mismatches.
- Study notes: important header for understanding largefile and 64-bit limit transition behavior.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/setjmp.h`
- Purpose: defines machine-dependent `__jmp_buf` layout for setjmp/longjmp.
- Important symbols/configuration: sparc64 uses a full context-like struct with GPR/FPU state; sparc32 uses compact `int __jmp_buf[3]`.
- Dependencies: include only via `<setjmp.h>` or `<pthread.h>`; depends on `__WORDSIZE`.
- Integration role: core nonlocal-jump context ABI for libc and libpthread internals.
- Risks: layout is extremely ABI-sensitive; any mismatch breaks unwinding/control transfer.
- Study notes: sparc64 representation mirrors signal/ucontext-style state capture.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/shmlba.h`
- Purpose: defines `SHMLBA` dynamically via helper function.
- Important symbols/configuration: `#define SHMLBA (__getshmlba())`; declares `extern int __getshmlba(void) __const__`.
- Dependencies: include via `<sys/shm.h>`; uses `__BEGIN_DECLS/__END_DECLS`.
- Integration role: runtime-accurate shared-memory attach alignment boundary.
- Risks: unlike fixed constants on some archs, this depends on a function; compile-time assumptions about literal value are unsafe.
- Study notes: good example of ABI value needing runtime query even in headers.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/sigaction.h`
- Purpose: SPARC definition of `struct sigaction`, signal flag constants, and `sigprocmask` how-values.
- Important symbols/configuration: handler union with `sa_handler/sa_sigaction`, optional reserved field on 64-bit, `sa_flags`, `sa_restorer`; `SA_*` and `SIG_BLOCK/UNBLOCK/SETMASK`.
- Dependencies: include via `<signal.h>`; depends on feature-test macros and `__WORDSIZE`.
- Integration role: central signal-handler registration ABI contract.
- Risks: flag visibility changes with feature macros; struct layout differs on 64-bit due to reserved int.
- Study notes: this header ties POSIX/GNU namespace options to concrete ABI bits.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/sigcontext.h`
- Purpose: exposes SPARC signal context layout used in signal frames/ucontext paths.
- Important symbols/configuration: 32-bit `struct sigcontext` (new-style non-SA_SIGINFO form) vs 64-bit rich `sigcontext` with register block, FPU pointer, altstack info, mask.
- Dependencies: include via `<signal.h>` or `<sys/ucontext.h>`; depends on `__WORDSIZE`.
- Integration role: low-level interop for signal trampolines, debuggers, crash tooling.
- Risks: comment notes multiple incompatible sparc32 historical layouts; compatibility assumptions are fragile.
- Study notes: treat as kernel-frame ABI surface, not stable portable API.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/siginfo-arch.h`
- Purpose: SPARC-specific adjustments injected into generic `siginfo_t`.
- Important symbols/configuration: on 64-bit `__SI_BAND_TYPE` is `int` (POSIX deviation), adds trap number field via `__SI_SIGFAULT_ADDL`, alias `si_trapno`.
- Dependencies: consumed by generic siginfo machinery with `__WORDSIZE`.
- Integration role: aligns libc siginfo layout with kernel’s SPARC-specific conventions.
- Risks: explicit POSIX type deviation on 64-bit can surprise portable code.
- Study notes: this file explains why `si_band` typing differs on sparc64.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/siginfo-consts-arch.h`
- Purpose: SPARC-only additional `si_code` constants.
- Important symbols/configuration: `EMT_TAGOVF = 1` for `SIGEMT`.
- Dependencies: included by siginfo constant composition headers.
- Integration role: enables arch-specific signal-code decoding.
- Risks: rarely used signal path; easy to miss in generic handlers.
- Study notes: pairs with `SIGEMT` presence in SPARC signal numbering.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/signalfd.h`
- Purpose: SPARC flags for `signalfd`.
- Important symbols/configuration: `SFD_CLOEXEC=0x400000`, `SFD_NONBLOCK=0x004000`.
- Dependencies: include via `<sys/signalfd.h>`.
- Integration role: consistent fd-creation flags for signal queue consumption.
- Risks: wrong bits break nonblocking/CLOEXEC guarantees.
- Study notes: same flag pattern as inotify/eventfd/timerfd/socket.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/signum-arch.h`
- Purpose: SPARC signal-number map and compatibility aliases.
- Important symbols/configuration: SunOS-compatible numbering (`SIGEMT=7`, `SIGLOST=29`, etc.), mappings like `SIGPWR=SIGLOST`, `SIGIO=SIGPOLL`, real-time range `__SIGRTMIN=32` to `__SIGRTMAX=64`.
- Dependencies: include via `<signal.h>`.
- Integration role: ensures libc signal constants match kernel/legacy ABI expectations.
- Risks: numbers differ from some other architectures; hardcoded cross-arch assumptions are unsafe.
- Study notes: this is the canonical reason signal tables differ on SPARC.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/sigstack.h`
- Purpose: defines signal-altstack size constants.
- Important symbols/configuration: `MINSIGSTKSZ=4096`, `SIGSTKSZ=16384`.
- Dependencies: include via `<signal.h>` or `<sys/ucontext.h>`.
- Integration role: defaults/validation hints for `sigaltstack` usage.
- Risks: deep handlers or heavy contexts may need larger stacks than defaults.
- Study notes: constants are arch-specific sizing guidance.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/socket-constants.h`
- Purpose: SPARC-specific socket option level/option numeric constants, including time64 transition handling.
- Important symbols/configuration: base `SOL_SOCKET`/`SO_*`; `__TIMESIZE==64` direct values vs 32-bit old/new split with `__USE_TIME64_REDIRECTS` selecting `SO_*TIMEO`/timestamp constants.
- Dependencies: include via `<sys/socket.h>`; depends on `__TIMESIZE` and feature macros.
- Integration role: stable user/kernel ABI mapping for `getsockopt/setsockopt`.
- Risks: old/new timestamp option constants on 32-bit can break behavior if redirect macros are inconsistent.
- Study notes: key header for Y2038/time64 socket-option migration details.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/socket_type.h`
- Purpose: defines SPARC `enum __socket_type` values and atomic fd flags.
- Important symbols/configuration: `SOCK_STREAM..SOCK_PACKET`, plus `SOCK_CLOEXEC=0x400000`, `SOCK_NONBLOCK=0x004000`.
- Dependencies: include via `<sys/socket.h>`.
- Integration role: value source for `socket`/`socketpair` type argument encoding.
- Risks: type bits and flag bits share parameter space; incorrect masking/validation causes subtle bugs.
- Study notes: `SOCK_PACKET` is Linux-specific legacy behavior.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/struct_stat.h`
- Purpose: ABI layout for `struct stat`/`stat64` on SPARC with largefile and time64 handling.
- Important symbols/configuration: conditional fields by `__WORDSIZE`, `__USE_FILE_OFFSET64`, `__USE_XOPEN2K8`, and `__USE_TIME64_REDIRECTS` (via included helper); exposes `_STATBUF_ST_*` capability macros.
- Dependencies: included via `<sys/stat.h>` or `<fcntl.h>`; depends on endian/wordsize and multiple feature macros.
- Integration role: central file-metadata structure contract used by stat-family syscalls/wrappers.
- Risks: many configuration branches alter field types/order/aliases; ABI assumptions must match build macros exactly.
- Study notes: this is one of the highest-risk headers for cross-ABI portability bugs.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/termios-c_cc.h`
- Purpose: index constants for `termios.c_cc[]` control characters.
- Important symbols/configuration: `VINTR..VLNEXT` indices; `VMIN` aliased to `VEOF`, `VTIME` to `VEOL`.
- Dependencies: include via `<termios.h>`.
- Integration role: drives tty line discipline control-char access.
- Risks: index aliasing (`VMIN/VTIME`) is historical behavior apps may rely on.
- Study notes: SunOS-flavored entries like `VDSUSP` appear for compatibility.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/termios-c_oflag.h`
- Purpose: output mode bit definitions for termios on SPARC.
- Important symbols/configuration: base `OPOST/ONLCR/...`; XOPEN/MISC-gated delay masks (`NLDLY`, `CRDLY`, `TABDLY`, etc.); GNU extras `PAGEOUT`, `WRAP`; `XTABS` alias.
- Dependencies: include via `<termios.h>` and feature-test macros.
- Integration role: bitmask contract for tty output processing modes.
- Risks: visibility of many constants depends on feature macros, affecting source compatibility.
- Study notes: includes legacy/SunOS-specific output flags under GNU extensions.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/termios-cbaud.h`
- Purpose: baud-rate encoding constants/masks for termios.
- Important symbols/configuration: `CBAUD/CBAUDEX/CIBAUD/IBSHIFT` (under `__USE_MISC`), extended encoded rates `__B57600` ... `__B2000000`, `__BOTHER`.
- Dependencies: include via `<termios.h>`.
- Integration role: internal numeric mapping behind `B*` speed constants and custom baud selection.
- Risks: these are encoded bit patterns, not literal baud numbers.
- Study notes: `__BOTHER` indicates non-table/custom speed path support.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/timerfd.h`
- Purpose: SPARC timerfd creation flags.
- Important symbols/configuration: `TFD_CLOEXEC=0x400000`, `TFD_NONBLOCK=0x004000`.
- Dependencies: include via `<sys/timerfd.h>`.
- Integration role: constants for `timerfd_create`.
- Risks: incorrect bits impact race-free CLOEXEC and nonblocking behavior.
- Study notes: same Linux fd-flag bit family reused across APIs.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/timesize.h`
- Purpose: declares default ABI `time_t` bit width at glibc build time.
- Important symbols/configuration: `__TIMESIZE` set equal to `__WORDSIZE`.
- Dependencies: includes `<bits/wordsize.h>`.
- Integration role: drives conditional old/new time ABI choices in other headers.
- Risks: 32-bit builds have 32-bit default time_t unless redirected; impacts Y2038 handling paths.
- Study notes: foundational switch used by socket/stat/time-related headers.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/typesizes.h`
- Purpose: maps libc internal fundamental typedef macros (`__*_T_TYPE`) for SPARC and defines “type matches” feature macros.
- Important symbols/configuration: assignments for `__DEV_T_TYPE`, `__INO_T_TYPE`, `__TIME_T_TYPE`, etc.; arch64/sparcv9 sets `__OFF_T_MATCHES_OFF64_T`, `__INO_T_MATCHES_INO64_T`, `__STATFS_MATCHES_STATFS64`, `__KERNEL_OLD_TIMEVAL_MATCHES_TIMEVAL64`; `__FD_SETSIZE=1024`.
- Dependencies: include only through `<sys/types.h>`/`<bits/types.h>`.
- Integration role: base type-size truth source used throughout libc header generation.
- Risks: these macros directly determine ABI widths; wrong values cascade across many public structs.
- Study notes: essential companion when reasoning about `struct stat`, `rlimit`, and largefile/time transitions.

### FILE: `sources/base-system/glibc/sysdeps/unix/sysv/linux/sparc/bits/wordsize.h`
- Purpose: determines SPARC ABI word size from compiler predefines.
- Important symbols/configuration: `__WORDSIZE=64` for `__arch64__`/`__sparcv9`, else `32`; 32-bit compatibility flags `__WORDSIZE32_SIZE_ULONG=0`, `__WORDSIZE32_PTRDIFF_LONG=0`; `__WORDSIZE_TIME64_COMPAT32=1`.
- Dependencies: low-level include used by many `bits/*` headers.
- Integration role: primary branch condition for nearly all ABI split logic in this directory.
- Risks: toolchain define mismatch would poison all downstream layout/constant decisions.
- Study notes: start here when auditing any sparc32 vs sparc64 divergence.

