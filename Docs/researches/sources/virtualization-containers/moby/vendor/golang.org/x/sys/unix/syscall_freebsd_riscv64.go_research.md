# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_freebsd_riscv64.go

Source group: `group-034299-97be9456e546`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_freebsd.go`
- **Purpose:** FreeBSD core syscall wrapper layer plus higher-level helpers (`Uname`, `Pipe2`, `Accept4`, `Ptrace*`, `Dup3`, directory parsing helpers).
- **Important symbols/config:** `supportsABI` (`kern.osreldate` via `sysctl`), `nametomib`, `Getdirentries` 32/64-bit base handling, very large `//sys` table consumed by `mksyscall`.
- **Dependencies:** generated syscall stubs from `//sys`; shared types/constants (`RawSockaddr*`, `Stat_t`, `Ptrace*`, `_Socklen`) from the same package.
- **Integration role:** primary FreeBSD implementation point that exposes `unix` APIs used by upper layers (including container runtime code paths) with FreeBSD-specific behavior.
- **Risks:** heavy `unsafe` usage, ABI/version sensitivity, subtle 32-bit offset conversion behavior, ENOMEM suppression in `Uname` compatibility path, ptrace correctness/security.
- **Study notes:** track wrapper-vs-raw patterns (`//sys` lowercase then Go wrapper), and compare `anyToSockaddr` behavior with OS-specific files.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_freebsd_386.go`
- **Purpose:** 386/FreeBSD ABI glue (struct field widths, `sendfile` syscall argument layout).
- **Important symbols:** `setTimespec`, `setTimeval`, `SetLen` methods, `Syscall9`, `PtraceGetFsBase`.
- **Dependencies:** generic FreeBSD helpers call these arch-specific methods.
- **Integration role:** ensures generic code in `syscall_freebsd.go` works on 32-bit FreeBSD.
- **Risks:** 64-bit split/packing for offsets in `sendfile`; truncation if widths mishandled.
- **Study notes:** compare against amd64/arm variants for ABI differences.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_freebsd_amd64.go`
- **Purpose:** amd64/FreeBSD ABI glue.
- **Important symbols:** 64-bit `Iovec.Len`, `PtraceIoDesc.Len`, amd64 `sendfile` argument order.
- **Dependencies:** generic FreeBSD wrappers and types.
- **Integration role:** canonical 64-bit FreeBSD backend.
- **Risks:** syscall argument ordering must match kernel ABI exactly.
- **Study notes:** mirrors arm64/riscv64 shape; easiest baseline for FreeBSD arch comparison.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_freebsd_arm.go`
- **Purpose:** arm/FreeBSD ABI adaptation.
- **Important symbols:** mixed-width timespec/timeval fields; 32-bit pointer-length methods.
- **Dependencies:** shared FreeBSD syscall wrappers.
- **Integration role:** allows unified API surface on arm FreeBSD.
- **Risks:** offset high/low splitting in `sendfile`.
- **Study notes:** pattern closely matches 386 with arm-specific scalar types.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_freebsd_arm64.go`
- **Purpose:** arm64/FreeBSD ABI glue.
- **Important symbols:** 64-bit len fields and direct-offset `sendfile`.
- **Dependencies:** generic FreeBSD layer.
- **Integration role:** 64-bit FreeBSD ARM backend.
- **Risks:** syscall register argument mapping.
- **Study notes:** nearly identical to amd64 variant.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_freebsd_riscv64.go`
- **Purpose:** riscv64/FreeBSD ABI glue.
- **Important symbols:** same adaptation set (`setTimespec`, `SetLen`, `sendfile`, `Syscall9`).
- **Dependencies:** shared FreeBSD code.
- **Integration role:** enables FreeBSD riscv64 support without changing common wrappers.
- **Risks:** newer arch support may have lower ecosystem test coverage.
- **Study notes:** compare with arm64/amd64 for parity checks.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_hurd.go`
- **Purpose:** GNU/Hurd ioctl implementation via cgo `C.ioctl`.
- **Important symbols:** `ioctl`, `ioctlPtr`.
- **Dependencies:** libc through cgo.
- **Integration role:** fills missing direct syscall path on Hurd.
- **Risks:** cgo dependency, errno translation nuances.
- **Study notes:** minimal shim; many unix APIs remain in other files.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_hurd_386.go`
- **Purpose:** Hurd/386 terminal constants and structs.
- **Important symbols:** `TIOCGETA`, `Winsize`, `Termios`.
- **Dependencies:** consumed by tty/ioctl helper code elsewhere.
- **Integration role:** type definitions needed for Hurd compatibility.
- **Risks:** drift from kernel/libc header layouts.
- **Study notes:** purely declarative; no syscall logic.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_illumos.go`
- **Purpose:** illumos-specific wrappers absent on Solaris baseline (`readv/preadv/writev/pwritev`, `accept4`).
- **Important symbols:** `bytes2iovec`, `Readv/Preadv/Writev/Pwritev`, `Accept4`.
- **Dependencies:** libsocket symbol binding (`accept4 = libsocket.accept4`), common sockaddr conversion.
- **Integration role:** narrows Solaris vs illumos API gap for callers.
- **Risks:** unsafe pointer handling for empty buffers; sockaddr parsing failures close accepted fd.
- **Study notes:** compact file, good entry point for illumos deltas.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux.go`
- **Purpose:** main Linux syscall/wrapper hub: path-based wrappers, socket address marshaling, ptrace, keyctl, fsconfig/mount APIs, vectored I/O, capability-aware access checks, pidfd/process_vm/timers/mempolicy, etc.
- **Important symbols/config:** huge `//sys` table; `anyToSockaddr`; `Faccessat` fallback emulation; `Openat2`, `MountSetattr`, `NameToHandleAt`, `Prlimit` linkname path, race detector hooks around I/O, extensive sockaddr types (CAN/NFC/Bluetooth/VSOCK/XDP/TIPC/etc.).
- **Dependencies:** generated stubs, `unsafe`, `syscall`, runtime race hooks, arch files for struct widths/syscall ABI.
- **Integration role:** central Linux compatibility layer used throughout container/runtime code, hiding kernel/version quirks.
- **Risks:** very high complexity; unsafe casts; protocol-specific sockaddr decoding; behavior differences across kernels (`ENOSYS` fallbacks); security-sensitive APIs (ptrace, keyctl, mount, namespaces).
- **Study notes:** study by subsystems (filesystem, sockets, ptrace, keyctl, timers); verify fallback branches and kernel-version assumptions.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_386.go`
- **Purpose:** Linux/386 syscall mapping and legacy ABI handling (socketcall indirection, 64-bit offsets on 32-bit arch).
- **Important symbols:** `_SOCKET*` constants, `socketcall/rawsocketcall` wrappers, `mmap2`, `Getrlimit` fallback conversion, `seek`.
- **Dependencies:** assembly hooks (`seek`, socketcall funcs), generic Linux wrappers.
- **Integration role:** enables common Linux API on i386 despite legacy syscall surface.
- **Risks:** argument packing bugs in multiplexed socketcall path; 32→64 conversions.
- **Study notes:** key file for understanding historical Linux ABI compromises.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_alarm.go`
- **Purpose:** exposes `Alarm` syscall on Linux architectures where `SYS_ALARM` exists.
- **Important symbols:** `//go:build` arch filter; `Alarm`.
- **Dependencies:** generated stub only.
- **Integration role:** conditional feature availability.
- **Risks:** build-tag mismatch could expose unavailable syscall.
- **Study notes:** tiny feature-gating file.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_amd64.go`
- **Purpose:** amd64/Linux syscall declarations + amd64-specific helpers.
- **Important symbols:** `Select` via `pselect6`, `Stat/Lstat` wrappers, `Gettimeofday` fast path binding, `KexecFileLoad` NUL-length fix, width-specific `SetLen`.
- **Dependencies:** `syscall_linux_amd64_gc.go` for assembly `gettimeofday`.
- **Integration role:** primary 64-bit Linux backend.
- **Risks:** syscall constant mapping and seccomp-related wrapper behavior changes.
- **Study notes:** good template for modern 64-bit ports.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_amd64_gc.go`
- **Purpose:** declares noescape assembly `gettimeofday` for gc compiler.
- **Important symbols:** `gettimeofday(tv *Timeval) syscall.Errno`.
- **Dependencies:** assembly implementation.
- **Integration role:** performance/ABI-safe low-level hook used by amd64 Linux file.
- **Risks:** assembly signature drift breaks runtime.
- **Study notes:** interface-only bridge.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_arm.go`
- **Purpose:** arm/Linux ABI and syscall mapping, 32-bit compatibility syscalls, custom `Fadvise`, `SyncFileRange` arg-order shim.
- **Important symbols:** `Seek` via `seek`, `mmap2`, `Getrlimit` fallback, `KexecFileLoad`.
- **Dependencies:** generic Linux wrappers; ARM-specific syscall numbers.
- **Integration role:** makes common Linux API valid on 32-bit arm.
- **Risks:** split 64-bit argument ordering (`Fadvise64_64`, `arm_sync_file_range`).
- **Study notes:** check custom syscall wrappers first when debugging ARM differences.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_arm64.go`
- **Purpose:** arm64/Linux syscall mapping with wrappers for unavailable/changed calls.
- **Important symbols:** `Ustat` returns `ENOSYS`; `futimesat/utimes` implemented through `utimensat`; `Pause` via `ppoll`; `Getrlimit` prefers `Prlimit`.
- **Dependencies:** shared Linux helpers.
- **Integration role:** modern ARM64 backend handling deprecated syscall surface.
- **Risks:** semantic differences in time update emulation.
- **Study notes:** similar to riscv64/loong64 patterns.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_gc.go`
- **Purpose:** declares `SyscallNoError` and `RawSyscallNoError` for gc builds.
- **Important symbols:** two no-error syscall entry points.
- **Dependencies:** assembly/runtime implementations.
- **Integration role:** micro-optimization hooks for infallible syscalls.
- **Risks:** misuse on fallible syscalls.
- **Study notes:** declaration-only utility.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_gc_386.go`
- **Purpose:** gc/386 assembly interfaces (`seek`, `socketcall`, `rawsocketcall`).
- **Important symbols:** function declarations only.
- **Dependencies:** arch assembly.
- **Integration role:** supports `syscall_linux_386.go` wrappers without allocations.
- **Risks:** calling convention mismatch.
- **Study notes:** paired with gccgo fallback file.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_gc_arm.go`
- **Purpose:** gc/arm assembly `seek` declaration.
- **Important symbols:** `seek`.
- **Dependencies:** arm assembly implementation.
- **Integration role:** reused by arm Linux wrapper.
- **Risks:** ABI mismatch.
- **Study notes:** minimal bridge file.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_gccgo_386.go`
- **Purpose:** gccgo implementations for 386 low-level helpers (`seek`, socketcall wrappers).
- **Important symbols:** explicit `Syscall6(SYS__LLSEEK)`, `SYS_SOCKETCALL`.
- **Dependencies:** gccgo runtime syscall path.
- **Integration role:** compiler-specific fallback for non-gc toolchain.
- **Risks:** duplication drift versus gc assembly behavior.
- **Study notes:** useful for understanding helper semantics in pure Go form.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_gccgo_arm.go`
- **Purpose:** gccgo arm implementation of `seek`.
- **Important symbols:** `seek` via `SYS__LLSEEK`.
- **Dependencies:** syscall package.
- **Integration role:** non-gc arm compatibility.
- **Risks:** offset high/low ordering errors.
- **Study notes:** direct analogue of gccgo_386 seek path.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_loong64.go`
- **Purpose:** loong64/Linux backend; derives `Fstatat` via `Statx` translation.
- **Important symbols:** `timespecFromStatxTimestamp`, `Fstatat/Fstat/Stat/Lstat`, `Pause`, `Renameat` via `Renameat2`, `Ustat=ENOSYS`.
- **Dependencies:** `Statx` availability; shared wrappers.
- **Integration role:** newer arch support with glibc-style stat emulation.
- **Risks:** `Statx` dependency and field mapping correctness.
- **Study notes:** distinct from other 64-bit arch files because of explicit `Statx` conversion logic.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_mips64x.go`
- **Purpose:** mips64/mips64le Linux backend, including custom stat struct translation.
- **Important symbols:** internal `stat_t` + `fillStat_t`, wrappers for `Fstat/Fstatat/Lstat/Stat`, `Ioperm/Iopl` pass-through syscalls.
- **Dependencies:** mips64 syscall numbers and layout.
- **Integration role:** normalizes kernel struct differences to package `Stat_t`.
- **Risks:** manual struct mapping drift, endian/layout sensitivity.
- **Study notes:** inspect when stat field anomalies appear on mips64.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_mipsx.go`
- **Purpose:** mips/mipsle 32-bit Linux backend with `Syscall9`, 64-bit-offset syscalls, and `mmap2` handling.
- **Important symbols:** `Seek` via `SYS__LLSEEK`, `Getrlimit` fallback conversion, `SetLen` 32-bit widths.
- **Dependencies:** mips syscall ABI.
- **Integration role:** provides legacy 32-bit MIPS compatibility.
- **Risks:** high chance of offset/width bugs.
- **Study notes:** compare to 386/arm 32-bit files for common patterns.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_ppc.go`
- **Purpose:** ppc/Linux 32-bit backend with custom `Fadvise`, `seek`, `SyncFileRange` arg-order shim.
- **Important symbols:** `seek`, `mmap2`, `Getrlimit` fallback, `KexecFileLoad`.
- **Dependencies:** ppc-specific syscall ordering.
- **Integration role:** maintains full Linux API on ppc.
- **Risks:** argument order bugs for special syscalls.
- **Study notes:** very similar risk profile to arm/mips 32-bit ports.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_ppc64x.go`
- **Purpose:** ppc64/ppc64le Linux backend declarations + width methods.
- **Important symbols:** `SyncFileRange` via `syncFileRange2`; `Getrlimit` bound to `SYS_UGETRLIMIT`.
- **Dependencies:** arch syscall table.
- **Integration role:** 64-bit PPC implementation.
- **Risks:** nonstandard syscall aliases/order.
- **Study notes:** mostly declarative compared to ppc 32-bit file.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_riscv64.go`
- **Purpose:** riscv64/Linux backend plus riscv-specific feature probe wrapper.
- **Important symbols:** `RISCVHWProbe`, `Pause` via `ppoll`, `Renameat` via `Renameat2`, `Ustat=ENOSYS`.
- **Dependencies:** kernel `riscv_hwprobe` syscall support.
- **Integration role:** modern riscv64 support with arch introspection API.
- **Risks:** newer syscall availability variability.
- **Study notes:** inspect `RISCVHWProbe` call path for CPU feature-dependent logic.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_s390x.go`
- **Purpose:** s390x/Linux backend with legacy `SYS_SOCKETCALL` multiplexing and old `mmap` argument struct.
- **Important symbols:** `net*` socketcall constants; manual wrappers (`accept4`, `sendmsg`, etc.); custom `mmap`.
- **Dependencies:** s390x-specific syscall ABI.
- **Integration role:** hides unusual kernel calling conventions from generic code.
- **Risks:** manual arg-array packing is error-prone; older ABI semantics.
- **Study notes:** key file for s390x networking issues.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_linux_sparc64.go`
- **Purpose:** sparc64/Linux backend declarations plus small behavior overrides.
- **Important symbols:** `Ioperm/Iopl` return `ENOSYS`; type-width setters.
- **Dependencies:** sparc64 syscall bindings.
- **Integration role:** provides API completeness where kernel lacks certain calls.
- **Risks:** partial feature gaps (explicit ENOSYS).
- **Study notes:** mostly straightforward declarative mapping.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_netbsd.go`
- **Purpose:** NetBSD core syscall wrappers and helpers (`nametomib`, `sysctlNodes`, `Uname`, dir entries, `Pipe2`, `Getdirentries`, statvfs/vfsstat).
- **Important symbols:** dynamic sysctl name resolution, `SysctlUvmexp`, `sendfile` TODO (`ENOSYS`).
- **Dependencies:** generated `//sys` stubs, shared BSD helpers.
- **Integration role:** main NetBSD implementation surface.
- **Risks:** sysctl node traversal assumptions; `Getdirentries` offset handling on 32-bit; unimplemented sendfile path.
- **Study notes:** contrasts with OpenBSD’s static MIB mapping approach.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_netbsd_386.go`
- **Purpose:** NetBSD/386 struct width and kevent field layout definitions.
- **Important symbols:** `SetKevent` (`Filter/Flags` as `uint32`), `SetLen` methods.
- **Dependencies:** generic NetBSD code calls these helpers.
- **Integration role:** ABI glue for 32-bit NetBSD.
- **Risks:** subtle layout mismatches in kevent/msg headers.
- **Study notes:** compare with amd64/arm files for field-width variance.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_netbsd_amd64.go`
- **Purpose:** NetBSD/amd64 ABI glue.
- **Important symbols:** 64-bit `Ident`/`Iovec.Len`, 32-bit `Filter/Flags`.
- **Dependencies:** shared NetBSD layer.
- **Integration role:** standard 64-bit NetBSD backend.
- **Risks:** mixed-width struct fields.
- **Study notes:** similar to arm64 variant.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_netbsd_arm.go`
- **Purpose:** NetBSD/arm ABI glue.
- **Important symbols:** 32-bit width methods and kevent layout.
- **Dependencies:** generic NetBSD wrappers.
- **Integration role:** arm support enablement.
- **Risks:** narrowing conversions.
- **Study notes:** near clone of 386 with arm build tag.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_netbsd_arm64.go`
- **Purpose:** NetBSD/arm64 ABI glue.
- **Important symbols:** 64-bit lengths with 32-bit msg control fields.
- **Dependencies:** shared NetBSD syscall logic.
- **Integration role:** arm64 NetBSD portability layer.
- **Risks:** ABI field-width assumptions.
- **Study notes:** keep aligned with amd64 variant for consistency.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_openbsd.go`
- **Purpose:** OpenBSD core syscall layer and wrappers (`nametomib` via static table, `Uname`, `Pipe2`, `Getdirentries`, `Getfsstat`, `Ppoll`, fcntl helpers).
- **Important symbols:** `sysctlMib` lookup path, `sendfile` TODO returning `ENOSYS`, `getresuid/getresgid`, extensive `//sys` list including pledge/unveil.
- **Dependencies:** generated stubs; BSD shared abstractions.
- **Integration role:** primary OpenBSD backend and security-feature exposure (`pledge`, `unveil`).
- **Risks:** unimplemented sendfile; syscall table drift; runtime behavior differences across OpenBSD versions.
- **Study notes:** compare with NetBSD for sysctl resolution and directory APIs.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_openbsd_386.go`
- **Purpose:** OpenBSD/386 ABI glue and syscall alias fix.
- **Important symbols:** struct setters; `const SYS___SYSCTL = SYS_SYSCTL`.
- **Dependencies:** shared OpenBSD/BSD code expects `SYS___SYSCTL`.
- **Integration role:** compatibility shim for syscall naming changes.
- **Risks:** wrong alias breaks sysctl on this arch.
- **Study notes:** alias pattern repeated on most OpenBSD arch files.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_openbsd_amd64.go`
- **Purpose:** OpenBSD/amd64 ABI glue plus `SYS___SYSCTL` alias.
- **Important symbols:** 64-bit iovec len, 32-bit control lengths, alias constant.
- **Dependencies:** openbsd core wrapper paths.
- **Integration role:** main 64-bit OpenBSD ABI mapping.
- **Risks:** width mismatches in ancillary data headers.
- **Study notes:** baseline for other OpenBSD 64-bit ports.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_openbsd_arm.go`
- **Purpose:** OpenBSD/arm ABI glue + `SYS___SYSCTL` alias.
- **Important symbols:** 32-bit setters; alias.
- **Dependencies:** openbsd common code.
- **Integration role:** arm compatibility.
- **Risks:** numeric truncation in len fields.
- **Study notes:** nearly identical to 386.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_openbsd_arm64.go`
- **Purpose:** OpenBSD/arm64 ABI glue + sysctl alias.
- **Important symbols:** 64-bit len setters, alias.
- **Dependencies:** common OpenBSD wrappers.
- **Integration role:** arm64 compatibility.
- **Risks:** comment mentions amd64; low risk but indicates copy-based maintenance.
- **Study notes:** matches amd64 behavior closely.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_openbsd_libc.go`
- **Purpose:** OpenBSD runtime/libc syscall bridge using `go:linkname` to `syscall` internals.
- **Important symbols:** `syscall_syscall{,6,10}`, raw variants, `syscall_syscall9` helper.
- **Dependencies:** Go runtime/syscall package internals.
- **Integration role:** plumbing layer for syscall invocation on OpenBSD builds.
- **Risks:** fragile against internal symbol/signature changes across Go versions.
- **Study notes:** critical low-level integration point despite tiny size.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_openbsd_mips64.go`
- **Purpose:** OpenBSD/mips64 ABI glue and sysctl alias.
- **Important symbols:** width setters, `SYS___SYSCTL = SYS_SYSCTL`.
- **Dependencies:** openbsd common layer.
- **Integration role:** mips64 portability support.
- **Risks:** missing explicit build tag in snippet; relies on file naming/package constraints.
- **Study notes:** same pattern as other OpenBSD 64-bit files.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_openbsd_ppc64.go`
- **Purpose:** OpenBSD/ppc64 ABI glue and sysctl alias.
- **Important symbols:** standard setters + alias constant.
- **Dependencies:** common OpenBSD wrappers.
- **Integration role:** ppc64 support.
- **Risks:** minimal; mostly declarative.
- **Study notes:** another architecture parity file.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_openbsd_riscv64.go`
- **Purpose:** OpenBSD/riscv64 ABI glue and sysctl alias.
- **Important symbols:** setter methods, alias.
- **Dependencies:** common OpenBSD code.
- **Integration role:** riscv64 support.
- **Risks:** low direct complexity.
- **Study notes:** same scaffolding as openbsd_ppc64/arm64.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_solaris.go`
- **Purpose:** Solaris core syscall/wrapper layer, sockets, polling, wait status, ACL/cred/ioctl helpers, and advanced Event Port abstraction.
- **Important symbols/config:** `rawSysvicall6/sysvicall6`, sockaddr marshaling, `EventPort` with cookie lifecycle tracking, `anyToSockaddr`, `Fcntl*`, Ucred finalizer handling, large `//sys` table with libc/libsocket/libsendfile bindings.
- **Dependencies:** runtime syscall stubs, libc/libsocket symbols, `unsafe`, `runtime`, `os`.
- **Integration role:** major Solaris integration surface translating Solaris-specific kernel/libc interfaces into Unix-like APIs.
- **Risks:** complex concurrency/state in `EventPort`; GC/finalizer-sensitive Ucred management; extensive unsafe pointer work; ABI/library coupling.
- **Study notes:** prioritize `EventPort` lifecycle and socket conversion paths when auditing behavior or leaks.

### `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/syscall_solaris_amd64.go`
- **Purpose:** Solaris/amd64 ABI field-width helpers.
- **Important symbols:** `setTimespec`, `setTimeval`, `Iovec.SetLen`, `Msghdr.SetIovlen`, `Cmsghdr.SetLen`.
- **Dependencies:** generic Solaris wrappers expect these methods.
- **Integration role:** final arch glue for Solaris syscall layer.
- **Risks:** type-width mismatch could corrupt message headers.
- **Study notes:** small but essential ABI alignment file.

