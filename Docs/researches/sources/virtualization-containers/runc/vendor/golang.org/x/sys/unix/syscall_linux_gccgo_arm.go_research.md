# Research: sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/syscall_linux_gccgo_arm.go

Source group: `group-037142-aee4572115a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `syscall_freebsd.go`
- **Purpose:** Core FreeBSD syscall wrapper layer for `x/sys/unix`; mixes handwritten wrappers with `//sys` directives for mksyscall codegen.
- **Important symbols/config:** `supportsABI` (`kern.osreldate` cache), `nametomib`, `Uname`, `Accept4`, `Getdirentries` 32/64-bit base handling, `Dup3`, ptrace helpers, large FreeBSD syscall declaration block.
- **Dependencies:** `unsafe`, generated syscall stubs (`accept4`, `sysctl`, `ptrace`, etc.), shared helpers (`anyToSockaddr`, `readInt`, race hooks).
- **Integration role:** Primary FreeBSD implementation consumed by higher-level unix APIs; architecture files provide width-specific helpers used here.
- **Risks:** Heavy `unsafe` and ABI assumptions; subtle 32-bit directory offset truncation path; `anyToSockaddrGOOS` returns `EAFNOSUPPORT` (limited AF_LINK decode here); ptrace buffer-length correctness is critical.
- **Study notes:** Track how `//sys` lines map to generated files; compare `Uname` ENOMEM suppression behavior to libc compatibility.

## `syscall_freebsd_386.go`
- **Purpose:** FreeBSD/386 ABI specialization.
- **Important symbols/config:** 32-bit `Timespec/Timeval`, 32-bit length setters (`Iovec`, `Msghdr`, `Cmsghdr`, `PtraceIoDesc`), 386 `sendfile` argument splitting via `Syscall9`, `PtraceGetFsBase`.
- **Dependencies:** `Syscall9` assembly symbol; constants from core FreeBSD file.
- **Integration role:** Supplies struct-width-correct behavior for generic FreeBSD code.
- **Risks:** Wrong split/packing of 64-bit offset would corrupt sendfile semantics.
- **Study notes:** Compare with amd64/arm variants to understand syscall ABI argument ordering differences.

## `syscall_freebsd_amd64.go`
- **Purpose:** FreeBSD/amd64 ABI specialization.
- **Important symbols/config:** 64-bit struct field setters; amd64 `sendfile` syscall layout; `PtraceGetFsBase`.
- **Dependencies:** `Syscall9`, shared FreeBSD wrappers.
- **Integration role:** Width and calling-convention adapter.
- **Risks:** Struct field width mismatches can break socket control messages.
- **Study notes:** Contrast with 386 to see offset passing simplification on 64-bit.

## `syscall_freebsd_arm.go`
- **Purpose:** FreeBSD/arm ABI specialization.
- **Important symbols/config:** Mixed-width `Timespec/Timeval`, 32-bit length setters, arm-style `sendfile` offset high/low split.
- **Dependencies:** `Syscall9`, shared FreeBSD layer.
- **Integration role:** ARM-specific ABI bridge.
- **Risks:** 64-bit offset splitting bugs; signed/unsigned conversion pitfalls.
- **Study notes:** Same functional surface as other arch files; only ABI differs.

## `syscall_freebsd_arm64.go`
- **Purpose:** FreeBSD/arm64 ABI specialization.
- **Important symbols/config:** 64-bit setters and arm64 `sendfile` signature.
- **Dependencies:** `Syscall9`.
- **Integration role:** Provides correct wire format for generic wrappers.
- **Risks:** Wrong field widths in msghdr/cmsg break ancillary data IO.
- **Study notes:** Mirrors amd64 behavior closely.

## `syscall_freebsd_riscv64.go`
- **Purpose:** FreeBSD/riscv64 ABI specialization.
- **Important symbols/config:** 64-bit width setters and `sendfile` layout.
- **Dependencies:** `Syscall9`.
- **Integration role:** RISC-V ABI support for shared FreeBSD code.
- **Risks:** ABI drift if kernel calling convention changes.
- **Study notes:** Structurally same pattern as arm64/amd64.

## `syscall_hurd.go`
- **Purpose:** GNU Hurd ioctl implementation via cgo.
- **Important symbols/config:** C import of `ioctl`, wrappers `ioctl`/`ioctlPtr`.
- **Dependencies:** cgo (`C.ioctl`), `unsafe`.
- **Integration role:** Minimal syscall surface needed by shared unix APIs on Hurd.
- **Risks:** cgo dependency/perf; errno propagation correctness depends on C binding behavior.
- **Study notes:** Hurd support here is intentionally thin.

## `syscall_hurd_386.go`
- **Purpose:** Hurd/386 constants and terminal structs.
- **Important symbols/config:** `TIOCGETA`, `Winsize`, `Termios`.
- **Dependencies:** none beyond package types.
- **Integration role:** Supplies ioctl/tty struct layout expected by Hurd.
- **Risks:** Layout mismatch would break terminal ioctl interactions.
- **Study notes:** Pure type-definition file.

## `syscall_illumos.go`
- **Purpose:** illumos-only syscalls/wrappers absent from Solaris baseline.
- **Important symbols/config:** vectored I/O helpers (`bytes2iovec`, `Readv/Preadv/Writev/Pwritev`), `accept4` binding to `libsocket.accept4`, `Accept4`.
- **Dependencies:** `unsafe`, shared sockaddr conversion.
- **Integration role:** Extends Solaris-family support for illumos features.
- **Risks:** iovec base pointer handling for empty slices relies on `_zero` sentinel.
- **Study notes:** Good example of OS delta layering over common Solaris code.

## `syscall_linux.go`
- **Purpose:** Main Linux syscall wrapper implementation and compatibility logic.
- **Important symbols/config:** wrappers for file ops, time ops, socket ops, ptrace, keyctl, namespace/mount APIs, rich sockaddr encode/decode (`anyToSockaddr`), race detector hooks, fallback logic (`fchmodat2`, `faccessat2`, `utimensat`/`utimes`), huge `//sys` block.
- **Dependencies:** `unsafe`, `syscall`, `encoding/binary`, `slices`, `strconv`, `time`, architecture-specific helpers (`SetLen`, `seek`, mmap impls), generated stubs.
- **Integration role:** Linux backbone used by runc transitively (mount/ns/pidfd/ioctl/socket/ptrace paths are especially relevant).
- **Risks:** Broad unsafe surface; protocol-dependent sockaddr decoding based on `SO_PROTOCOL`; kernel-version fallback complexity; ptrace alignment logic is subtle; many APIs gated by kernel support (`ENOSYS` handling).
- **Study notes:** Central file to map high-level calls to syscall behavior; track where wrappers emulate libc semantics (not raw kernel semantics).

## `syscall_linux_386.go`
- **Purpose:** Linux/386 syscall and ABI adaptations.
- **Important symbols/config:** legacy syscall numbers (`*_32`, `*_64`), `socketcall` multiplexer wrappers, `mmap2` page-offset conversion, `Getrlimit` fallback through `prlimit`/`getrlimit`, 32-bit length setters, `PtraceRegs` PC helpers.
- **Dependencies:** `unsafe`, assembly hooks (`seek`, `socketcall`).
- **Integration role:** Enables old 32-bit Linux ABI support for common Linux layer.
- **Risks:** `socketcall` indirection and argument packing prone to subtle bugs; offset/page alignment checks critical.
- **Study notes:** Key reference for historical Linux syscall ABI compatibility.

## `syscall_linux_alarm.go`
- **Purpose:** Declares `Alarm` syscall where `SYS_ALARM` exists.
- **Important symbols/config:** build tags enumerate supported Linux arches.
- **Dependencies:** mksyscall-generated stub.
- **Integration role:** Conditional API availability without polluting unsupported arches.
- **Risks:** Build-tag list maintenance.
- **Study notes:** Tiny capability-gating file.

## `syscall_linux_amd64.go`
- **Purpose:** Linux/amd64 syscall declarations + amd64-specific glue.
- **Important symbols/config:** direct syscall mappings, `Select` via `pselect6`, `Stat` via `Fstatat` (Android seccomp note), `KexecFileLoad` cmdline-length fix, 64-bit setters, fast `Gettimeofday` via assembly hook.
- **Dependencies:** `unsafe`, `gettimeofday` assembly in companion file.
- **Integration role:** Arch implementation used by main Linux wrappers.
- **Risks:** mismatch between declared syscall IDs and kernel ABI; cmdline length off-by-one avoided explicitly.
- **Study notes:** Clean example of per-arch syscall declaration style.

## `syscall_linux_amd64_gc.go`
- **Purpose:** Declares `gettimeofday` noescape assembly symbol for amd64+gc.
- **Important symbols/config:** `gettimeofday(tv *Timeval) syscall.Errno`.
- **Dependencies:** runtime/asm implementation.
- **Integration role:** performance path for time retrieval.
- **Risks:** ABI mismatch between Go declaration and asm symbol.
- **Study notes:** Bridge file only.

## `syscall_linux_arm.go`
- **Purpose:** Linux/arm ABI and syscall specialization.
- **Important symbols/config:** 32-bit time structs, 64-bit syscall aliases (`*_64`, `*_32`), `Fadvise` via `SYS_ARM_FADVISE64_64`, `SyncFileRange` argument-order shim (`armSyncFileRange`), `mmap2`, `Getrlimit` fallback, PC helpers.
- **Dependencies:** `unsafe`, common Linux wrappers.
- **Integration role:** ARM support preserving common API behavior.
- **Risks:** argument order shims (`SyncFileRange`, `Fadvise`) easy to regress.
- **Study notes:** Compare with ppc version for similar argument-reordering patterns.

## `syscall_linux_arm64.go`
- **Purpose:** Linux/arm64 syscall bindings and small behavior shims.
- **Important symbols/config:** `Stat/Lstat/Lchown` wrappers via `Fstatat/Fchownat`, `Ustat` returns `ENOSYS`, utime compatibility via `utimensat`, `Pause` emulated via `ppoll`, `Getrlimit` prefers `prlimit`.
- **Dependencies:** `unsafe`.
- **Integration role:** arm64 target support for generic Linux code.
- **Risks:** emulation wrappers must preserve expected semantics (`Pause`, utimes).
- **Study notes:** Shows modern-arch trend toward `Fstatat`/`utimensat` unification.

## `syscall_linux_gc.go`
- **Purpose:** Declares syscall variants without errno handling for gc builds.
- **Important symbols/config:** `SyscallNoError`, `RawSyscallNoError`.
- **Dependencies:** assembly/runtime symbols.
- **Integration role:** micro-optimization hooks for known non-failing syscalls.
- **Risks:** misuse on failing syscalls would drop error handling.
- **Study notes:** low-level perf primitive.

## `syscall_linux_gc_386.go`
- **Purpose:** gc+linux+386 assembly symbol declarations.
- **Important symbols/config:** `seek`, `socketcall`, `rawsocketcall`.
- **Dependencies:** assembly implementations.
- **Integration role:** backing for 386 wrappers in `syscall_linux_386.go`.
- **Risks:** calling-convention mismatch would break many socket ops.
- **Study notes:** pure declarations; behavior lives in asm.

## `syscall_linux_gc_arm.go`
- **Purpose:** gc+linux+arm assembly declaration for `seek`.
- **Important symbols/config:** `seek(fd, offset, whence)`.
- **Dependencies:** assembly impl.
- **Integration role:** used by arm `Seek` wrapper.
- **Risks:** incorrect 64-bit offset handling on 32-bit arch.
- **Study notes:** minimal bridge.

## `syscall_linux_gccgo_386.go`
- **Purpose:** gccgo fallback implementations for linux/386 low-level helpers.
- **Important symbols/config:** Go implementations of `seek`, `socketcall`, `rawsocketcall` using `Syscall/Syscall6`.
- **Dependencies:** `syscall`, `unsafe`.
- **Integration role:** replaces gc assembly path when using gccgo.
- **Risks:** manual argument packing; relies on `SYS_SOCKETCALL` ABI.
- **Study notes:** helpful for understanding the assembly equivalents.

## `syscall_linux_gccgo_arm.go`
- **Purpose:** gccgo fallback for linux/arm `seek`.
- **Important symbols/config:** `_LLSEEK` split high/low offset logic.
- **Dependencies:** `syscall`, `unsafe`.
- **Integration role:** gccgo compatibility.
- **Risks:** endian/word-split correctness.
- **Study notes:** single-function portability shim.

## `syscall_linux_loong64.go`
- **Purpose:** Linux/loong64 bindings plus stat compatibility via `statx`.
- **Important symbols/config:** `Fstatat` implemented through `Statx` + field mapping, `Ustat` -> `ENOSYS`, utime wrappers via `utimensat`, `Pause` via `ppoll`, `Renameat` via `Renameat2`, 64-bit setters.
- **Dependencies:** `unsafe`, generic Linux helpers/constants.
- **Integration role:** enables newer LoongArch support with modern syscall usage.
- **Risks:** manual `Statx_t -> Stat_t` mapping correctness (dev/inode/time/size fields).
- **Study notes:** notable deviation: does not use direct `fstatat` syscall path.

## `syscall_linux_mips64x.go`
- **Purpose:** Linux mips64/mips64le syscall declarations and stat translation.
- **Important symbols/config:** custom internal `stat_t` + `fillStat_t`, many syscall mappings, `Ioperm/Iopl` return `ENOSYS`, 64-bit setters.
- **Dependencies:** shared constants/types.
- **Integration role:** handles mips64 struct-layout incompatibility explicitly.
- **Risks:** translation layer drift if kernel struct changes.
- **Study notes:** good case study of ABI-struct adaptation.

## `syscall_linux_mipsx.go`
- **Purpose:** Linux mips/mipsle (32-bit) syscall/ABI support.
- **Important symbols/config:** `Syscall9` declaration, 64-bit syscall variants (`*_64`), custom `Seek` using `_LLSEEK`, `mmap2` page conversion, `Getrlimit` fallback, 32-bit length setters.
- **Dependencies:** `syscall`, `unsafe`.
- **Integration role:** bridges older 32-bit MIPS syscall ABI.
- **Risks:** multiple manual split/pack paths (offsets, lengths).
- **Study notes:** mirrors patterns from 386/arm with MIPS-specific syscall IDs.

## `syscall_linux_ppc.go`
- **Purpose:** Linux/ppc (32-bit) specialization.
- **Important symbols/config:** 64-bit alias syscalls (`*_64`), custom `Fadvise`/`seek`, `syncFileRange2` argument-order shim, `mmap2`, `Getrlimit` fallback, 32-bit setters, PC helper.
- **Dependencies:** `syscall`, `unsafe`.
- **Integration role:** supports 32-bit PowerPC ABI quirks.
- **Risks:** argument order and high/low splitting mistakes.
- **Study notes:** similar to arm for syscall-order adaptation.

## `syscall_linux_ppc64x.go`
- **Purpose:** Linux ppc64/ppc64le syscall bindings.
- **Important symbols/config:** mostly direct mappings; `syncFileRange2` shim; 64-bit setters; `Getrlimit` uses `SYS_UGETRLIMIT`.
- **Dependencies:** generic Linux layer.
- **Integration role:** 64-bit PowerPC backend.
- **Risks:** legacy `UGETRLIMIT` compatibility assumptions.
- **Study notes:** comparatively straightforward vs 32-bit ppc.

## `syscall_linux_riscv64.go`
- **Purpose:** Linux/riscv64 syscall specialization plus RISC-V probe API.
- **Important symbols/config:** `RISCVHWProbe` wrapper, `Pause` via `ppoll`, `Renameat` via `Renameat2`, utime wrappers via `utimensat`, `Ustat` `ENOSYS`, 64-bit setters.
- **Dependencies:** `unsafe`, generated `riscvHWProbe` syscall.
- **Integration role:** modern riscv64 Linux support with hwcap probing.
- **Risks:** probe struct size/pointer correctness.
- **Study notes:** includes arch-specific capability API not present elsewhere.

## `syscall_linux_s390x.go`
- **Purpose:** Linux/s390x syscall bindings with special mmap/socketcall behavior.
- **Important symbols/config:** `mmap` via argument struct to `SYS_MMAP`; `socketcall`-based wrappers for socket APIs; `Ioperm/Iopl` `ENOSYS`; 64-bit setters.
- **Dependencies:** `unsafe`, `Syscall/RawSyscall`.
- **Integration role:** handles s390x unique syscall ABI paths.
- **Risks:** manual socketcall arg arrays and mmap arg struct packing.
- **Study notes:** one of the most ABI-specialized arch files.

## `syscall_linux_sparc64.go`
- **Purpose:** Linux/sparc64 syscall bindings.
- **Important symbols/config:** direct mappings, `Ioperm/Iopl` unsupported (`ENOSYS`), 64-bit setters, sparc PC helper.
- **Dependencies:** generic Linux wrappers.
- **Integration role:** sparc64 backend.
- **Risks:** fewer custom guards; relies on syscall table stability.
- **Study notes:** mostly declarative.

## `syscall_netbsd.go`
- **Purpose:** Core NetBSD syscall wrappers and helpers.
- **Important symbols/config:** `nametomib` via dynamic `sysctlNodes` traversal, `SysctlUvmexp`, `Pipe2`, `Getdirentries` emulation using `Seek`, `Uname`, `Getvfsstat`, large `//sys` block.
- **Dependencies:** `syscall`, `unsafe`, generated stubs.
- **Integration role:** primary NetBSD implementation layer.
- **Risks:** dynamic sysctl name-to-MIB resolution can fail on unexpected node naming; `sendfile` TODO returns `ENOSYS`.
- **Study notes:** contrast with OpenBSD’s table-based `nametomib`.

## `syscall_netbsd_386.go`
- **Purpose:** NetBSD/386 ABI type-width and kevent field mapping.
- **Important symbols/config:** 32-bit length setters; `SetKevent` uses 32-bit fields.
- **Dependencies:** shared NetBSD file.
- **Integration role:** arch adapter.
- **Risks:** field width mismatch in kevent/iovec headers.
- **Study notes:** identical pattern repeated across NetBSD arch files.

## `syscall_netbsd_amd64.go`
- **Purpose:** NetBSD/amd64 ABI mapping.
- **Important symbols/config:** 64-bit ident/len where needed; 32-bit `Timeval.Usec`.
- **Dependencies:** shared NetBSD layer.
- **Integration role:** amd64 adapter.
- **Risks:** subtle mixed-width struct fields.
- **Study notes:** small but essential for ABI correctness.

## `syscall_netbsd_arm.go`
- **Purpose:** NetBSD/arm ABI mapping.
- **Important symbols/config:** 32-bit timespec nsec/usec, 32-bit len setters.
- **Dependencies:** shared NetBSD layer.
- **Integration role:** arm adapter.
- **Risks:** width conversion truncation if callers pass oversized ints.
- **Study notes:** same architecture template pattern.

## `syscall_netbsd_arm64.go`
- **Purpose:** NetBSD/arm64 ABI mapping.
- **Important symbols/config:** 64-bit ident/len for iovec, mixed-width msghdr/cmsg.
- **Dependencies:** shared NetBSD layer.
- **Integration role:** arm64 adapter.
- **Risks:** inconsistent field widths across structures.
- **Study notes:** consistent with NetBSD amd64 style.

## `syscall_openbsd.go`
- **Purpose:** Core OpenBSD syscall wrappers/utilities.
- **Important symbols/config:** `nametomib` via sorted table lookup, `Pipe2`, `Getdirentries` emulation, `Sendfile` currently `ENOSYS`, `FcntlInt/FcntlFlock`, `Ppoll`, `Uname`, large syscall declaration block.
- **Dependencies:** `sort`, `syscall`, `unsafe`, generated stubs.
- **Integration role:** base OpenBSD API implementation.
- **Risks:** `sendfile` unimplemented; fd/path offset truncation logic mirrors BSD caveats.
- **Study notes:** `sysctlMib` static mapping is key dependency for `nametomib`.

## `syscall_openbsd_386.go`
- **Purpose:** OpenBSD/386 ABI mappings.
- **Important symbols/config:** 32-bit setters, `SetKevent`, `SYS___SYSCTL` alias to `SYS_SYSCTL`.
- **Dependencies:** core OpenBSD layer.
- **Integration role:** 386 compatibility and syscall-name normalization.
- **Risks:** syscall alias correctness across OpenBSD versions.
- **Study notes:** alias pattern repeated on other OpenBSD arch files.

## `syscall_openbsd_amd64.go`
- **Purpose:** OpenBSD/amd64 ABI mappings and syscall alias.
- **Important symbols/config:** 64-bit setters as appropriate, `SYS___SYSCTL = SYS_SYSCTL`.
- **Dependencies:** core OpenBSD.
- **Integration role:** amd64 adapter.
- **Risks:** mixed-width msghdr fields must stay aligned with kernel ABI.
- **Study notes:** concise ABI glue.

## `syscall_openbsd_arm.go`
- **Purpose:** OpenBSD/arm ABI mapping and syscall alias.
- **Important symbols/config:** 32-bit setters; `SYS___SYSCTL` alias.
- **Dependencies:** core OpenBSD layer.
- **Integration role:** arm adapter.
- **Risks:** width truncation.
- **Study notes:** follows same per-arch skeleton.

## `syscall_openbsd_arm64.go`
- **Purpose:** OpenBSD/arm64 ABI mapping and syscall alias.
- **Important symbols/config:** 64-bit id/len setters; `SYS___SYSCTL` alias.
- **Dependencies:** core OpenBSD.
- **Integration role:** arm64 adapter.
- **Risks:** no runtime checks; relies on compile-time layout correctness.
- **Study notes:** comment typo mentions amd64 in file note but behavior is arm64-targeted.

## `syscall_openbsd_libc.go`
- **Purpose:** OpenBSD runtime/libc syscall bridge using `go:linkname`.
- **Important symbols/config:** linked symbols `syscall.syscall{,6,10}`, raw variants, helper `syscall_syscall9`.
- **Dependencies:** runtime + `syscall` internals via linkname.
- **Integration role:** central low-level mechanism used by OpenBSD wrappers.
- **Risks:** fragile dependency on internal symbol names/signatures.
- **Study notes:** critical file for understanding OpenBSD call plumbing in Go runtime context.

## `syscall_openbsd_mips64.go`
- **Purpose:** OpenBSD/mips64 ABI mapping and sysctl alias.
- **Important symbols/config:** 64-bit setters, `SYS___SYSCTL` alias.
- **Dependencies:** core OpenBSD layer.
- **Integration role:** mips64 adapter.
- **Risks:** missing build tag in snippet implies inclusion rules rely on filename/build system elsewhere.
- **Study notes:** functionally same as other 64-bit OpenBSD arch files.

## `syscall_openbsd_ppc64.go`
- **Purpose:** OpenBSD/ppc64 ABI mapping and sysctl alias.
- **Important symbols/config:** 64-bit setters, `SYS___SYSCTL` alias.
- **Dependencies:** core OpenBSD.
- **Integration role:** ppc64 adapter.
- **Risks:** low-level struct-field ABI correctness.
- **Study notes:** standard arch glue.

## `syscall_openbsd_riscv64.go`
- **Purpose:** OpenBSD/riscv64 ABI mapping and sysctl alias.
- **Important symbols/config:** 64-bit setters, `SYS___SYSCTL` alias.
- **Dependencies:** core OpenBSD.
- **Integration role:** riscv64 adapter.
- **Risks:** same ABI/layout sensitivity as peer files.
- **Study notes:** minimal specialization.

## `syscall_solaris.go`
- **Purpose:** Core Solaris syscall layer with substantial wrappers and Solaris-specific facilities.
- **Important symbols/config:** `sysvicall6/rawSysvicall6` plumbing, socket sockaddr conversions, `Accept`/`recvmsgRaw`/`sendmsgN`, `Getgroups/Setgroups`, `WaitStatus`, `EventPort` abstraction (associate/dissociate/get), `ioctl` helpers, Ucred wrappers with finalizers, large syscall declarations.
- **Dependencies:** `fmt`, `os`, `runtime`, `sync`, `syscall`, `unsafe`, libc symbols (`libsocket`, `libsendfile`), runtime syscall trampolines.
- **Integration role:** full Solaris backend plus high-level helpers (event ports, credentials) beyond bare syscalls.
- **Risks:** complex concurrency/lifetime handling (`EventPort` cookie maps, finalizers), heavy unsafe pointer use, libc symbol ABI coupling.
- **Study notes:** highest conceptual density in this group; study `EventPort` cookie lifecycle and `runtime.KeepAlive` usage carefully.

## `syscall_solaris_amd64.go`
- **Purpose:** Solaris/amd64 ABI field-width helpers.
- **Important symbols/config:** 64-bit `Iovec.Len`, 32-bit `Msghdr.Iovlen`/`Cmsghdr.Len`, time constructors.
- **Dependencies:** core Solaris layer.
- **Integration role:** arch-correct struct packing.
- **Risks:** incorrect msghdr/cmsg widths would corrupt message-based socket IO.
- **Study notes:** tiny but required by many Solaris wrappers.

