# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_freebsd_riscv64.go

Source group: `group-028131-dd769b86eebd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_freebsd_riscv64.go`
- **Purpose:** Auto-generated ABI map for `freebsd/riscv64` (`//go:build riscv64 && freebsd`) in `golang.org/x/sys/unix`.
- **Important symbols/config:** Core size constants (`SizeofPtr`, etc.), syscall-facing structs (`Stat_t`, `Statfs_t`, `Msghdr`, `Kevent_t`, `Termios`, `PtraceLwpInfoStruct`, `Reg`, `FpReg`), and FreeBSD routing/BPF/socket layouts.
- **Dependencies/integration role:** Consumed by higher-level unix syscall wrappers; exact field order/width guarantees safe marshaling between Go and kernel C ABI.
- **Risks/study notes:** Generated file (`DO NOT EDIT`); any manual change breaks ABI. FreeBSD-only details (`if_msghdr` variants, `caprights`, ptrace siginfo layout) are portability hotspots.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux_386.go`
- **Purpose:** Linux 32-bit x86 ABI type definitions for `x/sys/unix`.
- **Important symbols/config:** 32-bit time/ptr model (`Timespec.Sec int32`), `Stat_t`/`Msghdr`/`Sigset_t` layouts, ptrace regs (`Eax/Eip/...`), taskstats, crypto stats/report structs.
- **Dependencies/integration role:** Backing structs/constants for Linux syscalls and ioctl payloads on `386`.
- **Risks/study notes:** 32-bit truncation and struct padding are critical; compare against amd64 before cross-arch refactors.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux_amd64.go`
- **Purpose:** Linux amd64 ABI definitions.
- **Important symbols/config:** 64-bit time/pointer model, amd64 register set in `PtraceRegs`, large syscall payload structs (`Taskstats`, crypto*, `SysvShmDesc`), socket/message structs with 64-bit lengths.
- **Dependencies/integration role:** Primary Linux desktop/server target; these layouts underpin most unix package syscall calls on amd64.
- **Risks/study notes:** Padding fields (`_`) are intentional ABI guards; don’t simplify/remove in generated outputs.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux_arm.go`
- **Purpose:** Linux 32-bit ARM ABI mappings.
- **Important symbols/config:** 32-bit sizes, ARM-specific `PtraceRegs` (`Uregs [18]uint32`), ARM `EpollEvent` shape (`PadFd`), mixed signed/unsigned byte arrays across structs.
- **Dependencies/integration role:** Enables correct syscall argument/result packing for ARM builds.
- **Risks/study notes:** Watch ARM-vs-x86 differences in `Stat_t`, `Flock_t`, and epoll/event structs when writing arch-generic code.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux_arm64.go`
- **Purpose:** Linux AArch64 ABI definitions.
- **Important symbols/config:** 64-bit sizes, AArch64 ptrace register bank (`Regs [31]uint64`), 64-bit `Msghdr/Cmsghdr`, large task/crypto structures.
- **Dependencies/integration role:** Used by unix syscall wrappers on arm64 platforms.
- **Risks/study notes:** Similar to amd64 but not identical (`Stat_t`, `LoopInfo` field widths differ); avoid assuming amd64 binary layout equivalence.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux_loong64.go`
- **Purpose:** Linux loong64 ABI map.
- **Important symbols/config:** 64-bit base types, LoongArch `PtraceRegs` (`Era`, `Badv`, `Orig_a0`), standard Linux syscall payload structs.
- **Dependencies/integration role:** Arch-enables unix package for loong64 kernel interfaces.
- **Risks/study notes:** Newer architecture with less ecosystem coverage; regression risk is mostly from stale generated definitions vs kernel headers.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux_mips.go`
- **Purpose:** Linux 32-bit MIPS ABI definitions.
- **Important symbols/config:** MIPS-specific `Stat_t` padding blocks, `_C__NSIG = 0x80`, signal mode constants differ (`SIG_BLOCK=1`...), `BLKPG` and `PIDFD_NONBLOCK` values differ from mainstream arches.
- **Dependencies/integration role:** Required for correct syscall/ioctl marshaling on mips big-endian 32-bit.
- **Risks/study notes:** Endianness and unusual bitmask ordering (`CBitFieldMaskBit*` reversed) are key audit points.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux_mips64.go`
- **Purpose:** Linux 64-bit MIPS (big-endian) ABI definitions.
- **Important symbols/config:** 64-bit core sizes, MIPS64 ptrace layout, `_C__NSIG=0x80`, big-endian-oriented bitfield mask order, arch-specific `BLKPG/PPS/PIDFD` constants.
- **Dependencies/integration role:** Linux syscall structure contract for mips64 builds.
- **Risks/study notes:** Don’t reuse mips64le assumptions; endian-specific constants and bit semantics can diverge.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux_mips64le.go`
- **Purpose:** Linux 64-bit MIPS little-endian ABI file.
- **Important symbols/config:** Similar symbol set to mips64 but little-endian bitfield mask ordering, matching 64-bit struct forms.
- **Dependencies/integration role:** Provides little-endian mips64 syscall payload correctness.
- **Risks/study notes:** Closely compare with `mips64` and `mipsle`; same struct names, different binary semantics.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux_mipsle.go`
- **Purpose:** Linux 32-bit MIPS little-endian ABI definitions.
- **Important symbols/config:** 32-bit times/pointers, mipsle-specific `Stat_t` padding, `SysvShmDesc` high/low timestamp split fields, `PIDFD_NONBLOCK=0x800`.
- **Dependencies/integration role:** 32-bit little-endian MIPS syscall bridge for unix package.
- **Risks/study notes:** Timestamp split fields and padding-heavy structs are easy serialization failure points.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux_ppc.go`
- **Purpose:** Linux 32-bit PowerPC ABI mappings.
- **Important symbols/config:** PPC ptrace GPR layout, 32-bit fundamental sizes, big-endian-like bitmask ordering, `Termios` ordering (`Cc` before `Line`).
- **Dependencies/integration role:** Powers syscall/ioctl marshaling on ppc.
- **Risks/study notes:** Field-order differences vs arm/386/amd64 are subtle but ABI-critical.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux_ppc64.go`
- **Purpose:** Linux ppc64 (big-endian) ABI file.
- **Important symbols/config:** 64-bit core types, ppc64 ptrace regs incl. `Softe`, standard Linux large structs, big-endian bitfield mask ordering.
- **Dependencies/integration role:** Ensures kernel ABI compliance for ppc64 unix syscalls.
- **Risks/study notes:** Compare with ppc64le for endian-related constant/bitmask interpretation changes.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux_ppc64le.go`
- **Purpose:** Linux ppc64le ABI definitions.
- **Important symbols/config:** Similar to ppc64 but little-endian bitmask ordering; same major syscall structs and 64-bit widths.
- **Dependencies/integration role:** Used by little-endian PowerPC builds for syscall struct correctness.
- **Risks/study notes:** Endianness-sensitive parsing of masks/flags is the main trap when sharing code with ppc64.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux_riscv64.go`
- **Purpose:** Linux riscv64 ABI map.
- **Important symbols/config:** riscv64 `PtraceRegs`, standard Linux structs, plus unique `RISCVHWProbePairs` and many `RISCV_HWPROBE_*` constants for CPU capability probing.
- **Dependencies/integration role:** Enables both generic syscalls and RISC-V capability discovery interfaces.
- **Risks/study notes:** `riscv_hwprobe` constants are fast-moving kernel surface area; regenerate from headers when upgrading vendored x/sys.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux_s390x.go`
- **Purpose:** Linux s390x ABI definitions.
- **Important symbols/config:** s390x-specific ptrace structures (`PtracePsw`, `PtraceFpregs`, `PtracePer`), unusual `FADV_DONTNEED/NOREUSE` values (`0x6/0x7`), `Statfs_t` uses `uint32` for some fields.
- **Dependencies/integration role:** Critical for syscall/ptrace correctness on IBM Z architecture.
- **Risks/study notes:** Do not assume generic Linux constants; s390x has notable value/layout exceptions.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_linux_sparc64.go`
- **Purpose:** Linux sparc64 ABI type bindings.
- **Important symbols/config:** `Timeval` shape differs (`Usec int32` + pad), sparc64 ptrace regs (`Tstate/Tpc/Tnpc`), different `OPEN_TREE_CLOEXEC`, `POLLRDHUP`, signal mask constants.
- **Dependencies/integration role:** Sparc64 syscall ABI shim for unix package.
- **Risks/study notes:** Constant-value drift vs other Linux arches is high; avoid hardcoding shared values outside these generated files.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_netbsd_386.go`
- **Purpose:** NetBSD 386 ABI mappings.
- **Important symbols/config:** NetBSD-specific filesystem/network/routing/BPF structs (`Statvfs_t`, `IfMsghdr`, `RtMsghdr`, `BpfHdr`), `Statfs_t` intentionally placeholder `[0]byte`.
- **Dependencies/integration role:** Supplies NetBSD syscall and ioctl payload layouts for 32-bit x86.
- **Risks/study notes:** `Statvfs_t` (not `Statfs_t`) is the real FS stat payload; this distinction matters in portability code.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_netbsd_amd64.go`
- **Purpose:** NetBSD amd64 ABI type definitions.
- **Important symbols/config:** 64-bit pointer/long, padded `Msghdr`/`BpfProgram` forms, same NetBSD routing/BPF/sysctl structures with 64-bit widths.
- **Dependencies/integration role:** NetBSD amd64 syscall marshaling contract.
- **Risks/study notes:** NetBSD structs include explicit padding for ABI alignment; removing/ignoring pads breaks binary compatibility.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_netbsd_arm.go`
- **Purpose:** NetBSD ARM (32-bit) ABI map.
- **Important symbols/config:** 32-bit base sizes but many 64-bit counters, padded timespec/timeval, NetBSD route/BPF/sysctl/UVM structs.
- **Dependencies/integration role:** Ensures ARM NetBSD unix calls use correct binary layouts.
- **Risks/study notes:** `Spare` field widths in `Statvfs_t` differ from other NetBSD arches; field-width assumptions are dangerous.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_netbsd_arm64.go`
- **Purpose:** NetBSD arm64 ABI definitions.
- **Important symbols/config:** 64-bit forms of NetBSD core structs, padded `Msghdr` and BPF structs, full UVM/kernel info structures.
- **Dependencies/integration role:** Arm64 NetBSD backend for unix package syscalls/ioctls.
- **Risks/study notes:** Mostly parallel to netbsd/amd64; still verify padding and scalar widths before sharing unsafe conversions.

### `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/ztypes_openbsd_386.go`
- **Purpose:** OpenBSD 386 ABI definitions.
- **Important symbols/config:** OpenBSD-specific `Statfs_t`, routing message structs, BPF headers, `Sigset_t uint32`, distinct `AT_*` values and kernel stat structures (`Uvmexp`).
- **Dependencies/integration role:** Provides OpenBSD-specific syscall/data ABI for unix package on 32-bit x86.
- **Risks/study notes:** OpenBSD diverges strongly from Linux/NetBSD in constants and struct families; portability code should isolate per-OS handling rather than share logic.

