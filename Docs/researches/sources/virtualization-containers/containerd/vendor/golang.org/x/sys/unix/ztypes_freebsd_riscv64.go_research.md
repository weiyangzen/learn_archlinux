# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_freebsd_riscv64.go

Source group: `group-029166-2a88b11b9069`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_freebsd_riscv64.go`
- **Purpose:** Generated FreeBSD/riscv64 ABI mirror for `golang.org/x/sys/unix`; defines syscall-facing structs/constants with exact layout.
- **Important symbols/config:** `//go:build riscv64 && freebsd`; core time/fs/net structs (`Stat_t`, `Statfs_t`, `Dirent`, `Msghdr`, `Kevent_t`, `Termios`, `PollFd`), ptrace register types (`Reg`, `FpReg`), interface-routing headers, BPF headers.
- **Dependencies:** Generated from `types_freebsd.go` + `mkpost.go`; depends on FreeBSD kernel UAPI and C layout rules.
- **Integration role:** Used by higher-level unix syscall wrappers in vendored containerd code for FreeBSD builds.
- **Risks:** ABI drift across FreeBSD versions or wrong padding/field order would silently corrupt syscall marshalling.
- **Study notes:** Good reference for BSD-specific differences (`if_msghdr`, `rt_msghdr`, `cap_rights`, `Xucred`) vs Linux ztypes.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_linux_386.go`
- **Purpose:** Linux i386 ABI layout definitions for unix syscalls.
- **Important symbols/config:** `//go:build 386 && linux`; 32-bit pointer/long; compact `Timespec/Timeval`; i386 `PtraceRegs`; `Taskstats`, `Statfs_t`, crypto stats/report structs, SysV IPC structs.
- **Dependencies:** Generated from Linux headers through `linux/types.go` and `mkpost.go`.
- **Integration role:** Ensures 32-bit x86 container/runtime paths use correct struct packing.
- **Risks:** 32-bit ABI pitfalls (field width, padding, sign/overflow) and arch-specific ioctl constants can break compatibility.
- **Study notes:** Compare with amd64 for key divergences: `Iovec.Len`, `Msghdr` sizing, `ifreq` union size, event/layout differences.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_linux_amd64.go`
- **Purpose:** Linux amd64 ABI binding structs/constants.
- **Important symbols/config:** `//go:build amd64 && linux`; 64-bit `SizeofPtr/Long`; x86_64 `PtraceRegs`; 64-bit `Statfs_t`, `SockaddrStorage`, `Taskstats`, crypto/sysv/tipc types.
- **Dependencies:** Linux UAPI + godefs generation pipeline.
- **Integration role:** Primary host architecture mapping for most containerd Linux deployments.
- **Risks:** Any mismatch in `Cmsghdr/Msghdr/Stat_t` packing causes hard-to-debug syscall corruption.
- **Study notes:** Acts as baseline Linux 64-bit variant; other 64-bit arch files mostly track this with per-arch constant and register differences.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_linux_arm.go`
- **Purpose:** Linux 32-bit ARM ABI type mirror.
- **Important symbols/config:** `//go:build arm && linux`; ARM `PtraceRegs` (`Uregs[18]`), ARM-specific `EpollEvent` layout (`PadFd`), many 32-bit struct widths.
- **Dependencies:** Linux ARM headers + generation tooling.
- **Integration role:** Supports container/runtime code on armv7/32-bit ARM systems.
- **Risks:** Alignment/padding sensitivity (notably `Flock_t`, `Stat_t`, `EpollEvent`) and 32-bit time/size semantics.
- **Study notes:** Compare directly with arm64 file for migration/porting checks.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_linux_arm64.go`
- **Purpose:** Linux arm64 ABI definitions.
- **Important symbols/config:** `//go:build arm64 && linux`; arm64 `PtraceRegs` (`Regs[31], Sp, Pc, Pstate`), 64-bit message/io/vector layouts.
- **Dependencies:** arm64 kernel UAPI via godefs.
- **Integration role:** Critical for containerd on AArch64 hosts.
- **Risks:** Mis-sized `Msghdr`, `Stat_t`, or ptrace regs breaks diagnostics and syscall wrappers.
- **Study notes:** Mostly amd64-like field widths; key differences are register structs and some per-arch constant values.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_linux_loong64.go`
- **Purpose:** Linux loong64 ABI bindings.
- **Important symbols/config:** `//go:build loong64 && linux`; loong64 `PtraceRegs` includes `Orig_a0`, `Era`, `Badv`; 64-bit ABI layouts.
- **Dependencies:** LoongArch kernel headers + generation toolchain.
- **Integration role:** Enables syscall correctness on emerging LoongArch environments.
- **Risks:** Newer arch support may see faster kernel/userspace evolution, increasing ABI drift risk.
- **Study notes:** Check loong64-specific register state and `EpollEvent` shape when debugging ptrace/event bugs.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_linux_mips.go`
- **Purpose:** Linux 32-bit MIPS ABI mapping.
- **Important symbols/config:** `//go:build mips && linux`; unusual `Stat_t` padding blocks, `SIG_*` values differ (`1/2/3`), reversed-style `CBitFieldMaskBit*` ordering, `BLKPG=0x20001269`.
- **Dependencies:** MIPS kernel UAPI; generated via linux/types pipeline.
- **Integration role:** Preserves syscall correctness for legacy/big-endian 32-bit MIPS.
- **Risks:** Endianness and bit-order assumptions are high-risk; generic helpers can fail if they assume x86-style masks/constants.
- **Study notes:** Treat MIPS constants as arch-unique; avoid reusing hardcoded values from other Linux files.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_linux_mips64.go`
- **Purpose:** Linux 64-bit MIPS ABI definitions.
- **Important symbols/config:** `//go:build mips64 && linux`; 64-bit layouts but MIPS-specific signal constants/bit masks and `BLKPG=0x20001269`.
- **Dependencies:** MIPS64 UAPI + generation flow.
- **Integration role:** Runtime/syscall portability for mips64 targets.
- **Risks:** Mixed common/arch-specific patterns can mislead maintainers; endian/ABI assumptions remain fragile.
- **Study notes:** Compare with `mips64le` for mask ordering and shared vs endian-specific fields.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_linux_mips64le.go`
- **Purpose:** Linux little-endian mips64 ABI mappings.
- **Important symbols/config:** `//go:build mips64le && linux`; mostly same structs as mips64, but bitmask constants follow little-endian ordering.
- **Dependencies:** mips64le Linux headers + godefs.
- **Integration role:** Supports LE mips64 syscall marshalling.
- **Risks:** Confusing mips64 vs mips64le mask semantics can break CPU-set/bitfield logic.
- **Study notes:** Verify all bitfield ops through helper functions, not raw literal assumptions.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_linux_mipsle.go`
- **Purpose:** Linux 32-bit little-endian MIPS ABI definitions.
- **Important symbols/config:** `//go:build mipsle && linux`; 32-bit widths; `PIDFD_NONBLOCK=0x800` (differs from mips big-endian file); LE bitmask ordering.
- **Dependencies:** mipsle kernel headers + generated post-processing.
- **Integration role:** 32-bit LE MIPS compatibility layer for unix syscalls.
- **Risks:** Constant differences across mips variants can cause wrong ioctl/syscall flags.
- **Study notes:** Do not collapse mips/mipsle logic unless values are verified identical.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_linux_ppc.go`
- **Purpose:** Linux 32-bit PowerPC ABI mirror.
- **Important symbols/config:** `//go:build ppc && linux`; `PtraceRegs` has PPC GPR/NIP/MSR fields; 32-bit ABI sizes; big-endian-style bitmask literals.
- **Dependencies:** PPC Linux UAPI and generated bindings.
- **Integration role:** Enables syscall fidelity on 32-bit PPC deployments.
- **Risks:** Register and endian assumptions differ significantly from x86/arm; subtle bugs in tracing and signal handling.
- **Study notes:** Compare with ppc64/ppc64le for struct width and endian-bitfield behavior.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_linux_ppc64.go`
- **Purpose:** Linux ppc64 ABI mappings.
- **Important symbols/config:** `//go:build ppc64 && linux`; 64-bit `PtraceRegs` with PPC-specific control regs; BE-style bitmask constants.
- **Dependencies:** PPC64 kernel headers + generation pipeline.
- **Integration role:** Containerd syscall compatibility on big-endian ppc64.
- **Risks:** Endianness plus arch-specific register structures are common portability failure points.
- **Study notes:** Treat ppc64 and ppc64le as similar widths but different bitfield/constant semantics.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_linux_ppc64le.go`
- **Purpose:** Linux ppc64 little-endian ABI definitions.
- **Important symbols/config:** `//go:build ppc64le && linux`; largely ppc64-equivalent structs; LE-ordered bitmask constants; includes `RISCVHWProbePairs`? no (not here).
- **Dependencies:** ppc64le UAPI + generated code.
- **Integration role:** Important for modern POWER Linux environments (commonly LE).
- **Risks:** Small constant differences vs ppc64 BE can break low-level flags/bit tests.
- **Study notes:** If debugging cross-POWER issues, first diff constants and bitmask ordering between this and ppc64.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_linux_riscv64.go`
- **Purpose:** Linux riscv64 syscall ABI definitions.
- **Important symbols/config:** `//go:build riscv64 && linux`; RISC-V `PtraceRegs` register-by-name fields; includes `RISCVHWProbePairs` and extensive `RISCV_HWPROBE_*` constants.
- **Dependencies:** riscv64 Linux headers and godefs/mkpost generation.
- **Integration role:** Enables runtime syscall/feature probing on RISC-V hosts.
- **Risks:** HW probe constants are kernel-evolving; stale vendored copy may miss extensions or mismatch newer kernels.
- **Study notes:** This file is the notable Linux ztypes variant with extra ISA capability discovery surface.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_linux_s390x.go`
- **Purpose:** Linux s390x ABI mapping file.
- **Important symbols/config:** `//go:build s390x && linux`; s390x ptrace structures (`PtracePsw`, `PtraceFpregs`, `PtracePer`); unusual `FADV_DONTNEED=0x6`, `FADV_NOREUSE=0x7`.
- **Dependencies:** s390x kernel UAPI + generated bindings.
- **Integration role:** Main syscall layout source for IBM Z targets.
- **Risks:** Non-standard advisory constants and complex ptrace state raise portability risk if callers assume generic Linux values.
- **Study notes:** Validate any cross-arch fadvise/ptrace code against this file before refactoring.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_linux_sparc64.go`
- **Purpose:** Linux sparc64 ABI bindings.
- **Important symbols/config:** `//go:build sparc64 && linux`; `Timeval` packs `Usec int32` + pad; sparc ptrace regs (`Tstate/Tpc/Tnpc`), differing constants (`OPEN_TREE_CLOEXEC=0x400000`, `POLLRDHUP=0x800`, `PIDFD_NONBLOCK=0x4000`, signal mask values `1/2/4`).
- **Dependencies:** sparc64 Linux headers + generation flow.
- **Integration role:** Keeps low-level syscall API correct for sparc64.
- **Risks:** Multiple constant deviations from mainstream Linux arch values can break shared flag logic.
- **Study notes:** High-priority file for architecture-specific constant audits.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_netbsd_386.go`
- **Purpose:** NetBSD/i386 ABI struct and constant definitions.
- **Important symbols/config:** `//go:build 386 && netbsd`; NetBSD route/interface/BPF/sysctl/uvmexp types; `Statvfs_t` used (with `Statfs_t` as empty placeholder).
- **Dependencies:** NetBSD type headers via `types_netbsd.go` + post-processing.
- **Integration role:** Provides BSD syscall and networking metadata layouts for NetBSD 32-bit builds.
- **Risks:** NetBSD-specific message headers (`IfMsghdr`, `RtMsghdr`, `Kevent_t`) differ from Linux and other BSDs; mixing assumptions is unsafe.
- **Study notes:** Useful for understanding NetBSD kernel accounting surfaces (`Uvmexp`, `Clockinfo`) in `x/sys/unix`.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_netbsd_amd64.go`
- **Purpose:** NetBSD/amd64 ABI mapping.
- **Important symbols/config:** `//go:build amd64 && netbsd`; 64-bit `Iovec/Msghdr/Bpf*` sizes; same NetBSD families as i386 with amd64 alignment/padding.
- **Dependencies:** NetBSD amd64 headers + generation toolchain.
- **Integration role:** Primary NetBSD 64-bit layout source for containerd’s vendored unix package.
- **Risks:** Padding fields (`Pad_cgo_*`) are crucial; accidental manual edits would break ABI.
- **Study notes:** Compare with netbsd_386 for width/packing differences in network/control-message paths.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_netbsd_arm.go`
- **Purpose:** NetBSD 32-bit ARM ABI definitions.
- **Important symbols/config:** `//go:build arm && netbsd`; many `Pad_cgo_*` fields, 32-bit `Iovec` and `Msghdr`, NetBSD route/BPF/sysctl/uvm structs.
- **Dependencies:** NetBSD ARM UAPI via generation.
- **Integration role:** Maintains syscall compatibility for NetBSD ARM targets.
- **Risks:** ARM alignment and explicit padding are easy to mis-handle in unsafe code.
- **Study notes:** Similar semantic set as other NetBSD ztypes; key variation is width/alignment.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_netbsd_arm64.go`
- **Purpose:** NetBSD arm64 ABI type definitions.
- **Important symbols/config:** `//go:build arm64 && netbsd`; 64-bit `Iovec/Bpf/Msghdr` layouts with explicit pads; same NetBSD kernel message/stat families.
- **Dependencies:** NetBSD arm64 headers + godefs/mkpost pipeline.
- **Integration role:** Enables arm64 NetBSD builds of unix-dependent code paths.
- **Risks:** Subtle `Pad_cgo_*` differences from amd64 can still affect binary compatibility.
- **Study notes:** For NetBSD arm64 debugging, prioritize message header and BPF struct layout checks.

### `sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/ztypes_openbsd_386.go`
- **Purpose:** OpenBSD/i386 ABI mirror for unix package.
- **Important symbols/config:** `//go:build 386 && openbsd`; OpenBSD-specific `Statfs_t`, routing/interface message headers (`IfMsghdr`, `RtMsghdr`), `Sigset_t uint32`, `Uvmexp`.
- **Dependencies:** OpenBSD type headers via `types_openbsd.go` and `mkpost.go`.
- **Integration role:** Supplies exact struct/constant mapping for OpenBSD 32-bit syscall wrappers.
- **Risks:** OpenBSD constants/structs diverge from NetBSD/FreeBSD/Linux (e.g., `AT_*`, routing header fields), so cross-BSD reuse is risky.
- **Study notes:** Strong example of why vendored `x/sys/unix` keeps per-OS/per-arch generated ztypes instead of shared manual structs.

