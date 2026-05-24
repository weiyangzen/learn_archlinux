# Research: sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_freebsd_riscv64.go

Source group: `group-034323-3e409db707ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_freebsd_riscv64.go`
- **Purpose:** Generated FreeBSD/RISC-V64 ABI map for `golang.org/x/sys/unix`; defines Go struct layouts/constants matching kernel C types.
- **Important symbols/config:** `//go:build riscv64 && freebsd`; core ABI sizes (`SizeofPtr=8`, etc.); FreeBSD-heavy types (`Stat_t`, `Statfs_t`, `Kevent_t`, BPF structs, routing/interface message structs); RISC-V register/ptrace types (`Reg`, `FpReg`, `PtraceLwpInfoStruct`).
- **Dependencies/integration:** Used by higher-level syscall wrappers in the same package for binary-safe marshaling; references package-shared types like `TIPCServiceRange`-style peers are absent here, but relies on `unix` package conventions.
- **Risks:** Kernel/header drift breaks field offsets; mixed signedness (`int8` names/paths) and padding fields are easy to misuse; generated file must not be edited manually.
- **Study notes:** Treat as platform contract; compare against FreeBSD kernel headers when debugging ptrace/netroute/BPF issues.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_linux_386.go`
- **Purpose:** Linux i386 ABI bindings for syscall struct layouts.
- **Important symbols/config:** `//go:build 386 && linux`; 32-bit time/pointer model (`Time_t`, `Timespec`, `Iovec.Len uint32`); large `Taskstats`; many crypto/report structs; i386 `PtraceRegs`.
- **Dependencies/integration:** Drives how `unix` syscall wrappers pack/unpack data for 32-bit containers/hosts.
- **Risks:** 32-bit truncation, time-size assumptions, and padding-sensitive structs (`Stat_t`, `SysvShmDesc`) can cause subtle bugs.
- **Study notes:** Use as 32-bit reference baseline; compare with amd64 for width/padding deltas.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_linux_amd64.go`
- **Purpose:** Linux amd64 ABI definitions (common 64-bit baseline in this vendor tree).
- **Important symbols/config:** `//go:build amd64 && linux`; 64-bit widths across `Time_t`, `Iovec`, `Cmsghdr`, `Statfs_t`; x86_64 `PtraceRegs`; wide `Taskstats`/crypto structs.
- **Dependencies/integration:** Primary layout source for most Linux x86_64 syscall marshalling in Moby’s vendored `x/sys/unix`.
- **Risks:** Any mismatch with running kernel headers breaks ioctl/netlink/ptrace interactions; alignment fields (`_`) are semantically significant.
- **Study notes:** Use as canonical comparison target for other Linux arch files.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_linux_arm.go`
- **Purpose:** Linux 32-bit ARM ABI map.
- **Important symbols/config:** `//go:build arm && linux`; 32-bit pointer/long; ARM-specific `PtraceRegs` (`Uregs [18]uint32`); `EpollEvent` includes `PadFd/Fd/Pad`.
- **Dependencies/integration:** Ensures correct struct encoding for ARM syscall/ioctl paths.
- **Risks:** 32-bit struct packing and high/low split fields in SysV SHM descriptors are error-prone.
- **Study notes:** Check differences vs linux_386 when debugging ARM-only behavior.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_linux_arm64.go`
- **Purpose:** Linux ARM64 ABI definitions.
- **Important symbols/config:** `//go:build arm64 && linux`; 64-bit model; ARM64 `PtraceRegs` (`Regs[31], Sp, Pc, Pstate`); `EpollEvent` has padded layout.
- **Dependencies/integration:** Used by ARM64 syscall wrappers in `unix`.
- **Risks:** Layout drift in ptrace/sysvipc and ioctl structs can silently corrupt data.
- **Study notes:** Very close to amd64 patterns, but verify arch-specific ptrace/register semantics.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_linux_loong64.go`
- **Purpose:** Linux LoongArch64 ABI map.
- **Important symbols/config:** `//go:build loong64 && linux`; LoongArch `PtraceRegs` (`Regs`, `Orig_a0`, `Era`, `Badv`); 64-bit struct widths.
- **Dependencies/integration:** Enables syscall compatibility on loong64 targets.
- **Risks:** Newer architecture increases chance of kernel/userspace ABI evolution.
- **Study notes:** Validate ioctl/ptrace constants against loong64 kernel releases when issues appear.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_linux_mips.go`
- **Purpose:** Linux 32-bit MIPS ABI bindings.
- **Important symbols/config:** `//go:build mips && linux`; `_C__NSIG=0x80`; signal mode constants differ (`SIG_BLOCK=1` etc.); reversed `CBitFieldMaskBit*` ordering (big-endian effect); `BLKPG=0x20001269`; `PIDFD_NONBLOCK=0x80`.
- **Dependencies/integration:** Supports MIPS big-endian syscall/ioctl layouts.
- **Risks:** Endianness and nonstandard constant values are high-risk for portability assumptions.
- **Study notes:** Do not reuse x86 expectations for signal/bitmask/ioctl constants on MIPS.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_linux_mips64.go`
- **Purpose:** Linux MIPS64 (big-endian) ABI map.
- **Important symbols/config:** 64-bit widths; `_C__NSIG=0x80`; big-endian-style reversed bitmask constants; `BLKPG=0x20001269`; `PIDFD_NONBLOCK=0x80`.
- **Dependencies/integration:** Used for MIPS64 syscall marshaling.
- **Risks:** BE ordering + arch-specific constants can break generic code paths.
- **Study notes:** Compare with `mips64le` before diagnosing cross-endian regressions.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_linux_mips64le.go`
- **Purpose:** Linux MIPS64 little-endian ABI definitions.
- **Important symbols/config:** Similar to mips64, but little-endian bitmask ordering (`Bit0=0x1` ascending).
- **Dependencies/integration:** Enables LE MIPS64 syscall/ioctl compatibility.
- **Risks:** Easy to mix up with BE variant; constants differ despite similar struct sets.
- **Study notes:** Endianness is the key discriminator; verify target GOARCH/GOOS at build time.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_linux_mipsle.go`
- **Purpose:** Linux 32-bit MIPS little-endian ABI map.
- **Important symbols/config:** 32-bit widths; `_C__NSIG=0x80`; signal constants `1/2/3`; `BLKPG=0x20001269`; `PIDFD_NONBLOCK=0x800`; little-endian bitmask ordering.
- **Dependencies/integration:** 32-bit LE MIPS syscall layout source.
- **Risks:** 32-bit truncation + SysV IPC/SHM split fields and MIPS-specific constants.
- **Study notes:** Distinguish from `mips` (BE) for bitmask/constant behavior.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_linux_ppc.go`
- **Purpose:** Linux 32-bit PowerPC ABI definitions.
- **Important symbols/config:** `//go:build ppc && linux`; 32-bit pointers; PPC `PtraceRegs`; big-endian-style reversed `CBitFieldMaskBit*`.
- **Dependencies/integration:** Marshaling definitions for ppc syscall paths.
- **Risks:** BE assumptions, 32-bit width, and struct padding in ioctl/path-sensitive structs.
- **Study notes:** Check against ppc64/ppc64le for endian and width differences.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_linux_ppc64.go`
- **Purpose:** Linux PPC64 (big-endian) ABI map.
- **Important symbols/config:** 64-bit widths; PPC64 `PtraceRegs`; reversed bitmask constants consistent with BE representation.
- **Dependencies/integration:** Used for ppc64 syscall marshaling.
- **Risks:** BE bitmask interpretation and non-x86 defaults in low-level flags.
- **Study notes:** Compare with `ppc64le` for endian-only vs structural changes.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_linux_ppc64le.go`
- **Purpose:** Linux PPC64 little-endian ABI definitions.
- **Important symbols/config:** Struct set mirrors ppc64, but bitmask constants use ascending LE order (`Bit0=0x1`); same 64-bit widths.
- **Dependencies/integration:** Layout source for ppc64le syscall/ioctl use.
- **Risks:** Confusing ppc64 vs ppc64le can break bit-level operations.
- **Study notes:** Treat endian selection as first debugging checkpoint.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_linux_riscv64.go`
- **Purpose:** Linux RISC-V64 ABI definitions.
- **Important symbols/config:** RISC-V `PtraceRegs`; includes `RISCVHWProbePairs` and extensive `RISCV_HWPROBE_*` constants (vendor/arch/ext capability probing).
- **Dependencies/integration:** Supports both normal syscall marshaling and RISC-V capability discovery APIs.
- **Risks:** Rapidly evolving ISA extension flags may outpace vendored constants.
- **Study notes:** Hardware probe constants are unique and important for feature-gated runtime behavior.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_linux_s390x.go`
- **Purpose:** Linux s390x ABI map.
- **Important symbols/config:** s390x-specific ptrace substructures (`PtracePsw`, `PtraceFpregs`, `PtracePer`); unusual `FADV_DONTNEED=0x6`, `FADV_NOREUSE=0x7`; BE-style bitmask ordering.
- **Dependencies/integration:** Needed for s390x ptrace/debug, networking, and ioctl correctness.
- **Risks:** Nonstandard advice constants and complex ptrace packing increase portability risk.
- **Study notes:** Validate any reused generic constants on s390x explicitly.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_linux_sparc64.go`
- **Purpose:** Linux SPARC64 ABI definitions.
- **Important symbols/config:** `Timeval.Usec` is `int32` with padding; SPARC-specific constants differ (`OPEN_TREE_CLOEXEC=0x400000`, `POLLRDHUP=0x800`, `SIG_*` as bit flags, `PIDFD_NONBLOCK=0x4000`); `PtraceRegs` uses SPARC register model.
- **Dependencies/integration:** Drives correct syscall/ioctl behavior on sparc64.
- **Risks:** Constant mismatches are likely if code assumes x86 values.
- **Study notes:** SPARC has multiple notable flag/value divergences; audit constant use carefully.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_netbsd_386.go`
- **Purpose:** NetBSD i386 ABI struct/constant mapping.
- **Important symbols/config:** NetBSD-specific families (`Statvfs_t`, route/if message structs, `Uvmexp`, `Sysctlnode`); 32-bit `Iovec`, `Msghdr`, `BpfTimeval`.
- **Dependencies/integration:** Provides NetBSD-386 marshaling for filesystem, networking, bpf, and sysctl/sysinfo calls.
- **Risks:** Large legacy structs (`Uvmexp`, `Statvfs_t`) are padding-sensitive; some placeholder types (`Statfs_t [0]byte`) indicate API transitions.
- **Study notes:** NetBSD uses `Statvfs_t` heavily; do not assume Linux/OpenBSD filesystem stat layouts.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_netbsd_amd64.go`
- **Purpose:** NetBSD amd64 ABI map.
- **Important symbols/config:** 64-bit widths and added padding in `Timeval`, `Msghdr`, BPF structs; same NetBSD subsystems as 386 (`Uvmexp`, routing, bpf, sysctl).
- **Dependencies/integration:** Marshaling layer for NetBSD amd64 syscalls.
- **Risks:** Cross-arch NetBSD differences are mostly padding/field width; unsafe casts are dangerous.
- **Study notes:** Compare with netbsd_386 for alignment changes before debugging binary protocol issues.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_netbsd_arm.go`
- **Purpose:** NetBSD ARM (32-bit) ABI definitions.
- **Important symbols/config:** 32-bit pointer model with explicit padding in time/stat/msghdr structs; NetBSD route/if/bpf/sysctl types included.
- **Dependencies/integration:** Enables NetBSD/arm syscall packing in `unix`.
- **Risks:** ARM alignment/padding can differ from i386 despite same pointer width.
- **Study notes:** Treat padding fields (`Pad_cgo_*`) as part of ABI contract, not optional noise.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_netbsd_arm64.go`
- **Purpose:** NetBSD ARM64 ABI map.
- **Important symbols/config:** 64-bit widths/padding similar to netbsd_amd64; includes same NetBSD-specific kernel data structs.
- **Dependencies/integration:** Syscall marshaling support for NetBSD arm64 targets.
- **Risks:** Subtle field-size differences vs arm (32-bit) especially `Iovec`, `Msghdr`, BPF timeval.
- **Study notes:** For NetBSD arm-family bugs, first separate 32-bit vs 64-bit behavior.

### FILE: `sources/virtualization-containers/moby/vendor/golang.org/x/sys/unix/ztypes_openbsd_386.go`
- **Purpose:** OpenBSD i386 ABI definitions for `unix`.
- **Important symbols/config:** OpenBSD-specific `Statfs_t` shape (mount info blobs), routing/interface message structs, BPF header fields (`Ifidx`, `Flowid`, `Drops`), `Sigset_t uint32`, OpenBSD `AT_*` values (`1/2/4/8` style).
- **Dependencies/integration:** Required for OpenBSD syscall/bpf/network stack interoperability.
- **Risks:** OpenBSD constants/structs diverge from Linux/NetBSD; reusing foreign assumptions will fail.
- **Study notes:** OpenBSD files encode many OS-specific semantics; treat them as independent ABI, not a BSD minor variant.

