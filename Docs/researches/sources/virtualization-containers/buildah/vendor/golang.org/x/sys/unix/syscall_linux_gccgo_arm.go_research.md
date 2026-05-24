# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_gccgo_arm.go

Source group: `group-028107-39ebaf3e7601`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_freebsd.go`
- Purpose: FreeBSD-wide syscall wrappers plus higher-level helpers around generated `//sys` stubs.
- Important symbols/config: `supportsABI` (`kern.osreldate` cache), `nametomib`, `Uname`, `Accept4`, `Getdirentries` 32/64-bit handling, ptrace helpers, `Dup3`, large `//sys` export surface.
- Dependencies: `Syscall`, `sysctl`, `accept4`, `fcntl`, `getdirentries`, unsafe struct offsets/sizes, race detector hooks (`raceenabled`).
- Integration role: Core FreeBSD implementation file used by the rest of `unix` package APIs (filesystem, sockets, process control, ptrace).
- Risks: heavy `unsafe` use, ABI/struct-size sensitivity, subtle ENOSYS/ENOMEM compatibility paths, panic if sockaddr len exceeds `SizeofSockaddrAny`.
- Study notes: Track which APIs are wrappers vs direct stubs; ptrace and dirent paths are key correctness hotspots.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_freebsd_386.go`
- Purpose: FreeBSD 386 ABI adaptations.
- Important symbols/config: 32-bit `setTimespec`/`setTimeval`, `SetLen` methods on wire structs, `sendfile` via `Syscall9` with split 64-bit offset, `PtraceGetFsBase`.
- Dependencies: `Syscall9`, FreeBSD syscall numbers/layout.
- Integration role: Supplies 32-bit field widths and syscall argument packing used by common FreeBSD logic.
- Risks: incorrect offset splitting or length truncation on 32-bit.
- Study notes: Compare with amd64/arm variants to understand per-arch call ABI.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_freebsd_amd64.go`
- Purpose: FreeBSD amd64 ABI adaptations.
- Important symbols/config: 64-bit `Iovec.Len`/`PtraceIoDesc.Len`, `sendfile` arg order, `PtraceGetFsBase`.
- Dependencies: `Syscall9`, amd64 syscall ABI.
- Integration role: Binds generic FreeBSD wrappers to amd64 struct layouts.
- Risks: mismatch between generated struct definitions and manual `SetLen` methods.
- Study notes: Baseline 64-bit FreeBSD variant to contrast with 32-bit files.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_freebsd_arm.go`
- Purpose: FreeBSD ARM ABI adaptations.
- Important symbols/config: mixed-width time fields (`Nsec`/`Usec` int32), 32-bit iovec/msghdr lengths, `sendfile` with split offset.
- Dependencies: `Syscall9`, ARM syscall ABI.
- Integration role: Enables common FreeBSD code on 32-bit ARM.
- Risks: signed/unsigned truncation and width mismatches.
- Study notes: Similar to 386 with ARM-specific type widths.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_freebsd_arm64.go`
- Purpose: FreeBSD ARM64 ABI adaptations.
- Important symbols/config: 64-bit struct lengths, `sendfile` calling convention.
- Dependencies: `Syscall9`, ARM64 syscall ABI.
- Integration role: Arch glue for shared FreeBSD syscall helpers.
- Risks: argument position bugs in manual syscall wrappers.
- Study notes: Mirrors amd64 shape closely.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_freebsd_riscv64.go`
- Purpose: FreeBSD riscv64 ABI adaptations.
- Important symbols/config: 64-bit setters for iovec/msghdr/ptrace-io, `sendfile` wrapper.
- Dependencies: `Syscall9`.
- Integration role: riscv64 backend for generic FreeBSD logic.
- Risks: new-arch drift if syscall conventions change.
- Study notes: Nearly identical to other 64-bit FreeBSD arch files.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_hurd.go`
- Purpose: Hurd-specific `ioctl` bridge through cgo.
- Important symbols/config: C import of `ioctl`, Go wrappers `ioctl`/`ioctlPtr` mapping `-1` + `errno`.
- Dependencies: cgo/libc.
- Integration role: Provides `ioctl` primitives expected by shared helpers.
- Risks: cgo dependency/runtime overhead; pointer/int conversions across C boundary.
- Study notes: Minimal implementation surface; everything else relies on common code.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_hurd_386.go`
- Purpose: Hurd 386 constants/terminal structs.
- Important symbols/config: `TIOCGETA`, `Winsize`, `Termios`.
- Dependencies: Hurd ioctl ABI.
- Integration role: Type definitions used by ioctl helpers and terminal APIs.
- Risks: struct layout must match kernel expectations exactly.
- Study notes: Pure data-definition file.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_illumos.go`
- Purpose: illumos-only syscalls absent on Solaris and vector I/O helpers.
- Important symbols/config: `bytes2iovec`, `Readv/Preadv/Writev/Pwritev`, `Accept4` via `libsocket.accept4`.
- Dependencies: illumos libc symbols, unsafe pointer setup.
- Integration role: Extends Solaris-family support with illumos-specific functionality.
- Risks: empty-buffer handling and sockaddr conversion correctness.
- Study notes: Small, focused delta against Solaris base.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux.go`
- Purpose: Main Linux syscall layer with high-level wrappers, socket address codecs, ptrace utilities, modern kernel feature wrappers.
- Important symbols/config: path wrappers (`Openat`, `Linkat`, etc.), `anyToSockaddr` huge family switch, `Faccessat` emulation, `WaitStatus`, keyctl suite, `MountSetattr`, `NameToHandleAt`, pidfd/sysvshm/timer/sched wrappers, iovec helpers with race hooks.
- Dependencies: generated `//sys` stubs, `unsafe`, `syscall`, `time`, `slices`, architecture-specific helpers (`setTimespec`, `seek`, `sendfile`).
- Integration role: Central Linux implementation consumed by higher-level callers in Buildah and other vendored code.
- Risks: very high complexity; protocol-specific sockaddr parsing, pointer arithmetic, fallback paths (ENOSYS/EPERM), CAP checks in `Faccessat`, ptrace alignment logic.
- Study notes: Treat as primary Linux behavior source; arch files mostly provide ABI glue for this file.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_386.go`
- Purpose: Linux 386 syscall bindings and 32-bit compatibility shims.
- Important symbols/config: `socketcall`-based networking, `mmap2` paging check, legacy `*32` uid/gid syscalls, `Getrlimit` fallback conversion, arch `SetLen` methods.
- Dependencies: assembly helpers `seek/socketcall/rawsocketcall`, `SYS_*64` variants.
- Integration role: Implements 386-specific low-level calls used by generic Linux code.
- Risks: socketcall argument packing, 64-bit offset splitting, conversion of infinity limits.
- Study notes: Critical for understanding legacy kernel ABI handling.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_alarm.go`
- Purpose: Exposes `Alarm` only on Linux arches that provide `SYS_ALARM`.
- Important symbols/config: build tag excludes arm/riscv; single `//sys Alarm`.
- Dependencies: generated syscall stub.
- Integration role: conditional API availability by GOARCH.
- Risks: feature skew across architectures.
- Study notes: Build-tag driven capability gating example.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_amd64.go`
- Purpose: Linux amd64 syscall bindings and amd64-specific helpers.
- Important symbols/config: direct `//sys` bindings, `Select` via `pselect6`, `Stat` via `Fstatat`, `Gettimeofday` via asm `gettimeofday`, `KexecFileLoad` null-terminated-length fix, arch `SetLen`.
- Dependencies: amd64 stubs, `gettimeofday` asm symbol.
- Integration role: primary amd64 backend for generic Linux logic.
- Risks: length accounting for kernel strings, timeval/timespec conversions.
- Study notes: Common production path; compare with arm64 for portable behavior.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_amd64_gc.go`
- Purpose: Declares GC-toolchain amd64 `gettimeofday` assembly entrypoint.
- Important symbols/config: `//go:noescape func gettimeofday`.
- Dependencies: assembly/runtime symbol.
- Integration role: enables fast `Gettimeofday` in amd64 file.
- Risks: ABI mismatch between Go decl and asm implementation.
- Study notes: Pure declaration shim.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_arm.go`
- Purpose: Linux arm syscall bindings with 32-bit syscall quirks.
- Important symbols/config: `seek` wrapper, `Fadvise` via `SYS_ARM_FADVISE64_64`, `SyncFileRange` argument reorder, `mmap2` alignment, 32-bit uid/gid/stat syscalls, `Getrlimit` fallback.
- Dependencies: ARM syscall numbering/order, unsafe direct `Syscall`.
- Integration role: ARM backend for shared Linux wrappers.
- Risks: argument order bugs for ARM-only syscalls; truncation on 32-bit fields.
- Study notes: Good example of arch-specific syscall semantic differences.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_arm64.go`
- Purpose: Linux arm64 bindings and arm64 adaptations.
- Important symbols/config: `EpollWait` mapped to `SYS_EPOLL_PWAIT`, `Pause` emulated via `ppoll`, `Ustat` returns `ENOSYS`, `futimesat/utimes` translated to `utimensat`, `Getrlimit` prefers `Prlimit`, `SYS_FSTATAT` alias.
- Dependencies: arm64 syscall set and generic Linux wrappers.
- Integration role: modern 64-bit ARM implementation.
- Risks: behavior divergence from older arches (emulated `Pause`, ENOSYS stubs).
- Study notes: Demonstrates “prefer newer syscall + fallback” pattern.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_gc.go`
- Purpose: Declares no-error syscall intrinsics for GC builds.
- Important symbols/config: `SyscallNoError`, `RawSyscallNoError`.
- Dependencies: runtime/assembly implementations.
- Integration role: optional fast path for non-failing syscalls in linux code.
- Risks: misuse on failing syscalls would drop errno handling.
- Study notes: API contract is semantic, not type-enforced.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_gc_386.go`
- Purpose: GC 386 declarations for assembly helpers.
- Important symbols/config: `seek`, `socketcall`, `rawsocketcall`.
- Dependencies: arch assembly files.
- Integration role: consumed by linux_386 wrappers.
- Risks: calling convention mismatch would break many network/file calls.
- Study notes: foundational for 386 backend correctness.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_gc_arm.go`
- Purpose: GC ARM declaration for assembly `seek`.
- Important symbols/config: `seek(fd, offset, whence)`.
- Dependencies: ARM asm implementation.
- Integration role: used by linux_arm `Seek`.
- Risks: incorrect asm signature breaks `Seek`.
- Study notes: tiny but critical shim.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_gccgo_386.go`
- Purpose: gccgo fallback implementations for 386 helper syscalls.
- Important symbols/config: Go implementations of `seek`, `socketcall`, `rawsocketcall` via `Syscall/Syscall6`.
- Dependencies: gccgo toolchain path, `unsafe` argument arrays.
- Integration role: replaces gc assembly helpers when using gccgo.
- Risks: pointer packing must match kernel expectations exactly.
- Study notes: useful reference for what assembly helpers do.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_gccgo_arm.go`
- Purpose: gccgo ARM fallback for `seek`.
- Important symbols/config: `_LLSEEK` split high/low offsets.
- Dependencies: `Syscall6`, unsafe pointer to out param.
- Integration role: gccgo compatibility for ARM.
- Risks: 64-bit offset splitting errors.
- Study notes: mirrors 386 approach minus socketcall wrappers.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_loong64.go`
- Purpose: Linux loong64 backend.
- Important symbols/config: `Fstatat` built via `Statx` translation (`timespecFromStatxTimestamp`), `Pause` via `ppoll`, `Renameat` via `Renameat2`, `Ustat` ENOSYS, `SYS_FSTATAT` alias.
- Dependencies: statx availability and generic Linux helpers.
- Integration role: new-arch implementation with modern syscall usage.
- Risks: statx-to-stat field mapping correctness; kernel feature assumptions.
- Study notes: best example of replacing legacy `stat` with `statx`.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_mips64x.go`
- Purpose: Linux mips64/mips64le backend.
- Important symbols/config: custom internal `stat_t` + `fillStat_t`, no-op `Ioperm/Iopl` (ENOSYS), arch `SetLen` methods.
- Dependencies: mips64 syscall struct layouts.
- Integration role: adapts kernel stat ABI into package `Stat_t`.
- Risks: manual struct mapping drift with kernel ABI.
- Study notes: `fillStat_t` is key translation point.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_mipsx.go`
- Purpose: Linux 32-bit mips/mipsle backend.
- Important symbols/config: `Syscall9` decl, `_LLSEEK` `Seek`, `mmap2` page checks, rlimit32 conversion fallback, 32-bit `SetLen` methods.
- Dependencies: mips syscall conventions and split-offset syscalls.
- Integration role: low-level ABI glue for generic Linux features.
- Risks: 64-bit value splitting and sign/width conversions.
- Study notes: close analogue of linux_386 with mips-specific syscall IDs.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_ppc.go`
- Purpose: Linux ppc (32-bit) backend.
- Important symbols/config: `Fadvise` via `SYS_FADVISE64_64`, local `seek` helper, `mmap2` conversion, `Getrlimit` fallback via `UGETRLIMIT`, `SyncFileRange` argument reorder through `syncFileRange2`.
- Dependencies: ppc syscall argument ordering.
- Integration role: bridges 32-bit PPC quirks to common Linux APIs.
- Risks: argument order mistakes for reordered syscalls.
- Study notes: another case where syscall name is same but ABI order differs.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_ppc64x.go`
- Purpose: Linux ppc64/ppc64le backend.
- Important symbols/config: direct 64-bit bindings, `SyncFileRange` via `syncFileRange2`, arch length setters.
- Dependencies: ppc64 syscall table/ABI.
- Integration role: 64-bit PPC implementation.
- Risks: less translation logic, but still sensitive to struct width definitions.
- Study notes: simpler than 32-bit PPC due to fewer compatibility shims.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_riscv64.go`
- Purpose: Linux riscv64 backend plus riscv-specific probe syscall.
- Important symbols/config: `Pause` via `ppoll`, `Renameat` via `Renameat2`, `Ustat` ENOSYS, `RISCVHWProbe` wrapper over `riscvHWProbe`, `SYS_FSTATAT` alias.
- Dependencies: riscv syscall set, unsafe sizing of `CPUSet`.
- Integration role: riscv64 support plus hardware capability probing API.
- Risks: probe struct size/cpuset pointer correctness.
- Study notes: includes unique arch feature API beyond standard syscall set.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_s390x.go`
- Purpose: Linux s390x backend with special mmap/socketcall mechanics.
- Important symbols/config: old `mmap` interface using argument struct, socket ops through `SYS_SOCKETCALL` with `net*` op codes, ENOSYS for `Ioperm/Iopl`.
- Dependencies: s390x-specific kernel ABI idiosyncrasies.
- Integration role: substitutes many generic socket/syscall primitives for s390x.
- Risks: manual arg-array packing for every socket op; high breakage impact if wrong.
- Study notes: architecture with most custom low-level call plumbing.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_linux_sparc64.go`
- Purpose: Linux sparc64 backend.
- Important symbols/config: direct 64-bit bindings, ENOSYS for `Ioperm/Iopl`, sparc64 `PtraceRegs.PC` mapping (`Tpc`), arch setters.
- Dependencies: sparc64 syscall/struct definitions.
- Integration role: sparc64 implementation for shared Linux wrappers.
- Risks: fewer wrappers but sensitive register-field mappings.
- Study notes: mostly straightforward arch adaptation file.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_netbsd.go`
- Purpose: NetBSD-wide syscall wrappers and sysctl/MIB resolution logic.
- Important symbols/config: `sysctlNodes`, dynamic `nametomib`, `Getdirentries` via `Getdents+Seek`, `Uname`, `SysctlUvmexp`, `sendfile` stub `ENOSYS`.
- Dependencies: `sysctl`, `Syscall9`, generated stubs, unsafe struct offsets.
- Integration role: base NetBSD behavior with exported `//sys` list.
- Risks: dynamic sysctl name resolution failures, placeholder `sendfile` unimplemented.
- Study notes: compare with OpenBSD/FreeBSD for sysctl strategy differences.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_netbsd_386.go`
- Purpose: NetBSD 386 type-width adapters.
- Important symbols/config: `setTimespec`, `setTimeval`, `SetKevent`, and len setters (mostly 32-bit).
- Dependencies: 386 NetBSD ABI.
- Integration role: ensures common NetBSD wrappers serialize kernel structs correctly.
- Risks: truncation if lengths exceed 32-bit.
- Study notes: pure ABI field-width file.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_netbsd_amd64.go`
- Purpose: NetBSD amd64 adapters.
- Important symbols/config: 64-bit `Kevent.Ident`/`Iovec.Len`, 32-bit control lengths.
- Dependencies: amd64 NetBSD ABI.
- Integration role: arch-specific struct packing.
- Risks: mixed-size fields can be easy to misread.
- Study notes: similar pattern repeated across NetBSD arch files.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_netbsd_arm.go`
- Purpose: NetBSD ARM adapters.
- Important symbols/config: 32-bit `Kevent.Ident` and lengths; int32 usec/nsec.
- Dependencies: ARM NetBSD ABI.
- Integration role: type width bridge.
- Risks: overflow/truncation on large buffers.
- Study notes: same role as 386 variant.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_netbsd_arm64.go`
- Purpose: NetBSD ARM64 adapters.
- Important symbols/config: 64-bit `Ident`/`Iovec.Len`; 32-bit msghdr control fields.
- Dependencies: ARM64 NetBSD ABI.
- Integration role: arch ABI correctness for NetBSD base file.
- Risks: mixed-width field assumptions.
- Study notes: follows amd64 pattern.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_openbsd.go`
- Purpose: OpenBSD-wide syscall wrappers plus policy helpers.
- Important symbols/config: table-driven `nametomib` using `sysctlMib`, `Ppoll`, `FcntlInt/FcntlFlock`, `Getresuid/Getresgid`, `sendfile` stub `ENOSYS`, extensive `//sys` exports including `pledge/unveil`.
- Dependencies: generated stubs, `sort`, `unsafe`, OpenBSD constants/tables from sibling files.
- Integration role: base OpenBSD backend for filesystem/process/socket APIs.
- Risks: unsupported `sendfile`, reliance on external `sysctlMib` table correctness.
- Study notes: include security model APIs (`pledge`, `unveil`) in platform capability map.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_openbsd_386.go`
- Purpose: OpenBSD 386 adapters.
- Important symbols/config: 32-bit `SetLen` methods, `SetKevent`, `SYS___SYSCTL = SYS_SYSCTL` compatibility alias.
- Dependencies: openbsd/386 syscall naming differences.
- Integration role: ABI + syscall constant compatibility.
- Risks: wrong sysctl syscall constant would break common BSD code.
- Study notes: alias explains cross-BSD shared code expectation.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_openbsd_amd64.go`
- Purpose: OpenBSD amd64 adapters.
- Important symbols/config: 64-bit `Iovec.Len`, `SYS___SYSCTL` alias.
- Dependencies: amd64 ABI, openbsd syscall naming.
- Integration role: same as 386 but 64-bit widths.
- Risks: minimal; mostly struct-size correctness.
- Study notes: keep eye on msghdr fields still 32-bit here.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_openbsd_arm.go`
- Purpose: OpenBSD ARM adapters.
- Important symbols/config: 32-bit lengths, `SYS___SYSCTL` alias.
- Dependencies: ARM ABI.
- Integration role: arch-specific packing and sysctl syscall compatibility.
- Risks: truncation on large lengths.
- Study notes: identical role to other 32-bit OpenBSD variants.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_openbsd_arm64.go`
- Purpose: OpenBSD ARM64 adapters.
- Important symbols/config: 64-bit `Iovec.Len`, `SYS___SYSCTL` alias.
- Dependencies: ARM64 ABI.
- Integration role: arch glue for openbsd base file.
- Risks: field-width mismatch if copied from 32-bit variants by mistake.
- Study notes: comments mention amd64 but applies to arm64 too.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_openbsd_libc.go`
- Purpose: OpenBSD syscall trampoline declarations linked to `syscall` runtime internals.
- Important symbols/config: `go:linkname` bindings for `syscall.syscall*`; helper `syscall_syscall9` implemented via `syscall10`.
- Dependencies: runtime/syscall internals on OpenBSD.
- Integration role: plumbing layer used by syscall wrappers needing libc/rtsyscall entrypoints.
- Risks: tight coupling to runtime symbol names/signatures.
- Study notes: key file for understanding OpenBSD call path differences from Linux/BSD direct stubs.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_openbsd_mips64.go`
- Purpose: OpenBSD mips64 adapters.
- Important symbols/config: 64-bit setters plus `SYS___SYSCTL` alias.
- Dependencies: mips64 OpenBSD ABI.
- Integration role: struct-size compatibility for openbsd shared code.
- Risks: build-tag absent in snippet; correctness depends on file selection elsewhere.
- Study notes: mechanically similar to other 64-bit OpenBSD arch files.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_openbsd_ppc64.go`
- Purpose: OpenBSD ppc64 adapters.
- Important symbols/config: 64-bit setters, `SYS___SYSCTL` alias.
- Dependencies: ppc64 OpenBSD ABI.
- Integration role: ABI glue.
- Risks: low; mostly width consistency.
- Study notes: repetitive adapter pattern.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_openbsd_riscv64.go`
- Purpose: OpenBSD riscv64 adapters.
- Important symbols/config: 64-bit length/ident setters, `SYS___SYSCTL` alias.
- Dependencies: riscv64 OpenBSD ABI.
- Integration role: riscv64 support for openbsd backend.
- Risks: low complexity, high sensitivity to struct definitions.
- Study notes: mirrors ppc64/mips64/amd64 style.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_solaris.go`
- Purpose: Solaris-wide syscall layer with extensive wrappers, sockaddr conversions, event ports, STREAMS, and credential helpers.
- Important symbols/config: `sysvicall6/rawSysvicall6`, `EventPort` abstraction (`port_*` syscalls), `anyToSockaddr`, `WaitStatus`, `Futimes/Futimesat`, `Ucred` finalizer-based management, many libc-bound `//sys`.
- Dependencies: runtime syscall hooks, Solaris libc symbols, `unsafe`, `runtime`, `os/syscall` stat interop.
- Integration role: primary Solaris implementation and higher-level ergonomic API layer.
- Risks: complex lifecycle management (`EventPort` cookies, finalizers), heavy unsafe pointer manipulation, libc symbol/ABI dependence.
- Study notes: largest non-Linux platform file; prioritize EventPort and Ucred paths for deeper review.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/syscall_solaris_amd64.go`
- Purpose: Solaris amd64 struct width adapters.
- Important symbols/config: `setTimespec`, `setTimeval`, `Iovec.SetLen`, `Msghdr.SetIovlen`, `Cmsghdr.SetLen`.
- Dependencies: amd64 Solaris ABI.
- Integration role: arch-specific field sizing used by Solaris base wrappers.
- Risks: mismatched width in message headers would corrupt socket ancillary data handling.
- Study notes: short adapter file; paired tightly with `syscall_solaris.go`.

