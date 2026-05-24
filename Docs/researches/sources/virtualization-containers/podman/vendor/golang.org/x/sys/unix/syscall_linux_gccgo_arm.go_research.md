# Research: sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_gccgo_arm.go

Source group: `group-035846-ffaabf7ba5b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_freebsd.go`
- Purpose: FreeBSD core syscall layer plus higher-level wrappers (`Uname`, `Accept4`, `Pipe2`, ptrace helpers, `Sendfile`, `Getdirentries`).
- Important symbols/configuration: `supportsABI` with cached `kern.osreldate`; `nametomib`; large `//sys`/`//sysnb` table for stub generation; `Dup3` emulation via `fcntl`.
- Dependencies: `unsafe`, `sync`, generated syscall stubs, shared helpers (`anyToSockaddr`, race hooks, `_zero`).
- Integration role: Main FreeBSD entrypoint used by higher unix APIs and Podman transitive code paths on FreeBSD builds.
- Risks: heavy `unsafe`/layout assumptions; 32-bit `Getdirentries` base handling is subtle; `Uname` suppresses `ENOMEM` intentionally (compat behavior).
- Study notes: compare with per-arch FreeBSD files for width-specific struct field sizing and `sendfile` calling convention.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_freebsd_386.go`
- Purpose: FreeBSD/386 ABI adapters for struct field widths and syscall argument packing.
- Important symbols/configuration: `setTimespec`, `setTimeval`, `SetLen` methods, `sendfile` using split 64-bit offset parts, `PtraceGetFsBase`.
- Dependencies: `Syscall9`, `unsafe`, `syscall.Errno`.
- Integration role: Ensures generic FreeBSD logic compiles/runs correctly on 32-bit x86.
- Risks: incorrect offset splitting or width truncation breaks I/O correctness.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_freebsd_amd64.go`
- Purpose: FreeBSD/amd64 ABI bindings.
- Important symbols/configuration: 64-bit `Iovec`/`PtraceIoDesc` lengths; amd64 `sendfile` argument order.
- Dependencies: `Syscall9`, `unsafe`.
- Integration role: Architecture specialization for common FreeBSD 64-bit target.
- Risks: syscall argument ordering must match kernel ABI exactly.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_freebsd_arm.go`
- Purpose: FreeBSD/arm ABI adapters.
- Important symbols/configuration: mixed-width `Timespec`/`Timeval`; 32-bit length setters; `sendfile` with split offset.
- Dependencies: `Syscall9`, `unsafe`.
- Integration role: Enables generic FreeBSD wrappers on arm.
- Risks: silent truncation of time/length fields on large values.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_freebsd_arm64.go`
- Purpose: FreeBSD/arm64 ABI adapters.
- Important symbols/configuration: 64-bit time and iovec lengths; arm64-style `sendfile`.
- Dependencies: `Syscall9`, `unsafe`.
- Integration role: arm64 FreeBSD specialization.
- Risks: ABI drift if kernel prototype changes.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_freebsd_riscv64.go`
- Purpose: FreeBSD/riscv64 ABI adapters.
- Important symbols/configuration: 64-bit struct setters, riscv64 `sendfile` syscall invocation.
- Dependencies: `Syscall9`, `unsafe`.
- Integration role: RISC-V FreeBSD support.
- Risks: newer arch support may have less field-tested edge cases.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_hurd.go`
- Purpose: GNU/Hurd ioctl bridge via cgo.
- Important symbols/configuration: C `ioctl` import and Go wrappers `ioctl`/`ioctlPtr`.
- Dependencies: cgo (`import "C"`), `unsafe`.
- Integration role: Supplies ioctl path where generated raw syscall path is not used.
- Risks: cgo dependency and C ABI coupling.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_hurd_386.go`
- Purpose: Hurd/386 constants and terminal/window structs.
- Important symbols/configuration: `TIOCGETA`, `Winsize`, `Termios`.
- Dependencies: none beyond package types.
- Integration role: baseline type definitions for ioctl/tty operations on this target.
- Risks: struct layout mismatch would break ioctl interoperability.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_illumos.go`
- Purpose: illumos-only wrappers not in Solaris set (`readv/preadv/writev/pwritev`, `accept4`).
- Important symbols/configuration: `bytes2iovec` with `_zero` for empty slices; `Accept4` with sockaddr decoding.
- Dependencies: `unsafe`, generated `//sys` stubs, shared `anyToSockaddr`.
- Integration role: fills illumos feature gaps while preserving common unix API surface.
- Risks: iovec empty-buffer handling and sockaddr size checks are correctness-critical.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux.go`
- Purpose: Primary Linux syscall/wrapper implementation (files, sockets, ptrace, keyctl, mount APIs, vectored I/O, credentials, timers, sched, pidfd, etc.).
- Important symbols/configuration: extensive `//sys` catalog; rich wrappers (`Faccessat` emulation, `anyToSockaddr`, `Keyctl*`, `MountSetattr`, `Openat2`, `NameToHandleAt`); race detector hooks around I/O.
- Dependencies: `unsafe`, `syscall`, `encoding/binary`, `slices`, `strconv`, `time`, arch-specific helpers (`setTimespec`, `sendfile`, `SetLen` methods).
- Integration role: central Linux portability and syscall semantics layer consumed widely by higher container/runtime code.
- Risks: very large unsafe surface, protocol-dependent sockaddr decoding via `SO_PROTOCOL`, fallback logic around `ENOSYS`/`EPERM` can diverge from kernel/glibc behavior.
- Study notes: read with arch files together; many APIs depend on correct per-arch struct widths and syscall numbers.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_386.go`
- Purpose: Linux/386 syscall mappings and compatibility shims (legacy `socketcall`, `mmap2`, 64-bit fs syscalls).
- Important symbols/configuration: `_SOCKET...` socketcall op constants; `Getrlimit` fallback via 32-bit `getrlimit`; 32-bit setters for iovec/cmsg.
- Dependencies: `unsafe`, assembly helpers (`seek`, `socketcall`, `rawsocketcall`).
- Integration role: makes generic Linux code usable on 32-bit x86.
- Risks: pointer-array socketcall ABI is fragile; offset/page alignment logic in `mmap` must be exact.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_alarm.go`
- Purpose: exposes `Alarm` syscall on Linux arches where `SYS_ALARM` exists.
- Important symbols/configuration: build tag excludes arm/riscv; single `//sys Alarm`.
- Dependencies: generated syscall stub.
- Integration role: optional API availability by architecture.
- Risks: build-tag drift if kernel/arch support assumptions change.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_amd64.go`
- Purpose: Linux/amd64 syscall mappings plus small wrappers (`Stat`, `Lstat`, `Select`, `Time`, `KexecFileLoad`).
- Important symbols/configuration: `Fstatat` via `SYS_NEWFSTATAT`; 64-bit `SetLen` methods; `gettimeofday` fast path declaration use.
- Dependencies: generated stubs, `pselect6`, `gettimeofday` asm bridge.
- Integration role: dominant Linux target ABI file.
- Risks: `KexecFileLoad` null-terminator length accounting must stay consistent.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_amd64_gc.go`
- Purpose: gc-only declaration for assembly `gettimeofday`.
- Important symbols/configuration: `//go:noescape func gettimeofday`.
- Dependencies: runtime/asm implementation.
- Integration role: low-overhead time retrieval path on amd64 gc builds.
- Risks: signature mismatch with assembly causes subtle runtime faults.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_arm.go`
- Purpose: Linux/arm syscall mappings and ARM-specific syscall ordering fixes.
- Important symbols/configuration: `Fadvise` via `SYS_ARM_FADVISE64_64`; `SyncFileRange` wrapper to `armSyncFileRange`; 32-bit uid/stat mappings.
- Dependencies: `unsafe`, generated stubs, `seek` helper.
- Integration role: adapts generic Linux layer to arm syscall quirks.
- Risks: argument order differences (`sync_file_range`) are easy regression points.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_arm64.go`
- Purpose: Linux/arm64 syscall bindings and wrappers (`Getrlimit` fallback, `Pause` via `ppoll`, `utimes` via `utimensat`).
- Important symbols/configuration: `SYS_EPOLL_PWAIT` mapping; `Ustat` returns `ENOSYS`; `const SYS_FSTATAT = SYS_NEWFSTATAT`.
- Dependencies: `unsafe`, generated stubs.
- Integration role: arm64 parity with generic Linux behavior.
- Risks: emulated `Pause`/`utimes` semantics rely on kernel behavior compatibility.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_gc.go`
- Purpose: declares no-error syscall entrypoints for gc builds.
- Important symbols/configuration: `SyscallNoError`, `RawSyscallNoError`.
- Dependencies: architecture-specific assembly/runtime.
- Integration role: optimization helpers for infallible syscalls.
- Risks: misuse on fallible syscalls would hide errors.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_gc_386.go`
- Purpose: gc/386 declarations for assembly helpers.
- Important symbols/configuration: `seek`, `socketcall`, `rawsocketcall`.
- Dependencies: `syscall.Errno`, assembly files.
- Integration role: underpinning for linux_386 wrappers.
- Risks: calling convention mismatch breaks many networking/file calls.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_gc_arm.go`
- Purpose: gc/arm declaration for assembly `seek`.
- Important symbols/configuration: `seek(fd, offset, whence)`.
- Dependencies: assembly implementation.
- Integration role: supports `Seek` wrappers in linux_arm.
- Risks: wrong offset handling on 32-bit boundaries.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_gccgo_386.go`
- Purpose: gccgo implementations of `seek`/`socketcall` helpers for 386.
- Important symbols/configuration: uses `Syscall6(SYS__LLSEEK)` and `SYS_SOCKETCALL`.
- Dependencies: `unsafe`, `syscall`.
- Integration role: alternative toolchain support where gc assembly helpers are unavailable.
- Risks: manual argument packing must mirror kernel ABI exactly.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_gccgo_arm.go`
- Purpose: gccgo/arm implementation of `seek`.
- Important symbols/configuration: manual split of 64-bit offset for `_LLSEEK`.
- Dependencies: `unsafe`, `syscall`.
- Integration role: toolchain-specific fallback for arm.
- Risks: offset split/order bugs can corrupt file position semantics.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_loong64.go`
- Purpose: Linux/loong64 syscall bindings and wrapper adaptations.
- Important symbols/configuration: `Fstatat` built from `Statx`; `Ustat` returns `ENOSYS`; `Renameat` implemented via `Renameat2`.
- Dependencies: `unsafe`, `Statx`, generated stubs.
- Integration role: newer arch support with stat compatibility translation.
- Risks: `Statx`→`Stat_t` translation can lose/reshape semantics if kernel fields evolve.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_mips64x.go`
- Purpose: Linux mips64/mips64le syscall bindings including custom `stat_t` translation.
- Important symbols/configuration: internal `stat_t` layout + `fillStat_t`; `Ioperm/Iopl` return `ENOSYS`.
- Dependencies: generated stubs, `unsafe`.
- Integration role: architecture ABI normalization for stat and pointer-sized fields.
- Risks: struct layout correctness is critical; wrong field mapping breaks metadata.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_mipsx.go`
- Purpose: Linux mips/mipsle (32-bit) mappings with 64-bit file-offset handling.
- Important symbols/configuration: `Syscall9` declaration; `Seek` via `_LLSEEK`; `mmap2` page-offset wrapper; `Getrlimit` 32→64 fallback.
- Dependencies: `unsafe`, `syscall`.
- Integration role: enables generic Linux APIs on 32-bit MIPS.
- Risks: multiple manual ABI conversions increase truncation/order risk.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_ppc.go`
- Purpose: Linux/ppc syscall mappings and ppc-specific argument ordering fixes.
- Important symbols/configuration: `Fadvise` via `SYS_FADVISE64_64`; `SyncFileRange` routed to `syncFileRange2`; `Seek` uses `_LLSEEK`.
- Dependencies: `unsafe`, `syscall`.
- Integration role: 32-bit PPC compatibility layer.
- Risks: syscall argument order divergence is a high-regression area.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_ppc64x.go`
- Purpose: Linux ppc64/ppc64le syscall mappings.
- Important symbols/configuration: `Getrlimit` via `SYS_UGETRLIMIT`; `SyncFileRange` wrapper to `syncFileRange2`; 64-bit `SetLen`.
- Dependencies: generated stubs.
- Integration role: 64-bit PPC Linux support.
- Risks: uncommon arch may lag mainstream testing coverage.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_riscv64.go`
- Purpose: Linux/riscv64 bindings with wrappers for `Pause`, `Renameat`, `RISCVHWProbe`.
- Important symbols/configuration: `RISCVHWProbe` wrapper computes CPU set size; `Ustat` `ENOSYS`; `SYS_FSTATAT` alias.
- Dependencies: `unsafe`, generated stubs.
- Integration role: RISC-V support including hardware probe API surface.
- Risks: new syscall (`riscv_hwprobe`) usage depends on kernel version/features.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_s390x.go`
- Purpose: Linux/s390x mappings, including old-style `mmap` and `socketcall` indirection.
- Important symbols/configuration: `mmap` packs args in array; `net*` constants for `SYS_SOCKETCALL`; manual wrappers for socket ops.
- Dependencies: `unsafe`, `Syscall`/`RawSyscall`.
- Integration role: handles s390x ABI peculiarities not shared by most arches.
- Risks: manual socketcall packing and old mmap ABI are sensitive to tiny mistakes.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_linux_sparc64.go`
- Purpose: Linux/sparc64 syscall mappings and type-width adapters.
- Important symbols/configuration: `Ioperm/Iopl` return `ENOSYS`; mixed `setTimeval` (`Usec int32`).
- Dependencies: generated stubs.
- Integration role: sparc64 support for generic Linux layer.
- Risks: uncommon target with potentially lower real-world validation.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_netbsd.go`
- Purpose: NetBSD core syscall/wrapper file, including `nametomib` via dynamic sysctl node traversal.
- Important symbols/configuration: `sysctlNodes`, `SysctlUvmexp`, `Pipe2`, `Getdirentries` via `Getdents` + `Seek`, `sendfile` TODO returns `ENOSYS`.
- Dependencies: `unsafe`, `syscall`, generated stubs.
- Integration role: primary NetBSD implementation and syscall registry.
- Risks: dynamic sysctl name resolution can fail with kernel naming changes; `sendfile` unimplemented path.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_netbsd_386.go`
- Purpose: NetBSD/386 ABI field-width adapters.
- Important symbols/configuration: 32-bit `SetKevent`/`SetLen` methods and time setters.
- Dependencies: none beyond shared types.
- Integration role: ensures struct packing matches kernel on 386.
- Risks: incorrect widths break kevent/msg control operations.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_netbsd_amd64.go`
- Purpose: NetBSD/amd64 ABI adapters.
- Important symbols/configuration: 64-bit identifiers/lengths, 32-bit control lengths where required.
- Dependencies: shared structs.
- Integration role: amd64 NetBSD specialization.
- Risks: subtle mixed-width fields (`Controllen`/`Iovlen`) must match C ABI.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_netbsd_arm.go`
- Purpose: NetBSD/arm ABI adapters.
- Important symbols/configuration: 32-bit `Ident`, `Filter`, iovec/cmsg lengths.
- Dependencies: shared types.
- Integration role: arm NetBSD compatibility.
- Risks: integer truncation if callers assume 64-bit widths.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_netbsd_arm64.go`
- Purpose: NetBSD/arm64 ABI adapters.
- Important symbols/configuration: 64-bit `Ident`/iov lengths; 32-bit control lengths.
- Dependencies: shared types.
- Integration role: arm64 NetBSD architecture glue.
- Risks: mixed-width marshalling mistakes around message headers.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_openbsd.go`
- Purpose: OpenBSD core syscall/wrapper file, including sysctl mib lookup and OpenBSD-specific APIs (`pledge`, `unveil`).
- Important symbols/configuration: `nametomib` via sorted `sysctlMib`; `Getresuid/Getresgid`; `Ppoll`; `sendfile` currently `ENOSYS`; massive `//sys` table.
- Dependencies: `sort`, `unsafe`, `syscall`, generated stubs.
- Integration role: primary OpenBSD syscall integration and policy API exposure.
- Risks: partial features (`sendfile` TODO), extensive unsafe-based marshalling.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_openbsd_386.go`
- Purpose: OpenBSD/386 ABI adapters + syscall constant compatibility.
- Important symbols/configuration: 32-bit setters; `const SYS___SYSCTL = SYS_SYSCTL`.
- Dependencies: shared type definitions.
- Integration role: keeps common BSD helpers using `SYS___SYSCTL` building on modern OpenBSD.
- Risks: constant aliasing required for cross-file assumptions.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_openbsd_amd64.go`
- Purpose: OpenBSD/amd64 ABI adapters and `SYS___SYSCTL` alias.
- Important symbols/configuration: 64-bit iovec, 32-bit msg control lengths.
- Dependencies: shared types.
- Integration role: amd64 OpenBSD ABI conformance.
- Risks: failure to keep alias could break shared BSD code paths.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_openbsd_arm.go`
- Purpose: OpenBSD/arm ABI adapters and `SYS___SYSCTL` alias.
- Important symbols/configuration: 32-bit setter methods; syscall alias for modern kernel naming.
- Dependencies: shared types.
- Integration role: arm OpenBSD compatibility.
- Risks: width mismatches in control headers.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_openbsd_arm64.go`
- Purpose: OpenBSD/arm64 ABI adapters and sysctl syscall alias.
- Important symbols/configuration: 64-bit iovec lengths with 32-bit control fields.
- Dependencies: shared types.
- Integration role: arm64 OpenBSD specialization.
- Risks: mixed-width encoding mistakes under heavy socket control-message usage.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_openbsd_libc.go`
- Purpose: OpenBSD runtime/libc syscall trampoline linkage via `go:linkname`.
- Important symbols/configuration: links to `syscall.syscall*` and exposes `syscall_syscall9` via `syscall10`.
- Dependencies: runtime/syscall internals, `unsafe` linkname behavior.
- Integration role: plumbing for syscall invocations on OpenBSD across package boundaries.
- Risks: linkname is brittle across Go runtime changes.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_openbsd_mips64.go`
- Purpose: OpenBSD/mips64 ABI adapters and `SYS___SYSCTL` alias.
- Important symbols/configuration: 64-bit lengths and kevent identity fields.
- Dependencies: shared types.
- Integration role: mips64 OpenBSD support.
- Risks: missing explicit build tag in snippet suggests reliance on filename/platform build defaults; worth confirming in full tree policy.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_openbsd_ppc64.go`
- Purpose: OpenBSD/ppc64 ABI adapters and sysctl aliasing.
- Important symbols/configuration: 64-bit iovec/message field setters.
- Dependencies: shared types.
- Integration role: ppc64 OpenBSD specialization.
- Risks: arch-specific coverage likely limited.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_openbsd_riscv64.go`
- Purpose: OpenBSD/riscv64 ABI adapters and sysctl alias.
- Important symbols/configuration: 64-bit field setters.
- Dependencies: shared types.
- Integration role: riscv64 OpenBSD support.
- Risks: newer arch path may have lower operational maturity.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_solaris.go`
- Purpose: Solaris core syscall layer plus substantial wrappers (sockets, polling, time, credentials, Event Ports, STREAMS ioctls/messages).
- Important symbols/configuration: `sysvicall6/rawSysvicall6`; `EventPort` abstraction (`Associate*`, `Get*`, cookie lifecycle); extensive wrappers (`Ucred`, `Fcntl*`, `Putmsg/Getmsg`).
- Dependencies: `runtime`, `unsafe`, `os`, `syscall`, generated stubs, libc/libsocket symbols.
- Integration role: full Solaris integration including advanced platform-specific APIs not present on Linux/BSD.
- Risks: complex stateful EventPort cookie bookkeeping, heavy unsafe pointer use, runtime finalizers for `Ucred` lifecycle.
- Study notes: Event Ports are the most nontrivial subsystem here; review for concurrency/lifetime assumptions first.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_solaris_amd64.go`
- Purpose: Solaris/amd64 ABI adapters.
- Important symbols/configuration: 64-bit `Iovec` lengths, `Msghdr.Iovlen` int32, `Cmsghdr.Len` uint32.
- Dependencies: shared Solaris types.
- Integration role: final arch-specific ABI layer used by `syscall_solaris.go`.
- Risks: message header field-width mismatch can corrupt sendmsg/recvmsg behavior.

