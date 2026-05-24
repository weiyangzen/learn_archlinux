# Research: sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/ztypes_freebsd_riscv64.go

Source group: `group-035870-92d41d15335e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `ztypes_freebsd_riscv64.go`
- **Purpose:** Generated FreeBSD/riscv64 ABI mirror for `golang.org/x/sys/unix`; defines syscall-facing structs/constants.
- **Key symbols/config:** `//go:build riscv64 && freebsd`, core FS/socket/process types (`Stat_t`, `Statfs_t`, `Msghdr`, `Kevent_t`, `PtraceLwpInfoStruct`, `Reg`, `FpReg`), many `Sizeof*` constants.
- **Dependencies:** Generated from `types_freebsd.go` via `cgo -godefs` + `mkpost.go`; consumed by higher-level unix syscall wrappers.
- **Integration role:** Ensures Go struct layout matches FreeBSD kernel/userspace ABI on riscv64.
- **Risks/study notes:** Do not hand-edit; watch padding/reserved fields and FreeBSD-specific message/header structs (`IfMsghdr`, `RtMsghdr`, BPF, capsicum-related types).

### `ztypes_linux_386.go`
- **Purpose:** Linux i386 ABI type map for unix syscalls.
- **Key symbols/config:** `//go:build 386 && linux`; 32-bit widths (`SizeofPtr=4`, `Time_t int32`), `PtraceRegs`, `Sigset_t`, `Taskstats`, `Statfs_t`, crypto report/stat structs.
- **Dependencies:** Generated from `linux/types.go` toolchain recipe in header.
- **Integration role:** Provides exact i386 packing for file/socket/signal/netlink/ioctl structures.
- **Risks/study notes:** 32-bit time/length fields and padding are easy sources of subtle bugs; compare with amd64 before assuming field sizes.

### `ztypes_linux_amd64.go`
- **Purpose:** Linux amd64 ABI definitions for unix package.
- **Key symbols/config:** `//go:build amd64 && linux`; 64-bit pointer/long, amd64 `PtraceRegs`, `Msghdr`/`Cmsghdr` 64-bit lengths, `Taskstats`, `SysvIpcPerm`, crypto/ioctl structs.
- **Dependencies:** Generated from Linux headers through `godefs`.
- **Integration role:** Baseline x86_64 syscall memory layout used by most Linux builds.
- **Risks/study notes:** Many fields differ from 32-bit variants only by width/padding; avoid cross-arch struct reuse assumptions.

### `ztypes_linux_arm.go`
- **Purpose:** Linux 32-bit ARM ABI map.
- **Key symbols/config:** `//go:build arm && linux`; 32-bit scalar sizes, ARM-specific `PtraceRegs` (`Uregs [18]uint32`), ARM epoll layout (`PadFd`), 32-bit `Time_t`.
- **Dependencies:** Auto-generated from Linux ARM headers.
- **Integration role:** Correct marshalling for ARM syscalls and ioctls.
- **Risks/study notes:** Field ordering/padding (e.g., `Flock_t`, `Stat_t`) differs from other 32-bit arches; do not infer from i386 blindly.

### `ztypes_linux_arm64.go`
- **Purpose:** Linux arm64 ABI surface for unix package.
- **Key symbols/config:** `//go:build arm64 && linux`; 64-bit widths, arm64 `PtraceRegs` (`Regs[31], Sp, Pc, Pstate`), 64-bit `Msghdr`/`Cmsghdr`.
- **Dependencies:** Generated from arm64 kernel headers.
- **Integration role:** Drives syscall/ioctl compatibility on AArch64.
- **Risks/study notes:** Compare carefully with amd64: mostly similar widths but arch-specific register and some device struct fields differ.

### `ztypes_linux_loong64.go`
- **Purpose:** Linux loong64 ABI definitions.
- **Key symbols/config:** `//go:build loong64 && linux`; loong64 `PtraceRegs` (`Regs[32]`, `Orig_a0`, `Era`, `Badv`), 64-bit core sizes.
- **Dependencies:** Generated from loong64 headers.
- **Integration role:** Enables unix package support on LoongArch64 for syscall structs and constants.
- **Risks/study notes:** Newer arch support can drift with kernel evolution; verify constants/layouts when upgrading vendored `x/sys`.

### `ztypes_linux_mips.go`
- **Purpose:** Linux mips (32-bit) ABI mapping.
- **Key symbols/config:** `//go:build mips && linux`; 32-bit base sizes, MIPS-specific `Siginfo` field order and `SIG_*` values, unusual bitmask ordering (`CBitFieldMaskBit*` reversed style), `BLKPG=0x20001269`.
- **Dependencies:** Generated from mips headers.
- **Integration role:** Correct wire layout for legacy/big-endian 32-bit MIPS Linux.
- **Risks/study notes:** Endianness and nonstandard constant values are high-risk when sharing logic with other arches.

### `ztypes_linux_mips64.go`
- **Purpose:** Linux mips64 ABI type set.
- **Key symbols/config:** `//go:build mips64 && linux`; 64-bit sizes, MIPS64 `PtraceRegs`, `SIG_*` values (`1/2/3`), reversed-style `CBitFieldMaskBit*`, `BLKPG=0x20001269`.
- **Dependencies:** Generated from mips64 headers.
- **Integration role:** 64-bit MIPS syscall struct compatibility.
- **Risks/study notes:** Constant/value differences vs common arches (amd64/arm64) are significant; avoid hardcoded cross-arch assumptions.

### `ztypes_linux_mips64le.go`
- **Purpose:** Linux mips64 little-endian ABI mirror.
- **Key symbols/config:** `//go:build mips64le && linux`; similar to mips64 but LE-specific constant encodings (bitmask ordering normal ascending here), 64-bit core widths.
- **Dependencies:** Generated from mips64le headers.
- **Integration role:** Supports LE MIPS64 syscall structure marshalling.
- **Risks/study notes:** mips64 vs mips64le constants can differ; verify endianness-sensitive code paths.

### `ztypes_linux_mipsle.go`
- **Purpose:** Linux 32-bit MIPS little-endian ABI definitions.
- **Key symbols/config:** `//go:build mipsle && linux`; 32-bit widths, `SysvIpcPerm`/`SysvShmDesc` layout differs from big-endian mips, `PIDFD_NONBLOCK=0x800`.
- **Dependencies:** Generated from mipsle headers.
- **Integration role:** Correct struct ABI for little-endian 32-bit MIPS.
- **Risks/study notes:** Big vs little-endian MIPS files are not interchangeable despite similar type names.

### `ztypes_linux_ppc.go`
- **Purpose:** Linux 32-bit PowerPC ABI map.
- **Key symbols/config:** `//go:build ppc && linux`; 32-bit base sizes, PPC `PtraceRegs` (`Gpr`, `Nip`, `Msr`, etc.), reversed-style `CBitFieldMaskBit*`.
- **Dependencies:** Generated from ppc headers.
- **Integration role:** Needed for syscall/ioctl compatibility on 32-bit PPC.
- **Risks/study notes:** Struct field alignment and register layouts are PPC-specific; avoid copying x86 assumptions.

### `ztypes_linux_ppc64.go`
- **Purpose:** Linux ppc64 ABI definitions.
- **Key symbols/config:** `//go:build ppc64 && linux`; 64-bit sizes, PPC64 `PtraceRegs`, 64-bit `Msghdr`/`Cmsghdr`, reversed-style CPU bit masks.
- **Dependencies:** Generated from ppc64 headers.
- **Integration role:** ABI correctness for ppc64 unix syscalls.
- **Risks/study notes:** Endianness/ABI details can diverge from ppc64le even with similar field sets.

### `ztypes_linux_ppc64le.go`
- **Purpose:** Linux ppc64 little-endian ABI definitions.
- **Key symbols/config:** `//go:build ppc64le && linux`; largely ppc64-equivalent types, LE-oriented constants (bitmask ascending), `BLKPG=0x20001269`.
- **Dependencies:** Generated from ppc64le headers.
- **Integration role:** Enables ppc64le syscall struct correctness.
- **Risks/study notes:** Don’t collapse ppc64/ppc64le constants; endian-dependent values matter for ioctl/signal behavior.

### `ztypes_linux_riscv64.go`
- **Purpose:** Linux riscv64 ABI map.
- **Key symbols/config:** `//go:build riscv64 && linux`; riscv register `PtraceRegs`, plus **RISC-V HW probe** types/constants (`RISCVHWProbePairs`, `RISCV_HWPROBE_*`).
- **Dependencies:** Generated from riscv64 headers; includes newer arch capability constants.
- **Integration role:** Standard syscall ABI + riscv feature discovery support.
- **Risks/study notes:** HW probe constant set is kernel-feature sensitive; verify during `x/sys` upgrades.

### `ztypes_linux_s390x.go`
- **Purpose:** Linux s390x ABI surface.
- **Key symbols/config:** `//go:build s390x && linux`; s390x-specific ptrace subtypes (`PtracePsw`, `PtraceFpregs`, `PtracePer`), `FADV_*` values shifted (`DONTNEED=0x6`, `NOREUSE=0x7`).
- **Dependencies:** Generated from s390x headers.
- **Integration role:** Ensures correct struct/constant encoding on IBM Z Linux.
- **Risks/study notes:** Nonstandard advisory constants and ptrace structures are easy portability traps.

### `ztypes_linux_sparc64.go`
- **Purpose:** Linux sparc64 ABI definitions.
- **Key symbols/config:** `//go:build sparc64 && linux`; sparc64-specific `PtraceRegs`, unusual constants (`OPEN_TREE_CLOEXEC=0x400000`, `POLLRDHUP=0x800`, `SIG_*` bit flags).
- **Dependencies:** Generated from sparc64 headers.
- **Integration role:** ABI contract for sparc64 syscalls and ioctls.
- **Risks/study notes:** Several constants differ from mainstream Linux arches; cross-arch generic code must avoid embedding amd64 defaults.

### `ztypes_netbsd_386.go`
- **Purpose:** NetBSD i386 ABI type mapping.
- **Key symbols/config:** `//go:build 386 && netbsd`; NetBSD-specific FS/network structs (`Statvfs_t`, `Kevent_t`, routing/if messages, BPF, `Uvmexp`, `Clockinfo`).
- **Dependencies:** Generated from `types_netbsd.go` + `mkpost.go`.
- **Integration role:** Provides NetBSD syscall and sysctl structure layouts for 32-bit x86.
- **Risks/study notes:** `Statfs_t` is placeholder `[0]byte` while `Statvfs_t` is real; avoid assuming Linux-style `statfs`.

### `ztypes_netbsd_amd64.go`
- **Purpose:** NetBSD amd64 ABI definitions.
- **Key symbols/config:** `//go:build amd64 && netbsd`; 64-bit variants of netbsd kernel/user structs, padded `Msghdr`/`BpfProgram`.
- **Dependencies:** Generated from NetBSD type source.
- **Integration role:** ABI-safe syscall marshalling for NetBSD amd64.
- **Risks/study notes:** NetBSD includes extensive routing/BPF/sysctl structs; field padding differs materially from Linux/FreeBSD.

### `ztypes_netbsd_arm.go`
- **Purpose:** NetBSD arm (32-bit) ABI map.
- **Key symbols/config:** `//go:build arm && netbsd`; 32-bit base sizes with explicit padding, NetBSD message/route/BPF/sysctl types.
- **Dependencies:** Generated from NetBSD headers via `types_netbsd.go`.
- **Integration role:** Correct NetBSD ARM syscall data layout.
- **Risks/study notes:** NetBSD ARM uses additional padding in core time/stat structs; mismatch can silently corrupt syscall arguments.

### `ztypes_netbsd_arm64.go`
- **Purpose:** NetBSD arm64 ABI map.
- **Key symbols/config:** `//go:build arm64 && netbsd`; 64-bit NetBSD layouts, aligned `Msghdr`, BPF and routing message families.
- **Dependencies:** Generated from NetBSD type definitions.
- **Integration role:** Ensures unix package works correctly on NetBSD/AArch64.
- **Risks/study notes:** Similar to netbsd/amd64 structurally, but keep arch file boundaries to preserve exact packing.

### `ztypes_openbsd_386.go`
- **Purpose:** OpenBSD i386 ABI definitions for unix syscalls.
- **Key symbols/config:** `//go:build 386 && openbsd`; OpenBSD-specific `Statfs_t`, interface/route message structs, BPF headers, compact `Sigset_t uint32`, `Uvmexp`.
- **Dependencies:** Generated from `types_openbsd.go` + `mkpost.go`.
- **Integration role:** Provides OpenBSD kernel ABI alignment for filesystem, network, signal, polling, and vm stats interfaces.
- **Risks/study notes:** OpenBSD constants/structs diverge from NetBSD/Linux (e.g., `AT_*`, message headers, `Uvmexp` layout); portability bugs often come from reusing non-OpenBSD assumptions.

