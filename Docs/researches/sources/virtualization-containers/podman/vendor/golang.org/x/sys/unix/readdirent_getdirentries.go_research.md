# Research: sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/readdirent_getdirentries.go

Source group: `group-035845-68b841e3fce4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/.gitignore`
- **Purpose:** Keeps local build artifacts out of VCS.
- **Key symbols/config:** Ignores `_obj/` and `unix.test`.
- **Integration/risk/study:** Relevant only to local generation/testing workflows.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/README.md`
- **Purpose:** Authoritative maintainer guide for generating `x/sys/unix` syscall/types/constants files.
- **Key symbols/config:** Describes old host-header build vs Linux Docker build; core generators (`mksyscall`, `mksysnum`, `mkerrors`, `types.go` + godefs + `mkpost`, `mkmerge`).
- **Dependencies/integration/risk:** Build pipeline depends on OS headers/kernels/lib sources; biggest risk is non-reproducible output when using old system.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/affinity_linux.go`
- **Purpose:** Linux CPU affinity wrappers and mask helpers (fixed-size + dynamic).
- **Key symbols/config:** `CPUSet`, `CPUSetDynamic`, `SchedGetaffinity*`, `SchedSetaffinity*`, `NewCPUSet`, bit helpers with `_NCPUBITS`.
- **Dependencies/integration/risk:** Uses `RawSyscall` + `SYS_SCHED_*`; risk is silent no-op for out-of-range CPU bits and fixed `CPUSet` 0..1023 limit.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/aliases.go`
- **Purpose:** Re-exports key `syscall` types for supported Unix-like targets.
- **Key symbols/config:** `type Signal`, `Errno`, `SysProcAttr` aliases.
- **Dependencies/integration/risk:** Tight coupling to stdlib `syscall`; low risk, compatibility shim.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_aix_ppc64.s`
- **Purpose:** AIX ppc64 assembly trampolines.
- **Key symbols/config:** `syscall6`/`rawSyscall6` jump into `syscall` package implementations.
- **Dependencies/integration/risk:** Runtime owns real syscall ABI; file must match expected symbol names.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_bsd_386.s`
- **Purpose:** BSD 386 syscall entry trampolines.
- **Key symbols/config:** `Syscall`, `Syscall6`, `Syscall9`, `RawSyscall`, `RawSyscall6` are pure jumps.
- **Dependencies/integration/risk:** Depends on stdlib/runtime syscall contract; minimal local logic.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_bsd_amd64.s`
- **Purpose:** BSD amd64 trampoline layer.
- **Key symbols/config:** Same syscall/RawSyscall jump symbols as other BSD asm files.
- **Dependencies/integration/risk:** ABI correctness delegated to `syscall` package.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_bsd_arm.s`
- **Purpose:** BSD arm syscall trampolines.
- **Key symbols/config:** Branches (`B`) to `syscall` package equivalents.
- **Dependencies/integration/risk:** No local syscall mechanics; symbol wiring risk only.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_bsd_arm64.s`
- **Purpose:** BSD arm64 trampoline layer.
- **Key symbols/config:** Jump wrappers for syscall entrypoints.
- **Dependencies/integration/risk:** Runtime-aware delegation; low logic risk.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_bsd_ppc64.s`
- **Purpose:** BSD ppc64 syscall trampoline definitions.
- **Key symbols/config:** `Syscall*` and `RawSyscall*` jump symbols.
- **Dependencies/integration/risk:** Integration hinges on exact symbol/API parity with `syscall`.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_bsd_riscv64.s`
- **Purpose:** BSD riscv64 syscall trampolines.
- **Key symbols/config:** Jump wrappers only.
- **Dependencies/integration/risk:** Same as other BSD trampoline files.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_linux_386.s`
- **Purpose:** Linux 386 syscall bridge; mostly delegation plus custom `*NoError`.
- **Key symbols/config:** `INVOKE_SYSCALL`=`int 0x80`; custom `SyscallNoError`/`RawSyscallNoError`; extra jumps (`socketcall`, `seek`).
- **Dependencies/integration/risk:** Uses `runtime·enter/exit syscall`; architecture-specific register conventions are brittle.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_linux_amd64.s`
- **Purpose:** Linux amd64 syscall bridge with custom `NoError` variants.
- **Key symbols/config:** `SYSCALL` path, zeroed extra arg regs, runtime enters/exits for non-raw variant.
- **Dependencies/integration/risk:** Correct register mapping (`DI/SI/DX/R10/R8/R9`, trap in `AX`) is critical.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_linux_arm.s`
- **Purpose:** Linux arm syscall bridge.
- **Key symbols/config:** Uses `SWI`; custom `SyscallNoError`/`RawSyscallNoError`; jumps for standard variants.
- **Dependencies/integration/risk:** ARM calling/return conventions must stay exact.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_linux_arm64.s`
- **Purpose:** Linux arm64 syscall bridge.
- **Key symbols/config:** Trap in `R8`, `SVC`; custom no-error routines plus delegated standard routines.
- **Dependencies/integration/risk:** Runtime syscall state transitions only in non-raw path.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_linux_loong64.s`
- **Purpose:** Linux loong64 syscall glue.
- **Key symbols/config:** `SYSCALL`; custom `NoError` paths set unused `r2` to 0.
- **Dependencies/integration/risk:** Register ABI details are architecture-sensitive.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_linux_mips64x.s`
- **Purpose:** Linux mips64/mips64le syscall bridging.
- **Key symbols/config:** Trap id in `R2`; `SyscallNoError` and raw variant implemented.
- **Dependencies/integration/risk:** Must preserve mips64 return-register semantics (`R2`,`R3`).

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_linux_mipsx.s`
- **Purpose:** Linux mips/mipsle syscall bridge.
- **Key symbols/config:** Includes `Syscall9` trampoline and custom no-error wrappers.
- **Dependencies/integration/risk:** 32-bit ABI/register handling is easy to regress.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_linux_ppc64x.s`
- **Purpose:** Linux ppc64/ppc64le no-error syscall implementations.
- **Key symbols/config:** Defines `SyscallNoError`/`RawSyscallNoError` only; invokes `SYSCALL R9`.
- **Dependencies/integration/risk:** Other syscall symbols are expected elsewhere (stdlib/runtime); partial coverage is intentional.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_linux_riscv64.s`
- **Purpose:** Linux riscv64 syscall bridge with custom no-error routines.
- **Key symbols/config:** `ECALL`, trap in `A7`, return in `A0/A1`.
- **Dependencies/integration/risk:** Runtime enter/exit only in non-raw path.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_linux_s390x.s`
- **Purpose:** Linux s390x syscall bridge.
- **Key symbols/config:** `BR` trampolines + explicit no-error syscall implementations.
- **Dependencies/integration/risk:** Correct s390x register setup (`R1` trap, `R2..`) is critical.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_openbsd_mips64.s`
- **Purpose:** OpenBSD mips64 syscall trampolines.
- **Key symbols/config:** Delegates standard/raw syscall entrypoints to `syscall`.
- **Dependencies/integration/risk:** No local syscall logic; symbol compatibility only.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_solaris_amd64.s`
- **Purpose:** Solaris amd64 syscall trampoline wrappers.
- **Key symbols/config:** `sysvicall6` and `rawSysvicall6` jump to `syscall` package.
- **Dependencies/integration/risk:** Runtime/stdlib own actual ABI behavior.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/asm_zos_s390x.s`
- **Purpose:** z/OS s390x low-level runtime/LE interop, errno access, SVC load/unload, safe pointer probes, LE function-call helpers.
- **Key symbols/config:** `initZosLibVec`, `svcCall`, `CallLeFuncWithErr`, `CallLeFuncWithPtrReturn`, `ptrtest`, `safeload`; many PSA/LCA/CAA offsets/macros.
- **Dependencies/integration/risk:** Highly platform-internal and brittle; wrong offsets or stack switching can corrupt runtime state.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/auxv.go`
- **Purpose:** Exposes ELF aux vector through runtime for Go 1.21+ builds.
- **Key symbols/config:** `runtime_getAuxv` via `go:linkname`; validates non-empty/even-length; returns fresh `[2]uintptr` pairs.
- **Dependencies/integration/risk:** Depends on runtime internals and build mode availability; returns `ENOENT`/`EINVAL` on edge cases.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/auxv_unsupported.go`
- **Purpose:** Fallback `Auxv` for pre-Go-1.21 toolchains.
- **Key symbols/config:** Always returns `ENOTSUP`.
- **Dependencies/integration/risk:** Compile-time behavior gate by `!go1.21`.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/bluetooth_linux.go`
- **Purpose:** Linux Bluetooth protocol/channel/socket-level constants.
- **Key symbols/config:** `BTPROTO_*`, `HCI_CHANNEL_*`, `SOL_BLUETOOTH`/`SOL_HCI`/etc.
- **Dependencies/integration/risk:** Constant tables must match kernel UAPI.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/bpxsvc_zos.go`
- **Purpose:** Go wrappers around z/OS BPX callable services (open/stat/chattr/ptrace/quiesce/thread/job metadata).
- **Key symbols/config:** `bpxcall`, `A2e/E2a`, BPX offset constants (`BPX4OPN`, etc.), large struct layouts (`Bpxystat_t`, `Bpxyatt_t`), helpers like `ZosJobname`.
- **Dependencies/integration/risk:** Heavy `unsafe`/packed-structure assumptions, EBCDIC translation, fixed buffer sizes (1024 path), and ABI-size pitfalls.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/bpxsvc_zos.s`
- **Purpose:** Assembly implementation of BPX call gateway and ASCII/EBCDIC converters.
- **Key symbols/config:** `bpxcall`, `A2e`, `E2a`, hardcoded conversion tables and z/OS vector traversal.
- **Dependencies/integration/risk:** Mis-encoded conversion tables or calling convention errors break all higher-level z/OS wrappers.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/cap_freebsd.go`
- **Purpose:** Pure-Go capability rights manipulation for FreeBSD Capsicum.
- **Key symbols/config:** `CapRightsSet/Clear/IsSet/Init/Get/Limit`, version/index helpers (`caprver`, `rightToIndex`).
- **Dependencies/integration/risk:** Correct bitfield/version interpretation is central; explicit defensive checks reduce silent corruption.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/constants.go`
- **Purpose:** Cross-Unix access mode constants.
- **Key symbols/config:** `R_OK`, `W_OK`, `X_OK`.
- **Dependencies/integration/risk:** Shared by wrappers like `Access`/`Faccessat`.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/dev_aix_ppc.go`
- **Purpose:** Device major/minor encode/decode for AIX ppc.
- **Key symbols/config:** `Major`, `Minor`, `Mkdev` with 16-bit split.
- **Dependencies/integration/risk:** Comment says “Linux device number” though file is AIX-specific; study mapping vs AIX headers.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/dev_aix_ppc64.go`
- **Purpose:** Device number conversion for AIX ppc64 encoding.
- **Key symbols/config:** Uses 30-bit major placement + `DEVNO64` high bit marker.
- **Dependencies/integration/risk:** Nontrivial bit layout; mistakes break stat/device handling.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/dev_darwin.go`
- **Purpose:** Darwin `dev_t` major/minor helpers.
- **Key symbols/config:** Major from bits 24..31; minor low 24 bits.
- **Dependencies/integration/risk:** Must match Darwin `sys/types.h` macros.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/dev_dragonfly.go`
- **Purpose:** DragonFlyBSD device number helpers.
- **Key symbols/config:** Major at bits 8..15; minor “cookie” preserving legacy layout.
- **Dependencies/integration/risk:** Cookie semantics differ from simple index-style minors.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/dev_freebsd.go`
- **Purpose:** FreeBSD device number helpers.
- **Key symbols/config:** Same bit behavior as DragonFly in this implementation.
- **Dependencies/integration/risk:** Backward-compat bit preservation is intentional.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/dev_linux.go`
- **Purpose:** Linux/glibc-compatible 64-bit `dev_t` major/minor extraction/composition.
- **Key symbols/config:** Split/join logic across low and high bitfields.
- **Dependencies/integration/risk:** Widely reused in stat tooling; bit math regressions are high impact.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/dev_netbsd.go`
- **Purpose:** NetBSD device number helpers.
- **Key symbols/config:** Major 12-bit area; minor composed from low + high fragments.
- **Dependencies/integration/risk:** Platform-specific layout, not interchangeable with other BSDs.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/dev_openbsd.go`
- **Purpose:** OpenBSD device number helpers.
- **Key symbols/config:** Major 8-bit field; minor combines low byte + shifted high bits.
- **Dependencies/integration/risk:** Encoding differs from NetBSD/FreeBSD.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/dev_zos.go`
- **Purpose:** z/OS device major/minor helpers.
- **Key symbols/config:** 16-bit major + 16-bit minor split.
- **Dependencies/integration/risk:** Bound to `<sys/stat.h>` macro semantics for z/OS.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/dirent.go`
- **Purpose:** Generic directory entry parsing helpers from raw buffers.
- **Key symbols/config:** Endian-aware `readInt*`, `ParseDirent` filtering `"."/".."`.
- **Dependencies/integration/risk:** Depends on per-OS `direntIno/Reclen/Namlen`; malformed buffers handled defensively.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/endian_big.go`
- **Purpose:** Build-time endianness selector for big-endian arch list.
- **Key symbols/config:** `isBigEndian = true`.
- **Dependencies/integration/risk:** Used by raw parsing logic (e.g., `dirent.go`).

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/endian_little.go`
- **Purpose:** Build-time little-endian selector.
- **Key symbols/config:** `isBigEndian = false`.
- **Dependencies/integration/risk:** Complements big-endian variant via build tags.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/env_unix.go`
- **Purpose:** Thin pass-through environment variable APIs.
- **Key symbols/config:** `Getenv`, `Setenv`, `Clearenv`, `Environ`, `Unsetenv`.
- **Dependencies/integration/risk:** Delegates entirely to stdlib `syscall`.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/fcntl.go`
- **Purpose:** Shared `fcntl` wrappers for dragonfly/freebsd/linux/netbsd.
- **Key symbols/config:** `fcntl64Syscall` indirection, `FcntlInt`, `FcntlFlock`.
- **Dependencies/integration/risk:** 32-bit Linux overrides syscall number in separate file.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/fcntl_darwin.go`
- **Purpose:** Darwin-specific `fcntl` convenience wrappers.
- **Key symbols/config:** `FcntlInt`, `FcntlFlock`, `FcntlFstore`.
- **Dependencies/integration/risk:** Pointer-to-int conversions via `unsafe` must match ABI width.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/fcntl_linux_32bit.go`
- **Purpose:** Corrects fcntl syscall id on 32-bit Linux.
- **Key symbols/config:** `init()` sets `fcntl64Syscall = SYS_FCNTL64`.
- **Dependencies/integration/risk:** Prevents struct-size mismatch with `Flock_t`.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/fdset.go`
- **Purpose:** Bit operations for `FdSet` (`select` support).
- **Key symbols/config:** `Set`, `Clear`, `IsSet`, `Zero`, uses `NFDBITS`.
- **Dependencies/integration/risk:** Caller must ensure fd bounds vs `FdSet.Bits` length.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/gccgo.go`
- **Purpose:** syscall entry implementations for gccgo builds without gc asm.
- **Key symbols/config:** `realSyscall*` hooks, `Syscall*` and `RawSyscall*` wrappers with/without scheduler notifications.
- **Dependencies/integration/risk:** Relies on C bridge and gccgo runtime behavior.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/gccgo_c.c`
- **Purpose:** C varargs bridge to libc `syscall` for gccgo.
- **Key symbols/config:** `gccgoRealSyscall`, `gccgoRealSyscallNoError`, errno capture, symbol binding via `GOPKGPATH`.
- **Dependencies/integration/risk:** ABI/symbol naming mismatches can break linking.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/gccgo_linux_amd64.go`
- **Purpose:** gccgo linux/amd64 `gettimeofday` hook.
- **Key symbols/config:** `realGettimeofday` extern; maps negative return to `syscall.GetErrno()`.
- **Dependencies/integration/risk:** Small platform-specific supplement to gccgo path.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/ifreq_linux.go`
- **Purpose:** Type-safe wrapper around Linux `ifreq` union handling.
- **Key symbols/config:** `Ifreq`, `NewIfreq`, `Inet4Addr`/`SetInet4Addr`, `Uint16/Uint32` setters/getters, `ifreqData` for pointer payload ioctls.
- **Dependencies/integration/risk:** Uses `unsafe` and union layout assumptions; validates interface name length and AF_INET family.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/ioctl_linux.go`
- **Purpose:** Linux ioctl helper suite across rtc/ethtool/ptp/watchdog/file clone/dedupe/hid/kcm/loop/ifreq.
- **Key symbols/config:** `IoctlRetInt`, many typed getters/setters, `FdToClockID`, `IoctlFileDedupeRange` marshaling.
- **Dependencies/integration/risk:** Strong dependency on kernel UAPI struct layouts and request constants; buffer packing code is high-risk area.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/ioctl_signed.go`
- **Purpose:** Signed-request ioctl wrappers for AIX/Solaris APIs.
- **Key symbols/config:** `IoctlSet*`, `IoctlGet*`, termios/winsize helpers with `req int`.
- **Dependencies/integration/risk:** Signature split by platform avoids type mismatches.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/ioctl_unsigned.go`
- **Purpose:** Unsigned-request ioctl wrappers for Darwin/BSD/Linux/Hurd.
- **Key symbols/config:** Same helper surface as signed variant but `req uint`.
- **Dependencies/integration/risk:** Prevents cross-platform request-number type bugs.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/ioctl_zos.go`
- **Purpose:** z/OS ioctl wrappers with special termios handling.
- **Key symbols/config:** `IoctlSetTermios` delegates to `Tcsetattr` for `TCSETS*`; `IoctlGetTermios` validates `TCGETS`.
- **Dependencies/integration/risk:** Uses `runtime.KeepAlive`; stricter req validation returns `ENOSYS` for unsupported requests.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/mkall.sh`
- **Purpose:** Main generation orchestrator script (`mksyscall`, `mkerrors`, `mksysnum`, godefs, asm generation).
- **Key symbols/config:** GOOS/GOARCH case matrix; Linux path enforces Docker generation; `-n` dry run; `-syscalls` regen from file headers.
- **Dependencies/integration/risk:** Central build glue; stale per-OS URLs/flags or wrong host env causes bad generated code.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/mkerrors.sh`
- **Purpose:** Generates constants, errno/signal typed constants, and text lookup tables.
- **Key symbols/config:** Massive include templates per OS, regex-based define filtering, temporary `_const.go/_errors.c` pipeline.
- **Dependencies/integration/risk:** Highly sensitive to compiler headers and regex drift; Linux path intentionally blocked outside Docker mode.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/mmap_nomremap.go`
- **Purpose:** Initializes standard `mmapper` for platforms without `mremap`.
- **Key symbols/config:** Global `mapper` with `active` map and `mmap`/`munmap` funcs.
- **Dependencies/integration/risk:** Integrates with shared mmap lifecycle tracking.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/mremap.go`
- **Purpose:** Linux/NetBSD `mremap` support layered onto `mmapper`.
- **Key symbols/config:** `mremapMmapper`, `Mremap`, `MremapPtr`, flag checks (`mremapFixed`, `mremapDontunmap`), active-map remap bookkeeping.
- **Dependencies/integration/risk:** Unsafe pointer/slice reconstruction and active-map invariants are correctness-critical.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/pagesize_unix.go`
- **Purpose:** Exposes runtime page size via syscall package.
- **Key symbols/config:** `Getpagesize()` passthrough.
- **Dependencies/integration/risk:** Low risk utility shim.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/pledge_openbsd.go`
- **Purpose:** OpenBSD `pledge(2)` wrappers plus runtime version gate.
- **Key symbols/config:** `Pledge`, `PledgePromises`, `PledgeExecpromises`, `majmin`, `pledgeAvailable`.
- **Dependencies/integration/risk:** Version parsing assumes `Utsname.Release` digit positions; rejects <6.4.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/ptrace_darwin.go`
- **Purpose:** Darwin ptrace wrapper forwarding to generated `ptrace1`.
- **Key symbols/config:** `ptrace(...)` direct pass-through.
- **Dependencies/integration/risk:** Enabled only on darwin and not iOS.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/ptrace_ios.go`
- **Purpose:** iOS ptrace stub.
- **Key symbols/config:** `ptrace` always `ENOTSUP`.
- **Dependencies/integration/risk:** Prevents unsupported debugging syscall use on iOS.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/race.go`
- **Purpose:** Race-detector enabled hooks for selected OSes.
- **Key symbols/config:** `raceenabled=true`; wrappers into `runtime.Race*`.
- **Dependencies/integration/risk:** Used to annotate syscall buffer access ordering.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/race0.go`
- **Purpose:** No-op race hooks for non-race builds/other OSes.
- **Key symbols/config:** `raceenabled=false`; empty hook funcs.
- **Dependencies/integration/risk:** Keeps shared code compile-compatible without race runtime.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/readdirent_getdents.go`
- **Purpose:** `ReadDirent` implementation via `Getdents`.
- **Key symbols/config:** One-line forwarding on getdents-capable OSes.
- **Dependencies/integration/risk:** Couples with per-OS `Getdents` wrappers.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/readdirent_getdirentries.go`
- **Purpose:** `ReadDirent` implementation via `Getdirentries` (darwin/zos).
- **Key symbols/config:** Allocates non-nil `basep` pointer to satisfy syscall contract.
- **Dependencies/integration/risk:** Notes uncertainty/TODO around base pointer semantics.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/sockcmsg_dragonfly.go`
- **Purpose:** DragonFly-specific control-message alignment logic.
- **Key symbols/config:** `cmsgAlignOf` with runtime ABI-version check.
- **Dependencies/integration/risk:** Depends on `_dragonflyABIChangeVersion` and `supportsABI`.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/sockcmsg_linux.go`
- **Purpose:** Linux helpers for socket ancillary data (credentials, pktinfo, original dst addr).
- **Key symbols/config:** `UnixCredentials`, `ParseUnixCredentials`, `PktInfo4/6`, `ParseOrigDstAddr`.
- **Dependencies/integration/risk:** Assumes correct control-message type/level and raw sockaddr decoding.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/sockcmsg_unix.go`
- **Purpose:** Cross-Unix core ancillary-message utilities.
- **Key symbols/config:** `CmsgLen`, `CmsgSpace`, `ParseSocketControlMessage`, `UnixRights`, `ParseUnixRights`.
- **Dependencies/integration/risk:** Alignment and header length validation prevent malformed buffer misuse.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/sockcmsg_unix_other.go`
- **Purpose:** Non-DragonFly cmsg alignment policy by OS/arch.
- **Key symbols/config:** `cmsgAlignOf` switch for AIX/Darwin/NetBSD/OpenBSD/zOS specifics.
- **Dependencies/integration/risk:** Runtime GOOS/GOARCH conditions encode kernel ABI quirks; easy place for subtle regressions.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/sockcmsg_zos.go`
- **Purpose:** z/OS socket control helpers (credentials and pktinfo).
- **Key symbols/config:** Mirrors Linux helper surface without orig-dst parser.
- **Dependencies/integration/risk:** Relies on z/OS-aligned `Cmsghdr` behavior from shared cmsg code.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/symaddr_zos_s390x.s`
- **Purpose:** Exposes addresses of selected function symbols for z/OS fixup/indirection.
- **Key symbols/config:** `getPipe2Addr`, `get_FlockAddr`, `get_GetxattrAddr`, etc.
- **Dependencies/integration/risk:** Symbol-address plumbing is fragile but isolates fixup logic.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall.go`
- **Purpose:** Package-level base utilities and docs for `unix`.
- **Key symbols/config:** CString conversion helpers (`ByteSliceFromString`, `BytePtrFromString`, `BytePtrToString`), `_zero` sentinel pointer.
- **Dependencies/integration/risk:** Fundamental helpers used across many wrappers; NUL handling safeguards are important.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_aix.go`
- **Purpose:** AIX syscall wrappers, socket/address conversions, wait semantics, and large `//sys` declaration surface.
- **Key symbols/config:** Wrapped helpers (`Utimes*`, `Getgroups`, `Accept`, `Wait4`, `Pipe`, `Poll`, `Unmount`), `WaitStatus` methods, `anyToSockaddr`.
- **Dependencies/integration/risk:** Mixes generated stubs with hand-written behavior; ERESTART loop in `Wait4` and AIX-specific socket quirks are key study points.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_aix_ppc.go`
- **Purpose:** AIX/ppc arch-width adaptations and syscall bindings.
- **Key symbols/config:** `Getrlimit` alias to `getrlimit64`, `Seek` to `lseek64`, `mmap`, struct setter widths, `Fstat*` wrappers.
- **Dependencies/integration/risk:** 32-bit field widths require exact setter semantics.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_aix_ppc64.go`
- **Purpose:** AIX/ppc64 arch-specific syscall and struct fixups.
- **Key symbols/config:** `mmap64`, setters, `fixStatTimFields` correcting `Timespec` nanoseconds layout mismatch.
- **Dependencies/integration/risk:** `fixStatTimFields` is a critical compatibility workaround.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_bsd.go`
- **Purpose:** Shared BSD syscall wrappers and utilities (sockets, wait, sysctl, time, poll, mmap-related syscalls).
- **Key symbols/config:** `WaitStatus`, sockaddr conversions, `Accept/Getsockname`, `sysctlmib`/`Sysctl*`, `Utimes*`, `Poll`, `Kevent`.
- **Dependencies/integration/risk:** Central BSD abstraction layer; many per-OS files depend on these shared behaviors.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_darwin.go`
- **Purpose:** Darwin-specific wrappers, structs, and syscall surface (dir iteration emulation, xattr wrappers, ctl/vsock sockets, sendfile, uname, vectored I/O helpers).
- **Key symbols/config:** `Getdirentries` via `fdopendir/readdir_r`, `SockaddrCtl`, `SockaddrVM`, `nametomib`, xattr helpers, `Connectx`, `Readv/Writev` race hooks.
- **Dependencies/integration/risk:** Heavy platform special-casing; pointer/offset logic and fallback emulation paths are major study areas.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_darwin_amd64.go`
- **Purpose:** Darwin amd64 arch bindings and type-width setters.
- **Key symbols/config:** `SetKevent`, `SetLen` methods, `Syscall9` declaration, `//sys` mappings to `*64` syscall numbers.
- **Dependencies/integration/risk:** Must track amd64 Darwin syscall numbering/ABI.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_darwin_arm64.go`
- **Purpose:** Darwin arm64 arch bindings.
- **Key symbols/config:** Same setter helpers + `Syscall9` declaration + arm64-specific `//sys` mappings.
- **Dependencies/integration/risk:** Separate syscall ids/signatures from amd64 despite similar helper logic.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_darwin_libSystem.go`
- **Purpose:** Bridges `unix` package to runtime-provided Darwin libc syscall trampolines.
- **Key symbols/config:** `syscall_syscall*` declarations and `go:linkname` bindings into `syscall` internals.
- **Dependencies/integration/risk:** Relies on non-public runtime/syscall symbols; high coupling risk across Go versions.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_dragonfly.go`
- **Purpose:** DragonFly-specific wrappers, ABI-version gating, and syscall declarations.
- **Key symbols/config:** `supportsABI`, dirent field logic, `Pipe/Pipe2`, `pread/pwrite` wrappers via `extp*`, `Accept4`, `Uname`, `Dup3`, large `//sys` list.
- **Dependencies/integration/risk:** Runtime `kern.osreldate` behavior and DragonFly ABI shifts directly influence socket/cmsg correctness.

## `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/syscall_dragonfly_amd64.go`
- **Purpose:** DragonFly amd64 arch-specific setters and `sendfile` implementation.
- **Key symbols/config:** `setTimespec`, `setTimeval`, `SetKevent`, `SetLen` helpers, `Syscall9`, custom `sendfile` syscall invocation.
- **Dependencies/integration/risk:** Raw `Syscall9` usage and `writtenOut` handling must match kernel contract.

