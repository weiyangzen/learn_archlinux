# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_gccgo_arm.go

Source group: `group-029142-f15c61a93b03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_freebsd.go`
- **Purpose:** Core FreeBSD syscall wrapper layer for `x/sys/unix`; mixes hand-written wrappers with `//sys` declarations consumed by `mksyscall`.
- **Important symbols/config:** `supportsABI` (`kern.osreldate` cache), `nametomib` (`sysctl` name→MIB translation), `Uname`, `Accept4`, `Pipe2`, ptrace helpers, `Dup3`, `Getdirentries` 32-bit offset guard, large exported `//sys` surface.
- **Dependencies/integration:** Depends on generated syscall stubs (`accept4`, `fcntl`, `ptrace`, etc.), shared helpers (`anyToSockaddr`, race hooks), and FreeBSD constants/types from sibling files.
- **Risks/study notes:** Heavy `unsafe` usage (struct offsets, pointer casts), ENOMEM suppression in `Uname` for libc compatibility, manual base-offset fixups for 32-bit `getdirentries`, and behavioral coupling to kernel ABI versions.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_freebsd_386.go`
- **Purpose:** 32-bit FreeBSD ABI glue (type widths and call signatures).
- **Important symbols/config:** `setTimespec`, `setTimeval`, `SetLen` methods, `sendfile` using split 64-bit offset via `Syscall9`, `PtraceGetFsBase`.
- **Dependencies/integration:** Complements `syscall_freebsd.go`; selected by `//go:build 386 && freebsd`.
- **Risks/study notes:** Width truncation and split-offset calling conventions are easy regression points.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_freebsd_amd64.go`
- **Purpose:** amd64 FreeBSD ABI specialization.
- **Important symbols/config:** 64-bit field setters, `sendfile` argument layout for amd64, `PtraceGetFsBase`.
- **Dependencies/integration:** Same logical API as 386 variant but different syscall argument packing.
- **Risks/study notes:** Architecture-specific `Syscall9` argument order must stay aligned with kernel ABI.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_freebsd_arm.go`
- **Purpose:** ARM FreeBSD ABI shim.
- **Important symbols/config:** 32-bit `Len` fields, mixed-width timespec/timeval, split-offset `sendfile`.
- **Dependencies/integration:** Selected for `arm && freebsd`; used by generic FreeBSD wrappers.
- **Risks/study notes:** int32 narrowing and split 64-bit parameters are key correctness hotspots.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_freebsd_arm64.go`
- **Purpose:** ARM64 FreeBSD ABI mapping.
- **Important symbols/config:** 64-bit field setters and `sendfile` signature for arm64.
- **Dependencies/integration:** Arch companion to generic FreeBSD syscall layer.
- **Risks/study notes:** Mostly low-risk, but syscall argument order remains architecture-critical.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_freebsd_riscv64.go`
- **Purpose:** RISC-V64 FreeBSD ABI mapping.
- **Important symbols/config:** 64-bit `SetLen`/timespec helpers and `sendfile` wrapper via `Syscall9`.
- **Dependencies/integration:** Bound to `riscv64 && freebsd`.
- **Risks/study notes:** Same syscall packing sensitivity as other FreeBSD arch files.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_hurd.go`
- **Purpose:** Hurd-specific `ioctl` bridge via cgo/libc.
- **Important symbols/config:** `ioctl`, `ioctlPtr` call `C.ioctl` and translate `-1` + `errno`.
- **Dependencies/integration:** Minimal API shim used by shared ioctl helpers.
- **Risks/study notes:** cgo dependency and C errno handling semantics differ from pure-Go syscall stubs.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_hurd_386.go`
- **Purpose:** Hurd/386 type and constant definitions not shared elsewhere.
- **Important symbols/config:** `TIOCGETA`, `Winsize`, `Termios`.
- **Dependencies/integration:** Supplies terminal ioctl structs for Hurd builds.
- **Risks/study notes:** Struct layout must match kernel/libc exactly.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_illumos.go`
- **Purpose:** illumos-only wrappers absent on Solaris baseline.
- **Important symbols/config:** `bytes2iovec`, `Readv/Preadv/Writev/Pwritev`, libc-mapped `accept4`, `Accept4` sockaddr conversion.
- **Dependencies/integration:** Reuses generic `anyToSockaddr`, `Close`, and `Iovec` ABI methods.
- **Risks/study notes:** Empty-buffer handling via `_zero` sentinel and accept sockaddr size checks are important edge handling.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux.go`
- **Purpose:** Main Linux syscall surface and high-level compatibility wrappers.
- **Important symbols/config:** Path-based wrappers (`Access`, `Openat2`, `Utimes*`), rich sockaddr types/converters (`anyToSockaddr`), ptrace read/write logic, keyctl API, vectored I/O helpers, mount/fsconfig wrappers, fallback emulations (`Faccessat`, `Fchmodat`), pidfd/process_vm APIs, sched/mempolicy helpers.
- **Dependencies/integration:** Central integration point for all Linux arch files; relies on generated stubs, arch `SetLen` methods, race detector hooks, and many kernel constants.
- **Risks/study notes:** Extremely broad API surface; unsafe pointer casting and protocol-dependent sockaddr decoding are high-risk; multiple ENOSYS fallbacks emulate glibc behavior and can diverge if kernel semantics change.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_386.go`
- **Purpose:** Linux/386 syscall mappings for legacy 32-bit ABI and socketcall indirection.
- **Important symbols/config:** 64-bit syscall aliases (`*_64`, `*_32`), `mmap2` page-offset wrapper, `Getrlimit` fallback conversion, socketcall constants and wrappers, ptrace PC accessors.
- **Dependencies/integration:** Works with generic linux layer; assembly helpers (`seek`, `socketcall`) from `linux_gc_386`/gccgo file.
- **Risks/study notes:** Socket multiplexor path and 64-bit offset splitting are common bug sources; careful error translation needed.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_alarm.go`
- **Purpose:** Exposes `Alarm` syscall on Linux arches that provide `SYS_ALARM`.
- **Important symbols/config:** Build-tag gated `//sys Alarm`.
- **Dependencies/integration:** Tiny additive API selected only for supported architectures.
- **Risks/study notes:** Build-tag list must track syscall availability precisely.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_amd64.go`
- **Purpose:** amd64 Linux syscall declarations and arch behavior.
- **Important symbols/config:** direct stubs for FS/socket/time ops, `Select` via `pselect6`, `Stat` via `Fstatat`, `Gettimeofday` assembly hook, `KexecFileLoad` NUL-length fixup.
- **Dependencies/integration:** Partner to generic linux wrappers; uses `gettimeofday` from `_gc` file.
- **Risks/study notes:** subtle compatibility choices (e.g., `Stat` using `Fstatat` for Android seccomp).

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_amd64_gc.go`
- **Purpose:** Declares noescape assembly entrypoint for fast `gettimeofday`.
- **Important symbols/config:** `func gettimeofday(tv *Timeval) syscall.Errno`.
- **Dependencies/integration:** Used by `Time`/`Gettimeofday` wrappers in amd64 file.
- **Risks/study notes:** ABI mismatch here breaks core time calls.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_arm.go`
- **Purpose:** ARM Linux ABI-specific syscall mappings and fallbacks.
- **Important symbols/config:** 32-bit uid/fs/stat aliases, `Fadvise` via `SYS_ARM_FADVISE64_64`, `SyncFileRange` via `armSyncFileRange`, `mmap2`, `Getrlimit` fallback, `KexecFileLoad`.
- **Dependencies/integration:** Works with generic linux wrappers and ARM assembly/ABI conventions.
- **Risks/study notes:** argument order differences (`armSyncFileRange`) and 64-bit split handling are key.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_arm64.go`
- **Purpose:** ARM64 Linux syscall declarations and compatibility wrappers.
- **Important symbols/config:** `Stat/Lstat/Lchown` via `Fstatat/Fchownat`, `Pause` via `ppoll`, `Ustat`→`ENOSYS`, `Getrlimit` prefers `Prlimit`, `SYS_FSTATAT` alias.
- **Dependencies/integration:** Extends generic linux behavior with arm64 syscall IDs.
- **Risks/study notes:** multiple compatibility shims hide missing syscalls; needs kernel-version awareness.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_gc.go`
- **Purpose:** Declares runtime-provided “no-error” syscall variants.
- **Important symbols/config:** `SyscallNoError`, `RawSyscallNoError`.
- **Dependencies/integration:** Utility hooks for performance/fast paths in linux package.
- **Risks/study notes:** Must only be used where syscall cannot fail.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_gc_386.go`
- **Purpose:** 386+gc assembly hook declarations.
- **Important symbols/config:** `seek`, `socketcall`, `rawsocketcall`.
- **Dependencies/integration:** Backing implementation for 386 wrappers.
- **Risks/study notes:** Signature/ABI drift directly breaks file and socket operations.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_gc_arm.go`
- **Purpose:** ARM+gc assembly hook declaration for `seek`.
- **Important symbols/config:** `seek` no-allocation syscall adapter.
- **Dependencies/integration:** Used by ARM `Seek` wrapper.
- **Risks/study notes:** Critical for correct 64-bit offset seek on 32-bit arch.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_gccgo_386.go`
- **Purpose:** Pure-Go (gccgo) implementations for 386 helpers otherwise in assembly.
- **Important symbols/config:** `seek` via `SYS__LLSEEK`, `socketcall`/`rawsocketcall`.
- **Dependencies/integration:** Mirrors gc assembly behavior for gccgo toolchain.
- **Risks/study notes:** Must remain semantically equivalent to gc path.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_gccgo_arm.go`
- **Purpose:** gccgo ARM fallback implementation for `seek`.
- **Important symbols/config:** `seek` with split hi/lo offsets.
- **Dependencies/integration:** Replaces assembly helper when using gccgo.
- **Risks/study notes:** Offset splitting correctness is essential.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_loong64.go`
- **Purpose:** LoongArch64 Linux syscall layer with statx-based stat emulation.
- **Important symbols/config:** `Fstatat` implemented via `Statx` mapping, `Pause` via `ppoll`, `Renameat` via `Renameat2`, `SYS_FSTATAT` alias.
- **Dependencies/integration:** Hooks into generic linux API while adapting missing/variant syscalls.
- **Risks/study notes:** Manual `Statx_t`→`Stat_t` translation can drift from kernel struct semantics.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_mips64x.go`
- **Purpose:** MIPS64/MIPS64LE Linux arch mappings.
- **Important symbols/config:** custom `stat_t` + `fillStat_t`, many direct stubs, `Ioperm/Iopl` may return `ENOSYS`.
- **Dependencies/integration:** Bridges kernel layout differences to common `Stat_t`.
- **Risks/study notes:** Struct translation integrity is high impact for file metadata correctness.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_mipsx.go`
- **Purpose:** 32-bit MIPS Linux syscall mappings with legacy 64-bit handling.
- **Important symbols/config:** `Syscall9` declaration, `_LLSEEK` `Seek`, `mmap2`, `Getrlimit` fallback, 32-bit `SetLen` methods.
- **Dependencies/integration:** Used by generic linux wrappers under `mips/mipsle`.
- **Risks/study notes:** syscall numbering/argument packing differences are easy to regress.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_ppc.go`
- **Purpose:** 32-bit PowerPC Linux mappings and ABI adapters.
- **Important symbols/config:** `Fadvise64_64` arg ordering, `_LLSEEK` helper, `syncFileRange2` wrapper, `Getrlimit` fallback.
- **Dependencies/integration:** Supplies ppc-specific syscall forms for common Linux API.
- **Risks/study notes:** Argument order swaps (`sync_file_range2`) and 32-bit conversions are sensitive.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_ppc64x.go`
- **Purpose:** PPC64/PPC64LE Linux syscall declarations.
- **Important symbols/config:** mostly direct stubs, 64-bit field setters, `syncFileRange2` wrapper, `KexecFileLoad` fixup.
- **Dependencies/integration:** Standard arch implementation for generic Linux wrappers.
- **Risks/study notes:** lower complexity than 32-bit variants, but syscall-ID correctness remains critical.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_riscv64.go`
- **Purpose:** RISC-V64 Linux syscall mappings plus RV-specific probe API.
- **Important symbols/config:** `Pause` via `ppoll`, `Renameat` via `Renameat2`, `RISCVHWProbe`, `SYS_FSTATAT` alias.
- **Dependencies/integration:** Adapts generic linux interfaces to riscv64 capabilities.
- **Risks/study notes:** `RISCVHWProbe` CPU-set sizing/pointer handling is subtle unsafe territory.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_s390x.go`
- **Purpose:** s390x Linux mappings with nonstandard `mmap` and socketcall indirection.
- **Important symbols/config:** `mmap` via argument struct + `SYS_MMAP`, explicit `SYS_SOCKETCALL` wrappers, `Ioperm/Iopl` return `ENOSYS`.
- **Dependencies/integration:** Provides architecture-required syscall marshalling hidden from generic code.
- **Risks/study notes:** manual socketcall argument arrays and old mmap ABI are fragile.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_linux_sparc64.go`
- **Purpose:** sparc64 Linux syscall declarations and minimal arch helpers.
- **Important symbols/config:** direct stubs, `Ioperm/Iopl` unsupported (`ENOSYS`), arch-specific PC accessor.
- **Dependencies/integration:** Standard sparc64 implementation used by linux core file.
- **Risks/study notes:** mostly straightforward; watch mixed-width timeval (`Usec int32`).

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_netbsd.go`
- **Purpose:** NetBSD core syscall wrapper + sysctl traversal logic.
- **Important symbols/config:** `sysctlNodes`, `nametomib` via dynamic node walk, `SysctlUvmexp`, `Getdirentries` using `Seek`, `sendfile` TODO (`ENOSYS`), extensive `//sys` declarations.
- **Dependencies/integration:** Works with generated stubs; shared BSD helpers consume its `SYS___SYSCTL` behavior.
- **Risks/study notes:** dynamic MIB resolution relies on kernel node metadata; unimplemented `sendfile` may surprise callers.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_netbsd_386.go`
- **Purpose:** NetBSD/386 type-width adapters.
- **Important symbols/config:** `setTimespec`, `SetKevent`, `SetLen` methods with 32-bit sizes.
- **Dependencies/integration:** ABI tuning for common NetBSD wrappers.
- **Risks/study notes:** width truncation and event struct field sizes are the key concerns.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_netbsd_amd64.go`
- **Purpose:** NetBSD/amd64 ABI adapters.
- **Important symbols/config:** 64-bit ident/iovec sizes; 32-bit msghdr control lengths.
- **Dependencies/integration:** Paired with netbsd core file.
- **Risks/study notes:** mixed 64/32 field widths must match kernel structs.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_netbsd_arm.go`
- **Purpose:** NetBSD/arm ABI adapters.
- **Important symbols/config:** 32-bit ident/length fields and timespec/timeval narrowing.
- **Dependencies/integration:** Build-tag-selected for ARM NetBSD.
- **Risks/study notes:** same 32-bit truncation concerns as other arm files.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_netbsd_arm64.go`
- **Purpose:** NetBSD/arm64 ABI adapters.
- **Important symbols/config:** 64-bit iovec/ident + 32-bit msghdr control fields.
- **Dependencies/integration:** Extends netbsd syscall layer for arm64.
- **Risks/study notes:** ensure field widths remain synced with kernel headers.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_openbsd.go`
- **Purpose:** OpenBSD core syscall wrapper with additional security/compat APIs.
- **Important symbols/config:** `nametomib` via sorted static table, `Ppoll`, `Getresuid/Getresgid`, fcntl helpers, `Sendfile` currently `ENOSYS` fallback, huge `//sys` exports including `pledge`/`unveil`.
- **Dependencies/integration:** Relies on generated stubs and shared BSD glue; architecture files patch `SYS___SYSCTL`.
- **Risks/study notes:** static sysctl MIB table must stay current; `sendfile` stub behavior and security syscall coverage are notable integration points.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_openbsd_386.go`
- **Purpose:** OpenBSD/386 ABI shim.
- **Important symbols/config:** 32-bit setters and `const SYS___SYSCTL = SYS_SYSCTL`.
- **Dependencies/integration:** Critical compatibility constant for shared BSD sysctl code.
- **Risks/study notes:** wrong SYS alias breaks sysctl on modern OpenBSD.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_openbsd_amd64.go`
- **Purpose:** OpenBSD/amd64 ABI shim.
- **Important symbols/config:** 64-bit setters + `SYS___SYSCTL` alias.
- **Dependencies/integration:** Same role as 386 variant for amd64.
- **Risks/study notes:** mostly mechanical; constant alias remains important.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_openbsd_arm.go`
- **Purpose:** OpenBSD/arm ABI shim.
- **Important symbols/config:** 32-bit field setters and `SYS___SYSCTL` alias.
- **Dependencies/integration:** Supports shared OpenBSD sysctl path.
- **Risks/study notes:** architecture width + syscall alias correctness.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_openbsd_arm64.go`
- **Purpose:** OpenBSD/arm64 ABI shim.
- **Important symbols/config:** 64-bit setters and `SYS___SYSCTL` alias.
- **Dependencies/integration:** Same compatibility role across arm64.
- **Risks/study notes:** low complexity, but alias remains required.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_openbsd_libc.go`
- **Purpose:** OpenBSD runtime syscall bridge via `go:linkname` into `syscall` internals.
- **Important symbols/config:** linked symbols `syscall.syscall{,6,10}` / raw variants; `syscall_syscall9` implemented by delegating to 10-arg call.
- **Dependencies/integration:** Enables unix package to issue syscalls consistently with OpenBSD runtime ABI.
- **Risks/study notes:** fragile coupling to `syscall` package internals and runtime symbol names.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_openbsd_mips64.go`
- **Purpose:** OpenBSD/mips64 ABI shim.
- **Important symbols/config:** 64-bit setters and `SYS___SYSCTL` alias.
- **Dependencies/integration:** No explicit build tag here in snippet; intended as arch-specific source.
- **Risks/study notes:** verify build constraints in upstream context; alias correctness still central.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_openbsd_ppc64.go`
- **Purpose:** OpenBSD/ppc64 ABI shim.
- **Important symbols/config:** 64-bit field setters + `SYS___SYSCTL` alias.
- **Dependencies/integration:** Architecture companion for openbsd core wrappers.
- **Risks/study notes:** mainly ABI-width consistency.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_openbsd_riscv64.go`
- **Purpose:** OpenBSD/riscv64 ABI shim.
- **Important symbols/config:** standard 64-bit setter methods and sysctl syscall alias.
- **Dependencies/integration:** Enables shared OpenBSD logic on riscv64.
- **Risks/study notes:** low complexity; syscall alias still required for shared BSD code.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_solaris.go`
- **Purpose:** Solaris core syscall layer plus Solaris-specific higher-level facilities (event ports, Ucred, STREAMS helpers).
- **Important symbols/config:** `sysvicall6/rawSysvicall6`, sockaddr constructors, `WaitStatus`, socket conversions, `EventPort` abstraction (`port_*` syscalls), ioctl wrappers, `Mkdev/Major/Minor`, extensive `//sys` declarations.
- **Dependencies/integration:** Mixes libc-based symbols (`libsocket`, `libsendfile`) with runtime syscall trampolines and Go runtime finalizers.
- **Risks/study notes:** largest Solaris risk area is resource lifecycle (`Ucred` finalizers, event-port cookie bookkeeping) plus heavy unsafe and cross-language call boundaries.

## `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/syscall_solaris_amd64.go`
- **Purpose:** Solaris/amd64 ABI-size adapters.
- **Important symbols/config:** timespec/timeval constructors and length setters for `Iovec`, `Msghdr`, `Cmsghdr`.
- **Dependencies/integration:** Provides correct field widths for Solaris core syscall code.
- **Risks/study notes:** straightforward but foundational for msg/iovec correctness across many socket APIs.

