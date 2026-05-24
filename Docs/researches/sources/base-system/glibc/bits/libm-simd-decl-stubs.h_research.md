# Research: sources/base-system/glibc/bits/libm-simd-decl-stubs.h

Source group: `group-002259-aa5dcbdf8cac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/bits/atomic_wide_counter.h`
- **Purpose:** Defines `__atomic_wide_counter`, a monotonic wide counter type (single writer, many readers) with at least 62-bit semantics.
- **Key symbols/config:** Union overlays `unsigned long long __value64` with 32-bit halves `__low/__high`; comment constrains per-increment size (< `2**31`).
- **Integration/risk/study:** Low-level ABI/data-layout contract for lock-free counter users; correctness depends on external atomic update/read discipline.

## `sources/base-system/glibc/bits/byteswap.h`
- **Purpose:** Provides byte-order swap helpers for 16/32/64-bit integers.
- **Key symbols/config:** `__bswap_constant_{16,32,64}` macros plus inline `__bswap_{16,32,64}` using `__builtin_bswap*` when `__GNUC_PREREQ` permits.
- **Integration/risk/study:** Included via `<byteswap.h>/<netinet/in.h>/<endian.h>` paths; fallback macros preserve portability but require integer-width assumptions from `<bits/types.h>`.

## `sources/base-system/glibc/bits/confname.h`
- **Purpose:** Declares `enum` namespaces for `pathconf/fpathconf` (`_PC_*`), `sysconf` (`_SC_*`), and `confstr` (`_CS_*`) name IDs.
- **Key symbols/config:** Very large ABI-stable constant set; includes aliases (`_SC_PAGE_SIZE`, `_SC_IOV_MAX`, `_CS_POSIX_*`).
- **Integration/risk/study:** Numeric stability is critical for libc/kernel/userspace contracts; gaps/offset tricks (e.g., `_SC_IPV6 = _SC_LEVEL1_ICACHE_SIZE + 50`) are compatibility-sensitive.

## `sources/base-system/glibc/bits/dirent.h`
- **Purpose:** Defines `struct dirent` (and optional `struct dirent64`) layout.
- **Key symbols/config:** Feature-controlled inode width (`__USE_FILE_OFFSET64`), fields `d_reclen/d_type/d_namlen`, flexible `d_name[1]`, capability macros `_DIRENT_HAVE_*`.
- **Integration/risk/study:** ABI for `readdir` family; `d_name[1]` is trailing storage convention, so callers must not assume fixed record size.

## `sources/base-system/glibc/bits/dirent_ext.h`
- **Purpose:** Placeholder for system-specific `<dirent.h>` extensions.
- **Key symbols/config:** Only include-guard enforcement; no extra symbols.
- **Integration/risk/study:** Signals “generic/no extensions” baseline.

## `sources/base-system/glibc/bits/dl_find_object.h`
- **Purpose:** Declares target-specific properties for `dl_find_object`.
- **Key symbols/config:** `DLFO_STRUCT_HAS_EH_DBASE=0`, `DLFO_STRUCT_HAS_EH_COUNT=0`, `DLFO_EH_SEGMENT_TYPE=PT_GNU_EH_FRAME`.
- **Integration/risk/study:** Runtime loader/introspection behavior depends on these toggles; consumers must handle missing optional struct members.

## `sources/base-system/glibc/bits/dlfcn.h`
- **Purpose:** Defines `dlopen` mode flags and GNU profiling helper hooks.
- **Key symbols/config:** `RTLD_*` (`LAZY/NOW/GLOBAL/LOCAL/NODELETE/...`), `DL_CALL_FCT` macro, `_dl_mcount_wrapper_check`.
- **Integration/risk/study:** Central ABI for dynamic loading; `RTLD_LOCAL=0` reflects default visibility model.

## `sources/base-system/glibc/bits/elfclass.h`
- **Purpose:** Exposes native ELF class and common ELF hash index type.
- **Key symbols/config:** `__ELF_NATIVE_CLASS` from `__WORDSIZE`; `typedef uint32_t Elf_Symndx`.
- **Integration/risk/study:** Linker/loader code relies on wordsize accuracy from `<bits/wordsize.h>`.

## `sources/base-system/glibc/bits/endian.h`
- **Purpose:** Stub placeholder for machine byte-order definition.
- **Key symbols/config:** Hard `#error Machine byte order unknown.`
- **Integration/risk/study:** Build blocker until arch-specific `__BYTE_ORDER` header is supplied.

## `sources/base-system/glibc/bits/environments.h`
- **Purpose:** Declares supported POSIX programming environments (ILP32/LP64/off_t models).
- **Key symbols/config:** Branches on `__WORDSIZE`; sets `_POSIX_V7_*`, legacy `_POSIX_V6_*`, `_XBS5_*`; defines `__ILP32_OFFBIG_CFLAGS` for 32-bit.
- **Integration/risk/study:** Impacts `sysconf/confstr` environment reporting and large-file ABI expectations.

## `sources/base-system/glibc/bits/errno.h`
- **Purpose:** Generic template for errno constants.
- **Key symbols/config:** Hard `#error "Generic bits/errno.h included -- port is incomplete."`
- **Integration/risk/study:** Must be overridden per port with full C/POSIX errno macro set; currently unusable.

## `sources/base-system/glibc/bits/fcntl.h`
- **Purpose:** Defines file open/fcntl flags, lock structures, and advisory constants.
- **Key symbols/config:** `O_*`, `F_*`, `FD_CLOEXEC`, `struct flock/flock64`, lock types, `POSIX_FADV_*`.
- **Integration/risk/study:** Core file-descriptor ABI; flag values are OS-contract-critical and feature-macro gated (`__USE_MISC`, `__USE_XOPEN2K8`, etc.).

## `sources/base-system/glibc/bits/fenv.h`
- **Purpose:** Minimal floating-point environment definitions for generic target.
- **Key symbols/config:** `FE_ALL_EXCEPT=0`, `fexcept_t`, stub `fenv_t`, `FE_DFL_ENV`, optional C23 `femode_t`.
- **Integration/risk/study:** Indicates no exception/rounding-mode support in this generic layer; real FP control requires arch override.

## `sources/base-system/glibc/bits/floatn-common.h`
- **Purpose:** Common TS 18661 `_FloatN/_FloatNx` capability and compatibility layer.
- **Key symbols/config:** `__HAVE_FLOAT*`, `__HAVE_DISTINCT_FLOAT*`, literal helpers (`__f32`, `__f64x`), complex aliases (`__CFLOAT*`), old-compiler typedef/builtin fallbacks.
- **Integration/risk/study:** Heavy compiler-version gating (`__GNUC_PREREQ`, C++ differences); subtle ABI/type-compat behavior for generic math APIs.

## `sources/base-system/glibc/bits/floatn.h`
- **Purpose:** Target-level `_Float128/_Float64x` capability switches, then imports common floatn logic.
- **Key symbols/config:** Here sets `__HAVE_FLOAT128=0`, `__HAVE_FLOAT64X=0`, undef placeholders for `__f128`/`__CFLOAT128`.
- **Integration/risk/study:** Disables binary128 interfaces on this generic target; math headers derive exposed APIs from these macros.

## `sources/base-system/glibc/bits/flt-eval-method.h`
- **Purpose:** Defines `__GLIBC_FLT_EVAL_METHOD` used for `float_t/double_t` decisions.
- **Key symbols/config:** Mirrors `__FLT_EVAL_METHOD__` except maps `-1`/undefined to `0`.
- **Integration/risk/study:** Protects against indeterminate compiler macro values; affects expression evaluation precision semantics.

## `sources/base-system/glibc/bits/fp-fast.h`
- **Purpose:** Maps compiler fast-FMA capability macros to standard `FP_FAST_*`.
- **Key symbols/config:** Defines `FP_FAST_FMA/FMAF/FMAL` if corresponding `__FP_FAST_*` exists under `__USE_ISOC99`.
- **Integration/risk/study:** Pure feature-propagation layer; performance-tuning code may branch on these macros.

## `sources/base-system/glibc/bits/fp-logb.h`
- **Purpose:** Declares `ilogb` edge-case policy macros.
- **Key symbols/config:** `__FP_LOGB0_IS_MIN=0`, `__FP_LOGBNAN_IS_MIN=0` (i.e., `-INT_MAX` / `INT_MAX` style).
- **Integration/risk/study:** Affects numeric conformance corner cases in math consumers.

## `sources/base-system/glibc/bits/hwcap.h`
- **Purpose:** Arch hook for `AT_HWCAP` bit definitions.
- **Key symbols/config:** No bits defined in generic version.
- **Integration/risk/study:** Feature dispatch based on auxv HWCAP is unavailable until arch-specific override adds bits.

## `sources/base-system/glibc/bits/in.h`
- **Purpose:** Generic Internet protocol socket option constants and related structs.
- **Key symbols/config:** `SOL_IP/SOL_IPV6`, many `IP_*` and `IPV6_*` option constants, PMTU policies, optional `struct ip_opts`.
- **Integration/risk/study:** Header warns not to assume Linux kernel defs (`__USE_KERNEL_IPV6_DEFS=0`); option values are networking ABI contracts.

## `sources/base-system/glibc/bits/indirect-return.h`
- **Purpose:** Marks `swapcontext`-style indirect return behavior.
- **Key symbols/config:** Defines empty `__INDIRECT_RETURN`.
- **Integration/risk/study:** Compiler/analysis hint point; arch ports may need special annotation semantics here.

## `sources/base-system/glibc/bits/ioctl-types.h`
- **Purpose:** Legacy ioctl argument structure definitions (`sgtty`, winsize, ttysize, etc.).
- **Key symbols/config:** `struct tchars/ltchars/sgttyb/winsize/ttysize`, Hurd `_IOT_*` descriptors, conditional declarations based on ioctl macros.
- **Integration/risk/study:** Compatibility-heavy and conditional; `sizeof` macro hack around BSD ioctl macro style is fragile but intentional.

## `sources/base-system/glibc/bits/ioctls.h`
- **Purpose:** Placeholder for extra ioctl constants.
- **Key symbols/config:** Intentionally empty.
- **Integration/risk/study:** Indicates generic target adds no extra ioctl command definitions.

## `sources/base-system/glibc/bits/ipc.h`
- **Purpose:** Core SysV IPC permission and control constants/types.
- **Key symbols/config:** `IPC_CREAT/EXCL/NOWAIT`, `IPC_RMID/SET/STAT`, `IPC_PRIVATE`, `struct ipc_perm`.
- **Integration/risk/study:** Shared base for msg/sem/shm headers; field widths derive from `<bits/types.h>`.

## `sources/base-system/glibc/bits/ipctypes.h`
- **Purpose:** Defines auxiliary IPC type aliases.
- **Key symbols/config:** `__ipc_pid_t` is `unsigned short` on 32-bit, `int` otherwise.
- **Integration/risk/study:** Layout-sensitive for SysV shared structs; architecture width affects ABI.

## `sources/base-system/glibc/bits/iscanonical.h`
- **Purpose:** Defines `iscanonical(x)` math macro for canonical FP encoding check.
- **Key symbols/config:** Returns `1` after forced semantic-type conversion `(void)(__typeof(x))(x)`.
- **Integration/risk/study:** Preserves conversion side effects/exceptions while asserting all interchange formats are canonical on this generic path.

## `sources/base-system/glibc/bits/libc-header-start.h`
- **Purpose:** Early header bootstrap for feature-test macro normalization.
- **Key symbols/config:** Computes `__GLIBC_USE_*` toggles for LIB_EXT2, IEC 60559 BFP/EXT/FUNCS/TYPES (including C23 interactions).
- **Integration/risk/study:** Central to API visibility; no include guard by design because macro state at include-time matters.

## `sources/base-system/glibc/bits/libm-simd-decl-stubs.h`
- **Purpose:** Supplies empty `__DECL_SIMD_*` macros so math vector declaration machinery can expand safely.
- **Key symbols/config:** Large generated-style list across scalar types (`f`, `l`, `f16/f32/...` variants).
- **Integration/risk/study:** Stub fallback when target has no explicit SIMD annotation header; avoids preprocessor breakage.

## `sources/base-system/glibc/bits/link.h`
- **Purpose:** Placeholder for architecture-specific `<link.h>` definitions.
- **Key symbols/config:** Hard `#error "Architecture-specific definition needed."`
- **Integration/risk/study:** Build blocker; dynamic linker data structures not defined for this generic port.

## `sources/base-system/glibc/bits/link_lavcurrent.h`
- **Purpose:** Defines current audit interface version for dynamic linker (`la_version` handshake).
- **Key symbols/config:** `LAV_CURRENT 2`.
- **Integration/risk/study:** Used by rtld-audit implementations to negotiate struct/API version.

## `sources/base-system/glibc/bits/local_lim.h`
- **Purpose:** Stub hook for implementation-specific POSIX limits.
- **Key symbols/config:** No limits defined.
- **Integration/risk/study:** Upstream wrappers may provide fallbacks; missing concrete limits may reduce compile-time constants available to apps.

## `sources/base-system/glibc/bits/long-double.h`
- **Purpose:** Describes long-double ABI relationship and redirection behavior.
- **Key symbols/config:** Sets `__NO_LONG_DOUBLE_MATH=1` (long double ABI-compatible with double), `__LDOUBLE_REDIRECTS_TO_FLOAT128_ABI=0`.
- **Integration/risk/study:** Drives symbol redirection and math API variants; critical for libm/libc ABI consistency.

## `sources/base-system/glibc/bits/math-vector.h`
- **Purpose:** Entry point for platform SIMD math declarations.
- **Key symbols/config:** Includes `<bits/libm-simd-decl-stubs.h>` as default empty declaration set.
- **Integration/risk/study:** Arch-specific versions should override with real SIMD attributes.

## `sources/base-system/glibc/bits/mathdef.h`
- **Purpose:** Guard-only compatibility header for `<complex.h>` inclusion path.
- **Key symbols/config:** No additional content beyond include check.
- **Integration/risk/study:** Structural placeholder in complex/math header layering.

## `sources/base-system/glibc/bits/mman.h`
- **Purpose:** Defines memory mapping/protection/advice/locking constants (BSD-style generic set).
- **Key symbols/config:** `PROT_*`, `MAP_*`, `MADV_*`, `POSIX_MADV_*`, `MS_*`, GNU `MREMAP_*`, `MCL_*`.
- **Integration/risk/study:** Constants encode libc emulation/system ABI expectations; semantics may differ on non-BSD/Linux kernels.

## `sources/base-system/glibc/bits/mman_ext.h`
- **Purpose:** Placeholder for `<sys/mman.h>` extensions.
- **Key symbols/config:** Include guard only.
- **Integration/risk/study:** No target-specific mmap extensions available in this generic layer.

## `sources/base-system/glibc/bits/mqueue.h`
- **Purpose:** POSIX message queue base types.
- **Key symbols/config:** `typedef int mqd_t;` and `struct mq_attr` fields (`mq_flags/maxmsg/msgsize/curmsgs`).
- **Integration/risk/study:** ABI-visible struct; kernel/libc interop depends on exact field order/types.

## `sources/base-system/glibc/bits/msq.h`
- **Purpose:** SysV message queue constants and descriptor structure.
- **Key symbols/config:** `MSG_NOERROR`, `msgqnum_t/msglen_t`, `struct msqid_ds`.
- **Integration/risk/study:** Uses `struct ipc_perm`; type-size choices (`unsigned short`) constrain queue limits.

## `sources/base-system/glibc/bits/netdb.h`
- **Purpose:** Defines `struct netent` for network database entries.
- **Key symbols/config:** Fields `n_name/n_aliases/n_addrtype/n_net` (`uint32_t` network number).
- **Integration/risk/study:** Comment notes assumption that network number fits expected width.

## `sources/base-system/glibc/bits/param.h`
- **Purpose:** Stub for legacy BSD-style system parameter macros.
- **Key symbols/config:** Documentation indicates expected macros like `EXEC_PAGESIZE`; none provided here.
- **Integration/risk/study:** Compatibility code including `<sys/param.h>` may miss legacy constants unless overridden.

## `sources/base-system/glibc/bits/poll.h`
- **Purpose:** Poll event bit definitions.
- **Key symbols/config:** `POLLIN/POLLPRI/POLLOUT`, optional XOPEN aliases (`POLLRDNORM` etc.), implicit status bits (`POLLERR/HUP/NVAL`).
- **Integration/risk/study:** Numeric values feed `poll()` ABI and signal/error handling patterns.

## `sources/base-system/glibc/bits/posix_opt.h`
- **Purpose:** Stub hook for POSIX option macro definitions.
- **Key symbols/config:** No macros defined.
- **Integration/risk/study:** Leaves option exposure to other headers/overrides; generic port may underreport capabilities.

## `sources/base-system/glibc/bits/pthreadtypes.h`
- **Purpose:** Thread support marker.
- **Key symbols/config:** Explicit comment: “No thread support.”
- **Integration/risk/study:** Strong indicator this generic config is non-POSIX-thread-capable unless replaced by arch/OS-specific implementation.

## `sources/base-system/glibc/bits/resource.h`
- **Purpose:** Resource limits, rusage, and priority constants/types.
- **Key symbols/config:** `enum __rlimit_resource` (`RLIMIT_*`), `RLIM_INFINITY`, `struct rlimit{,64}`, `RUSAGE_*`, `PRIO_*`.
- **Integration/risk/study:** File-offset mode affects `rlim_t`; aliases (`RLIMIT_NOFILE`, `RLIMIT_VMEM`) preserve historical compatibility.

## `sources/base-system/glibc/bits/sched.h`
- **Purpose:** Scheduling policy constants and scheduler parameter include.
- **Key symbols/config:** `SCHED_OTHER/FIFO/RR`; includes `struct sched_param`.
- **Integration/risk/study:** Minimal baseline; advanced policies absent in generic header.

## `sources/base-system/glibc/bits/select.h`
- **Purpose:** `fd_set` bit-manipulation macros for `select`.
- **Key symbols/config:** `__FD_ZERO/SET/CLR/ISSET`.
- **Integration/risk/study:** Assumes `fd_set` internals/macros from surrounding headers (`__FDS_BITS`, `__FD_ELT`, `__FD_MASK`) are consistent.

## `sources/base-system/glibc/bits/sem.h`
- **Purpose:** SysV semaphore constants and descriptor structure.
- **Key symbols/config:** `SEM_UNDO`, `GET*/SET*` commands, `struct semid_ds`, `_SEM_SEMUN_UNDEFINED=1`.
- **Integration/risk/study:** User must define `union semun`; common portability pitfall explicitly documented.

## `sources/base-system/glibc/bits/setjmp.h`
- **Purpose:** Stub machine-dependent jump buffer type.
- **Key symbols/config:** `typedef int __jmp_buf[1];`
- **Integration/risk/study:** Placeholder only; real context-save ABI not implemented here.

## `sources/base-system/glibc/bits/shm.h`
- **Purpose:** SysV shared memory constants, alignment, and descriptor struct.
- **Key symbols/config:** `SHM_RDONLY/RND/REMAP`, `SHM_LOCK/UNLOCK`, `SHMLBA` via `__getpagesize()`, `struct shmid_ds`.
- **Integration/risk/study:** Runtime page-size dependency for attach alignment; struct layout is ABI-critical.

## `sources/base-system/glibc/bits/sigaction.h`
- **Purpose:** Defines `struct sigaction`, `SA_*` flags, and `SIG_BLOCK` modes.
- **Key symbols/config:** Optional handler union (`sa_handler`/`sa_sigaction`) under feature macros; BSD-like default flag values.
- **Integration/risk/study:** Comment warns real POSIX behavior may need system-dependent override; flag semantics are kernel-interface-sensitive.

## `sources/base-system/glibc/bits/sigcontext.h`
- **Purpose:** Stub signal-context structure.
- **Key symbols/config:** `struct sigcontext { sc_onstack; sc_mask; ... }`.
- **Integration/risk/study:** Incomplete register state definition; insufficient for real signal frame interoperability.

## `sources/base-system/glibc/bits/sigevent-consts.h`
- **Purpose:** Defines `sigevent.sigev_notify` values.
- **Key symbols/config:** `SIGEV_SIGNAL`, `SIGEV_NONE`, `SIGEV_THREAD`.
- **Integration/risk/study:** Basic POSIX notification modes only.

## `sources/base-system/glibc/bits/siginfo-consts.h`
- **Purpose:** Enumerates `si_code` values for generic and signal-specific cases.
- **Key symbols/config:** Base `SI_*` negatives, optional `ILL_*`, `FPE_*`, `SEGV_*`, `BUS_*`, `TRAP_*`, `CLD_*`, `POLL_*` under feature macros.
- **Integration/risk/study:** Consumer code must honor feature-test macro gating before assuming symbol presence.

## `sources/base-system/glibc/bits/signal_ext.h`
- **Purpose:** Placeholder for signal API extensions.
- **Key symbols/config:** Include enforcement only.
- **Integration/risk/study:** No extra system-specific signal extensions in generic layer.

## `sources/base-system/glibc/bits/signum-arch.h`
- **Purpose:** Architecture-specific signal number assignments beyond generic core.
- **Key symbols/config:** Assigns `SIGBUS/SIGSYS/.../SIGUSR2`, aliases (`SIGIO`, `SIGCLD`), sets no RT range (`__SIGRTMIN==__SIGRTMAX==32`).
- **Integration/risk/study:** Signal-number ABI is process-interface critical; no usable realtime signal span by default.

## `sources/base-system/glibc/bits/signum-generic.h`
- **Purpose:** Generic signal constants/macros and composition with arch-specific values.
- **Key symbols/config:** `SIG_ERR/SIG_DFL/SIG_IGN`, historical POSIX signals, includes `<bits/signum-arch.h>`, sets `_NSIG`.
- **Integration/risk/study:** Defines canonical numbering model and compatibility aliases.

## `sources/base-system/glibc/bits/sigstack.h`
- **Purpose:** Alternate signal stack size constants.
- **Key symbols/config:** `MINSIGSTKSZ=8192`, `SIGSTKSZ=MINSIGSTKSZ+32768`.
- **Integration/risk/study:** Generic fixed values may be suboptimal for some archs/features; arch overrides may refine.

## `sources/base-system/glibc/bits/sigstksz.h`
- **Purpose:** Extension hook for `MINSIGSTKSZ` behavior.
- **Key symbols/config:** Include guard only in generic version.
- **Integration/risk/study:** No dynamic sizing logic here.

## `sources/base-system/glibc/bits/sigthread.h`
- **Purpose:** Declares thread-level signal-mask API.
- **Key symbols/config:** `pthread_sigmask(int, const __sigset_t*, __sigset_t*)`.
- **Integration/risk/study:** Bridges pthread/signal interfaces even in generic header set.

## `sources/base-system/glibc/bits/sockaddr.h`
- **Purpose:** Common socket address type/member macros.
- **Key symbols/config:** `sa_family_t`, `__SOCKADDR_COMMON`, `__SOCKADDR_COMMON_SIZE`, `_SS_SIZE=128`.
- **Integration/risk/study:** Shared by many sockaddr structs; alignment/size constants are ABI foundational.

## `sources/base-system/glibc/bits/socket.h`
- **Purpose:** Comprehensive socket API constants, core structs, and ancillary-data macros.
- **Key symbols/config:** `socklen_t`, `SOCK_*` types/flags, `PF_*/AF_*`, `sockaddr`, `sockaddr_storage`, `msghdr/cmsghdr`, `CMSG_*`, `SCM_*`, `SOL_SOCKET`, `SO_*`, `linger`.
- **Integration/risk/study:** High ABI density; inline `__cmsg_nxthdr` includes safety checks against malformed ancillary buffers.

## `sources/base-system/glibc/bits/spawn_ext.h`
- **Purpose:** Placeholder for POSIX spawn extensions.
- **Key symbols/config:** Include enforcement only.
- **Integration/risk/study:** No generic extension flags/APIs exposed.

## `sources/base-system/glibc/bits/ss_flags.h`
- **Purpose:** Defines `stack_t.ss_flags` values.
- **Key symbols/config:** `SS_ONSTACK`, `SS_DISABLE`.
- **Integration/risk/study:** Used by `sigaltstack` state management.

## `sources/base-system/glibc/bits/stat.h`
- **Purpose:** Generic `struct stat` layout and file-mode bit constants.
- **Key symbols/config:** `struct stat/stat64` (feature-dependent 64-bit fields), `__S_IF*`, permission bits, `__S_TYPEIS*` stubs returning 0.
- **Integration/risk/study:** Minimal BSD-like set; missing fields like block counts/blksize in this generic template can differ from Linux expectations.

## `sources/base-system/glibc/bits/statfs.h`
- **Purpose:** Filesystem statistics structure (`statfs`) definitions.
- **Key symbols/config:** `struct statfs/statfs64` with file-offset-size conditionals, `f_spare[6]`.
- **Integration/risk/study:** Comment highlights fixed-size RPC ABI concerns (Hurd); struct size stability is important.

## `sources/base-system/glibc/bits/statvfs.h`
- **Purpose:** Filesystem statistics structure (`statvfs`) and flags.
- **Key symbols/config:** `struct statvfs/statvfs64`, flags `ST_RDONLY`, `ST_NOSUID`.
- **Integration/risk/study:** Similar fixed-size compatibility constraints as `statfs`.

## `sources/base-system/glibc/bits/stdint-intn.h`
- **Purpose:** Defines exact-width signed integer typedefs.
- **Key symbols/config:** `int8_t/int16_t/int32_t/int64_t` from internal base types.
- **Integration/risk/study:** Straight mapping layer for `<stdint.h>`.

## `sources/base-system/glibc/bits/stdint-least.h`
- **Purpose:** Defines least-width signed/unsigned integer typedefs.
- **Key symbols/config:** `int_leastN_t`, `uint_leastN_t`.
- **Integration/risk/study:** Depends on `<bits/types.h>` choosing minimum-capable underlying types.

## `sources/base-system/glibc/bits/stdint-uintn.h`
- **Purpose:** Defines exact-width unsigned integer typedefs.
- **Key symbols/config:** `uint8_t/16_t/32_t/64_t`.
- **Integration/risk/study:** Companion to signed exact-width typedef header.

## `sources/base-system/glibc/bits/stdlib-bsearch.h`
- **Purpose:** Inline implementation of `bsearch`.
- **Key symbols/config:** Iterative halving on `__nmemb`, comparator callback `__compar_fn_t`, guarded cast-qual diagnostic pragmas for GCC.
- **Integration/risk/study:** Returns first found match in current search path, not guaranteed first duplicate globally; comparator contract must be strict weak ordering.

## `sources/base-system/glibc/bits/syslog-path.h`
- **Purpose:** Defines syslog device path constant.
- **Key symbols/config:** `_PATH_LOG "/dev/log"`.
- **Integration/risk/study:** Hardcoded path may differ across nontraditional syslog setups.

## `sources/base-system/glibc/bits/sysmacros.h`
- **Purpose:** Declares/defines `major`, `minor`, `makedev` macro templates for 64-bit `dev_t` encoding.
- **Key symbols/config:** `__SYSMACROS_DECLARE_*` and `__SYSMACROS_DEFINE_*` bitfield extraction/composition logic.
- **Integration/risk/study:** Encoding compatibility promise (legacy + Linux-like); incompatible kernels must override.

## `sources/base-system/glibc/bits/termios-baud.h`
- **Purpose:** Baud rate constants for `speed_t`.
- **Key symbols/config:** POSIX rates (`B0..B38400`) plus many extended rates up to `B10000000`; GNU `SPEED_MAX`.
- **Integration/risk/study:** Numeric rates as literal values (not bitmasks) imply “sane speed_t” model; portability to ioctl-based encoded baud APIs may differ.

## `sources/base-system/glibc/bits/termios.h`
- **Purpose:** Defines termios types, `struct termios`, flags, control-char indices, and tc* action constants.
- **Key symbols/config:** `tcflag_t/cc_t/speed_t`, many `c_iflag/c_oflag/c_cflag/c_lflag` bits, `NCCS=20`, `TCSANOW/TCSA*`, `TC*FLUSH`, `TC*ON/OFF`.
- **Integration/risk/study:** Feature-macro dependent visibility and legacy aliases are extensive; bit assignments are ABI-critical for tty ioctls/syscalls.

## `sources/base-system/glibc/bits/time.h`
- **Purpose:** Time constants and clock IDs.
- **Key symbols/config:** `CLOCKS_PER_SEC=1_000_000`, optional `CLK_TCK` via `__sysconf(2)`, POSIX clocks (`CLOCK_REALTIME`, `CLOCK_MONOTONIC`, etc.), `TIMER_ABSTIME`.
- **Integration/risk/study:** Mix of historical/XSI conventions and POSIX199309 feature gating.

## `sources/base-system/glibc/bits/time64.h`
- **Purpose:** Defines always-64-bit underlying type macro for `__time64_t`.
- **Key symbols/config:** `__TIME64_T_TYPE` resolves to `__TIME_T_TYPE` if `__TIMESIZE==64`, else `__SQUAD_TYPE`.
- **Integration/risk/study:** Core Y2038-transition plumbing for dual-time ABI support.

## `sources/base-system/glibc/bits/timesize.h`
- **Purpose:** Declares default ABI `time_t` bit width.
- **Key symbols/config:** `__TIMESIZE 64`.
- **Integration/risk/study:** Drives many conditional type mappings across libc headers.

## `sources/base-system/glibc/bits/typesizes.h`
- **Purpose:** Central mapping from abstract libc type macros to concrete underlying C types.
- **Key symbols/config:** Defines `__DEV_T_TYPE`, `__OFF_T_TYPE`, `__TIME_T_TYPE`, many others; sets match macros (`__OFF_T_MATCHES_OFF64_T`, etc.) based on `__LP64__`; `__FD_SETSIZE=1024`.
- **Integration/risk/study:** One of the most ABI-critical headers; mismatches cause widespread binary/layout incompatibilities.

## `sources/base-system/glibc/bits/uintn-identity.h`
- **Purpose:** Inline identity helpers for fixed-width unsigned integers.
- **Key symbols/config:** `__uint16_identity`, `__uint32_identity`, `__uint64_identity`.
- **Integration/risk/study:** Used by endian-conversion macros to enforce type-checking and diagnostics without changing value.

## `sources/base-system/glibc/bits/uio-ext.h`
- **Purpose:** Extension flags for `preadv2/pwritev2`.
- **Key symbols/config:** `RWF_HIPRI/DSYNC/SYNC/NOWAIT/APPEND`.
- **Integration/risk/study:** API availability may outpace kernel support; callers must handle `EINVAL/ENOSYS` runtime behavior.

## `sources/base-system/glibc/bits/uio_lim.h`
- **Purpose:** Declares implementation limits related to vectored I/O.
- **Key symbols/config:** Explicitly `#undef __IOV_MAX` (no compile-time fixed limit exposed here).
- **Integration/risk/study:** Applications should query runtime limits (`sysconf`) rather than assuming constant.

## `sources/base-system/glibc/bits/unistd_ext.h`
- **Purpose:** Placeholder for `<unistd.h>` extensions.
- **Key symbols/config:** Include enforcement only.
- **Integration/risk/study:** No generic extension symbols.

## `sources/base-system/glibc/bits/utmp.h`
- **Purpose:** Defines `lastlog`, `utmp`, and related constants for login/accounting records.
- **Key symbols/config:** Fixed field sizes (`UT_LINESIZE/UT_NAMESIZE/UT_HOSTSIZE`), time32/64-compat layout guards, `ut_type` enums (`USER_PROCESS`, etc.), compatibility aliases (`ut_name`, `ut_time`).
- **Integration/risk/study:** File/shared-memory ABI must remain stable across 32/64-bit processes (`__WORDSIZE_TIME64_COMPAT32` logic is central).

## `sources/base-system/glibc/bits/utsname.h`
- **Purpose:** Configures field lengths for `struct utsname`.
- **Key symbols/config:** `_UTSNAME_LENGTH=1024`, `_UTSNAME_DOMAIN_LENGTH=0` (no domainname field).
- **Integration/risk/study:** Determines ABI/layout of uname result struct via wrapper headers.

## `sources/base-system/glibc/bits/waitflags.h`
- **Purpose:** Wait-option flag definitions for `waitpid`/`waitid`.
- **Key symbols/config:** `WNOHANG`, `WUNTRACED`, optional `WSTOPPED/WCONTINUED/WNOWAIT/WEXITED`.
- **Integration/risk/study:** Feature-macro gating affects portable code paths for child-state polling.

## `sources/base-system/glibc/bits/waitstatus.h`
- **Purpose:** Macros to decode/construct wait status integers.
- **Key symbols/config:** `__WEXITSTATUS`, `__WTERMSIG`, `__WIF*`, `__WCOREDUMP`, `__W_EXITCODE`, `__W_STOPCODE`, `__W_CONTINUED`.
- **Integration/risk/study:** Encodes process-status bit protocol assumptions used by libc and applications.

## `sources/base-system/glibc/bits/wchar.h`
- **Purpose:** Defines internal `__WCHAR_MAX`/`__WCHAR_MIN` with compiler-macro fallback logic.
- **Key symbols/config:** Prefers `__WCHAR_MAX__/__WCHAR_MIN__`; fallback uses `L'\0'` expressions to preserve type behavior across C/C++ and preprocessor.
- **Integration/risk/study:** Subtle constant-expression correctness handling for signed/unsigned `wchar_t`.

## `sources/base-system/glibc/bits/wordsize.h`
- **Purpose:** Template/stub for target word-size and related ABI knobs.
- **Key symbols/config:** Hard `#error`, then template macros (`__WORDSIZE`, `__WORDSIZE32_SIZE_ULONG`, `__WORDSIZE32_PTRDIFF_LONG`, `__WORDSIZE_TIME64_COMPAT32`).
- **Integration/risk/study:** Mandatory porting file; until filled, many dependent headers (`elfclass`, `typesizes`, environment selection) are unusable.

