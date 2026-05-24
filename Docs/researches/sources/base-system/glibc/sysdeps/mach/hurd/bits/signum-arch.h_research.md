# Research: sources/base-system/glibc/sysdeps/mach/hurd/bits/signum-arch.h

Source group: `group-002791-97aabdcdd986`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/errno.h`
- Purpose: Hurd/Mach errno namespace for glibc, combining POSIX-like `E*` values plus Mach/MIG/device error domains.
- Important symbols/config: `enum __error_t_codes`, macro redefinitions for every `E*`, domain-specific ranges (`0x400000xx` Hurd, `0x1000xxxx` Mach message, small ints for `EKERN_*`, negatives for `EMIG_*`), `_HURD_ERRNOS 122`.
- Dependencies: Generated from `errnos.awk` using `errno.texi`, `mach/message.h`, `mach/kern_return.h`, `mach/mig_errors.h`, `device/device_types.h`.
- Integration role: Canonical mapping used by `<errno.h>` and by code translating Mach RPC/kernel errors into libc-visible errors.
- Risks: Auto-generated file must not be hand-edited; mixed signed/unsigned/range semantics can break code assuming Linux-style small positive errno values.
- Study notes: Hurd preserves C requirement via macros and also keeps enum names for debugger/readability; note explicit alias `EWOULDBLOCK EAGAIN`.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/fcntl.h`
- Purpose: Defines Hurd-specific `open(2)`/`fcntl(2)` flags and lock constants.
- Important symbols/config: Access bits model (`O_RDONLY=0x1`, `O_WRONLY=0x2`, `O_RDWR` bitwise OR), Hurd lookup/open-mode flags (`O_NOLINK`, `O_NOTRANS`, `O_HURD`), action flags (`O_TRUNC`, `O_CLOEXEC`, `O_TMPFILE`), `F_*` command numbers, `FD_CLOEXEC`.
- Dependencies: `<sys/types.h>`, `<bits/types.h>`, `<bits/types/struct_flock.h>`, feature test macros (`__USE_GNU`, `__USE_MISC`, `__USE_XOPEN2K8`, `__USE_FILE_OFFSET64`).
- Integration role: ABI contract for userland/open servers and fcntl command encoding on Hurd.
- Risks: Non-Linux numeric values and bit semantics can break portability if code hardcodes Linux constants; `O_NONBLOCK` dual meaning (lookup + runtime mode) is subtle.
- Study notes: `O_LARGEFILE` is `0` here; check feature guards when comparing headers across platforms.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/in.h`
- Purpose: IP/IPv6 socket option constants and related structs for Hurd.
- Important symbols/config: `SOL_IP`, many `IP_*`, `IP_PMTUDISC_*`, `SOL_IPV6`, `IPV6_*` option set, `__USE_KERNEL_IPV6_DEFS 0`, optional `struct ip_opts` and `struct in_pktinfo` under `__USE_MISC`.
- Dependencies: Included via `<netinet/in.h>` guard, uses `struct in_addr` from surrounding headers.
- Integration role: Network option ABI for `getsockopt/setsockopt` and control-message handling in Hurd socket stacks/translators.
- Risks: Option numbers differ across systems; compatibility code must avoid assuming Linux kernel headers define behavior.
- Study notes: This file intentionally decouples from Linux kernel IPv6 defs; RFC-era and legacy IPv6 option names coexist.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/ioctls.h`
- Purpose: Hurd ioctl encoding scheme plus tty/socket/network ioctl constants (BSD lineage).
- Important symbols/config: Bitfield encoders/decoders (`_IOC`, `_IOT`, `_IO*`, `_IOC_ENCODE_TYPE`), direction/type enums, large ioctl constant catalog (`TIOC*`, `FIO*`, `SIOC*`, compatibility `OTIOC*`).
- Dependencies: Must be included via `<hurd/ioctl.h>`/`<sys/ioctl.h>`; references many external structs (`termios`, `winsize`, `ifreq`, `arpreq`, etc.).
- Integration role: Core ABI for ioctl request construction and protocol between libc callers and device/network servers.
- Risks: Struct-size/type encoding tightly coupled; wrong type macros produce incompatible ioctl numbers; many legacy constants increase collision/confusion risk.
- Study notes: Preprocessor token tricks convert `struct foo` to `_IOT_foo`; understand this before adding new ioctl type descriptors.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/local_lim.h`
- Purpose: Hurd baseline compile-time limits for selected POSIX/local constants.
- Important symbols/config: `NAME_MAX 255`, `NGROUPS_MAX 256`, thread minima (`_POSIX_THREAD_KEYS_MAX`, `_POSIX_THREAD_THREADS_MAX`), `SEM_VALUE_MAX`.
- Dependencies: No includes; consumed through limit-related public headers.
- Integration role: Supplies guaranteed minima where Hurd otherwise prefers runtime `sysconf/pathconf`.
- Risks: These are conservative/contract values, not hard runtime ceilings; misuse as absolute limits can cause bugs.
- Study notes: Commentary clarifies GNU policy: avoid arbitrary fixed limits except where ABI/layout enforces one.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/mman_ext.h`
- Purpose: Hurd extensions for `<sys/mman.h>` GNU namespace.
- Important symbols/config: `SHM_ANON`, `MAP_32BIT`, `MAP_NORESERVE`, `MAP_EXCL`, aliases `MAP_TRYFIXED` and `MAP_FIXED_NOREPLACE`.
- Dependencies: Guarded by `_SYS_MMAN_H`, enabled under `__USE_GNU`.
- Integration role: Extra mmap/shm flags expected by GNU programs targeting Hurd.
- Risks: Semantic parity with Linux/BSD names is not guaranteed even when names match.
- Study notes: `MAP_FIXED_NOREPLACE` is mapped to Hurd’s `MAP_FIXED|MAP_EXCL` pattern.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/param.h`
- Purpose: Legacy BSD-style system parameter compatibility layer for Hurd.
- Important symbols/config: `BSD`, `BSD4_3`, `BSD4_4`, `GNU` version macro, `NMOUNT INT_MAX`, load-average scaling (`FSHIFT`, `FSCALE`).
- Dependencies: `<bits/mach/param.h>`, `<sys/param.h>` include path.
- Integration role: Supports old Unix/BSD code expecting `sys/param.h` macros.
- Risks: Deprecated interface can leak non-portable assumptions into modern code.
- Study notes: Header itself warns it is for compatibility and generally unwise for GNU-only code.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/posix_opt.h`
- Purpose: Declares POSIX/XOPEN feature availability macros for GNU/Hurd.
- Important symbols/config: Mix of `1`, versioned `200809L`, `0`, `-1`, and `#undef` for options like threads, clocks, AIO, realtime, shared memory, trace, IPv6, raw sockets.
- Dependencies: Included from `<unistd.h>`, optionally conditioned by `__USE_XOPEN2K8`.
- Integration role: Compile-time capability contract for applications and libc internals.
- Risks: Subtle difference between undefined/0/-1 impacts feature-detection logic; comments indicate some runtime-conditional capabilities.
- Study notes: File encodes policy status, not always kernel reality; some “might be available” options require runtime checks.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/signum-arch.h`
- Purpose: Architecture-specific signal numbering for Hurd target.
- Important symbols/config: Signal numbers (`SIGBUS=10`, `SIGSYS=12`, BSD/POSIX additions), aliases (`SIGIO`, `SIGIOT`, `SIGCLD`), no realtime support (`__SIGRTMIN == __SIGRTMAX == 32`).
- Dependencies: Must come via `<signal.h>`.
- Integration role: Ensures user/kernel/libc agreement on signal IDs and compatibility names.
- Risks: Any renumbering is ABI-breaking; lack of realtime range affects software expecting Linux-style RT signals.
- Study notes: Includes mixed historical families (BSD/System V/POSIX) explicitly for source compatibility.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/socket.h`
- Purpose: Hurd socket ABI types, constants, message flags, ancillary-data helpers, and socket options.
- Important symbols/config: `socklen_t`, `enum __socket_type` with `SOCK_CLOEXEC`/`SOCK_NONBLOCK`, `PF_/AF_` families, `sockaddr`/`sockaddr_storage`, `msghdr`/`cmsghdr`, `CMSG_*` macros, `SCM_*`, `SO_*`, `struct linger`.
- Dependencies: `<bits/wordsize.h>`, `<sys/types.h>`, `<bits/sockaddr.h>`, `__USE_MISC`, `__USE_EXTERN_INLINES`.
- Integration role: Primary contract for `socket`, `sendmsg/recvmsg`, control-message traversal, and socket option APIs.
- Risks: Ancillary parsing is memory-sensitive; wrong `cmsg_len` handling can cause truncation/security bugs (inline helper adds checks); flag values differ from Linux in places.
- Study notes: `SOCK_NONBLOCK` intentionally moved away from old `O_NONBLOCK` value to avoid flag collision.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/stat.h`
- Purpose: Defines Hurd `struct stat`/`stat64`, mode bits, and related flags/APIs.
- Important symbols/config: RPC-size-sensitive struct layout, dual 32/64 offset fields, timestamp layout switch (`__USE_XOPEN2K8`), Hurd extras (`st_fstype`, `st_author`, `st_flags`), GNU mode bits (`S_ITRANS`, `S_IUSEUNK`), BSD-like file-flag macros and `chflags/fchflags`.
- Dependencies: `<bits/types.h>`, feature macros (`__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`, `__USE_MISC`, `__USE_GNU`, `__USE_ATFILE`).
- Integration role: Filesystem metadata ABI used by libc and Hurd RPC layer (`io_stat`).
- Risks: Struct size must remain RPC-compatible; changing layout requires new message number; cross-platform assumptions on `struct stat` fields are unsafe.
- Study notes: Header explicitly documents MiG fragility and reserves spare fields for controlled evolution.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/statfs.h`
- Purpose: Defines filesystem statistics struct for `statfs` on Hurd.
- Important symbols/config: `struct statfs/statfs64`, offset-width conditional counters, `f_namelen`, `_STATFS_F_NAMELEN`.
- Dependencies: `<bits/types.h>`, `<sys/statfs.h>`.
- Integration role: RPC-facing filesystem stats layout (`file_statfs`) shared with statvfs implementation strategy.
- Risks: Hard ABI size constraint (16 ints) due to MiG/RPC; must stay in sync with `bits/statvfs.h`.
- Study notes: Comments explicitly mandate mirrored changes with statvfs definitions.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/statvfs.h`
- Purpose: Defines POSIX `statvfs` structs on Hurd using layout-compatible mapping to `statfs`.
- Important symbols/config: `struct statvfs/statvfs64`, `f_namemax` aligned to statfs `f_namelen`, mount flags enum (`ST_RDONLY`, `ST_NOSUID`, GNU extras like `ST_NOATIME`, `ST_RELATIME`).
- Dependencies: `<bits/types.h>`, feature macros (`__USE_FILE_OFFSET64`, `__USE_LARGEFILE64`, `__USE_GNU`).
- Integration role: POSIX VFS API backed by same RPC payload shape as `statfs`.
- Risks: Layout drift from `statfs` breaks implementation assumptions; flag values partly Linux-derived and not universally portable.
- Study notes: Keep one-to-one field correspondence with statfs when auditing changes.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/stdio_lim.h`
- Purpose: Hurd-specific stdio limit definitions.
- Important symbols/config: `FILENAME_MAX 1024`.
- Dependencies: Must be included via `<stdio.h>`.
- Integration role: Provides compile-time path-buffer guidance for stdio consumers.
- Risks: `FILENAME_MAX` is not a safe universal path bound for runtime file systems.
- Study notes: Minimal header; mainly compatibility constant export.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/sysmacros.h`
- Purpose: Implements `major`, `minor`, `makedev` macro-generation templates for Hurd `dev_t` encoding.
- Important symbols/config: Template macros `__SYSMACROS_DECLARE_*`/`DEFINE_*`; encoding uses 8-bit major + 24-bit minor (`mmmmMMmm` nibble layout).
- Dependencies: Included via `<sys/sysmacros.h>`; depends on `__dev_t`.
- Integration role: Device number decomposition/composition used across filesystem/device APIs.
- Risks: Encoding differs from Linux’s split; copying raw `dev_t` bits across systems can corrupt major/minor.
- Study notes: `minor` preserves discontiguous bitfields (`0xffff00ff` mask), so treat encoding as opaque API.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/timesize.h`
- Purpose: Declares default ABI `time_t` bit width for Hurd build.
- Important symbols/config: `__TIMESIZE __WORDSIZE`.
- Dependencies: `<bits/wordsize.h>`.
- Integration role: Central compile-time switch for time ABI selection in libc headers.
- Risks: On 32-bit targets this implies 32-bit default `time_t` unless alternate ABI is enabled elsewhere.
- Study notes: Tiny but high-impact on Y2038 behavior and struct layout decisions.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/typesizes.h`
- Purpose: Maps internal libc fundamental typedef macros (`__XXX_T_TYPE`) to Hurd ABI base types.
- Important symbols/config: Definitions for dev/inode/off/time/fs counts, syscall word types, `__FD_SETSIZE 256`, `__STATFS_MATCHES_STATFS64 0`.
- Dependencies: Must be included through `<bits/types.h>`/`<sys/types.h>`.
- Integration role: Low-level ABI backbone for all public typedefs and structure layouts.
- Risks: Any change is ABI-critical; `fd_set` size and statfs-type distinction can surprise software assuming Linux defaults.
- Study notes: Explicitly isolates platform variance so `bits/types.h` can stay common across GNU targets.

## `sources/base-system/glibc/sysdeps/mach/hurd/bits/unistd_ext.h`
- Purpose: GNU extension constants for `<unistd.h>` on Hurd.
- Important symbols/config: `CLOSE_RANGE_CLOEXEC (1U << 2)` under `__USE_GNU`.
- Dependencies: Included via `<unistd.h>`.
- Integration role: Adds Hurd-side constant for `close_range` behavior compatible with GNU APIs.
- Risks: Apps may assume full Linux `close_range` flag set; only this extension bit is defined here.
- Study notes: Small extension header pattern mirrors other glibc per-platform `*_ext.h` files.

