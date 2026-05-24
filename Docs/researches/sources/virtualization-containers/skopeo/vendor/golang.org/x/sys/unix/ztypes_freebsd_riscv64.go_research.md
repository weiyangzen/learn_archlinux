# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_freebsd_riscv64.go

Source group: `group-037653-71574d89150e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `ztypes_freebsd_riscv64.go`
- Purpose: Generated FreeBSD/riscv64 ABI type/constant bindings for `golang.org/x/sys/unix`.
- Important symbols/configuration: build tag `riscv64 && freebsd`; `Stat_t`, `Statfs_t`, `Kevent_t`, routing structs (`IfMsghdr`, `RtMsghdr`), ptrace structs (`PtraceLwpInfoStruct`, `Reg`, `FpReg`), `CapRights`, BPF zero-copy structs.
- Dependencies: Generated via `cgo -godefs ... types_freebsd.go | mkpost.go`; depends on FreeBSD kernel headers/layout.
- Integration role: Selected by Go build tags so syscall wrappers in `unix` marshal/unmarshal FreeBSD/riscv64 kernel data correctly.
- Risks: Hand edits will be lost; wrong struct packing/field widths would corrupt syscall I/O; FreeBSD ABI drift requires regeneration.
- Study notes: FreeBSD-specific network/routing and capsicum types are richer than Linux files; compare `IfData`/`ifData` dual forms.

### `ztypes_linux_386.go`
- Purpose: Linux 32-bit x86 ABI bindings for `unix`.
- Important symbols/configuration: build tag `386 && linux`; 32-bit `Timespec/Timeval`; `PtraceRegs` (x86 regs), `Sigset_t` as `[32]uint32`, large `Taskstats`, `SysvShmDesc` with high/low time splits.
- Dependencies: Generated from `linux/types.go` against 32-bit headers/toolchain.
- Integration role: Drives syscall struct compatibility for 32-bit Linux binaries.
- Risks: 32-bit truncation and padding are easy failure points; cross-arch assumptions from amd64 code can break.
- Study notes: Compare with amd64 for `Msghdr`, `Iovec`, `Cmsghdr` size/field-width differences.

### `ztypes_linux_amd64.go`
- Purpose: Linux amd64 ABI bindings.
- Important symbols/configuration: build tag `amd64 && linux`; 64-bit pointer/long; `PtraceRegs` (x86_64 register set), 64-bit `Cmsghdr.Len`, `Msghdr.Iovlen/Controllen`, `Stat_t` amd64 layout.
- Dependencies: Generated from Linux headers for amd64.
- Integration role: Default Linux desktop/server target for most `unix` calls in this vendored tree.
- Risks: Subtle ABI drift in kernel headers; unsafe casts between amd64 and 32-bit structs are invalid.
- Study notes: Serves as reference baseline for many Linux 64-bit ports in this directory.

### `ztypes_linux_arm.go`
- Purpose: Linux 32-bit ARM ABI bindings.
- Important symbols/configuration: build tag `arm && linux`; ARM `PtraceRegs` as `Uregs [18]uint32`; `EpollEvent` includes `PadFd`; many char buffers are `uint8`.
- Dependencies: Generated from ARM Linux headers.
- Integration role: Enables correct ioctl/syscall payload shapes on armhf-class targets.
- Risks: 32-bit alignment + arch-specific epoll/ptrace layouts are easy to misuse if copied from amd64.
- Study notes: Check `Stat_t`/`Flock_t` padding and `Taskstats` inserted reserved bytes.

### `ztypes_linux_arm64.go`
- Purpose: Linux arm64 ABI bindings.
- Important symbols/configuration: build tag `arm64 && linux`; `PtraceRegs` with `Regs[31], Sp, Pc, Pstate`; 64-bit `Msghdr/Cmsghdr`; `LoopInfo` uses 32-bit device fields unlike amd64.
- Dependencies: Generated from arm64 kernel headers.
- Integration role: Used for syscall marshalling on AArch64 hosts/containers.
- Risks: Device/inode field-size differences vs amd64 can cause wrong ioctl payload assumptions.
- Study notes: Very close to amd64 shape, but not identical in several ioctl structs.

### `ztypes_linux_loong64.go`
- Purpose: Linux loong64 ABI bindings.
- Important symbols/configuration: build tag `loong64 && linux`; loongarch `PtraceRegs` (`Regs`, `Orig_a0`, `Era`, `Badv`); epoll struct has explicit internal padding.
- Dependencies: Generated from loong64 headers.
- Integration role: Enables Go `unix` support for LoongArch userland/kernel ABI.
- Risks: Newer arch support means ABI updates are plausible; ptrace/ioctl structs are especially sensitive.
- Study notes: Compare with riscv64/arm64 for 64-bit conventions and with mips for non-x86 port quirks.

### `ztypes_linux_mips.go`
- Purpose: Linux 32-bit big-endian MIPS ABI bindings.
- Important symbols/configuration: build tag `mips && linux`; `_C__NSIG=0x80`; `SIG_BLOCK/UNBLOCK/SETMASK=1/2/3`; reversed `CBitFieldMaskBit*` ordering; `BLKPG=0x20001269`; `PIDFD_NONBLOCK=0x80`.
- Dependencies: Generated from mips headers.
- Integration role: Encodes endian- and ABI-specific constants/struct layouts for mips.
- Risks: Endianness and signal/bitfield constants differ from common Linux targets; portability bugs are likely if reused blindly.
- Study notes: One of the strongest “do not generalize from amd64” examples in this group.

### `ztypes_linux_mips64.go`
- Purpose: Linux 64-bit big-endian MIPS ABI bindings.
- Important symbols/configuration: build tag `mips64 && linux`; big-endian bitfield mask ordering; `_C__NSIG=0x80`; `BLKPG=0x20001269`; mips64 `PtraceRegs`.
- Dependencies: Generated from mips64 headers.
- Integration role: Provides 64-bit mips syscall type ABI mapping.
- Risks: Big-endian constant semantics can invert bit tests if code assumes little-endian pattern.
- Study notes: Compare directly with `mips64le` to isolate endian-only differences.

### `ztypes_linux_mips64le.go`
- Purpose: Linux 64-bit little-endian MIPS ABI bindings.
- Important symbols/configuration: build tag `mips64le && linux`; little-endian `CBitFieldMaskBit*` increasing order; still uses mips-specific `_C__NSIG=0x80`, `SIG_* = 1/2/3`, `BLKPG=0x20001269`, `PIDFD_NONBLOCK=0x80`.
- Dependencies: Generated from mips64le headers.
- Integration role: LE variant of mips64 syscall ABI for `unix`.
- Risks: Easy confusion with `mips64` when sharing constants/tests; endian differences are behaviorally significant.
- Study notes: Good pair file for reviewing byte-order impact without changing pointer width.

### `ztypes_linux_mipsle.go`
- Purpose: Linux 32-bit little-endian MIPS ABI bindings.
- Important symbols/configuration: build tag `mipsle && linux`; little-endian bit masks; `_C__NSIG=0x80`; `PIDFD_NONBLOCK=0x800` (not `0x80` as in some mips variants); `SysvShmDesc` uses split high time fields.
- Dependencies: Generated from mipsle headers.
- Integration role: 32-bit LE MIPS syscall ABI support.
- Risks: Intra-mips constant drift (`PIDFD_NONBLOCK`) can break feature-gating logic if unified incorrectly.
- Study notes: Validate constants per arch file, not per architecture family name.

### `ztypes_linux_ppc.go`
- Purpose: Linux 32-bit PowerPC (big-endian) ABI bindings.
- Important symbols/configuration: build tag `ppc && linux`; PPC `PtraceRegs` with `Gpr`/special regs; reversed `CBitFieldMaskBit*`; `Termios` field order differs (`Cc` before `Line`).
- Dependencies: Generated from ppc headers.
- Integration role: PowerPC 32-bit syscall ABI mapping.
- Risks: Endian + termios layout differences can silently break ioctl usage.
- Study notes: Compare with `ppc64le` to separate endian effects from 32/64-bit effects.

### `ztypes_linux_ppc64.go`
- Purpose: Linux 64-bit big-endian PowerPC ABI bindings.
- Important symbols/configuration: build tag `ppc64 && linux`; PPC64 `PtraceRegs`; reversed bit masks; `BLKPG=0x20001269`; many 64-bit ioctl fields (`LoopInfo` device/inode/rdevice).
- Dependencies: Generated from ppc64 headers.
- Integration role: Big-endian ppc64 syscall marshaling for `unix`.
- Risks: Big-endian bit constants and ptrace layouts are non-portable from common little-endian targets.
- Study notes: Pair with `ppc64le` for endian contrasts under same word size.

### `ztypes_linux_ppc64le.go`
- Purpose: Linux 64-bit little-endian PowerPC ABI bindings.
- Important symbols/configuration: build tag `ppc64le && linux`; little-endian bit masks; `BLKPG=0x20001269`; ppc64 ptrace and 64-bit message headers.
- Dependencies: Generated from ppc64le headers.
- Integration role: Main modern PPC Linux variant for `unix` syscall compatibility.
- Risks: Similar to ppc64 but with opposite bit-mask ordering; mixing constants across endianness is dangerous.
- Study notes: Structs are largely ppc64-shaped, with endian-sensitive constants as key deltas.

### `ztypes_linux_riscv64.go`
- Purpose: Linux riscv64 ABI bindings.
- Important symbols/configuration: build tag `riscv64 && linux`; RISC-V `PtraceRegs` register-by-register; unique `RISCVHWProbePairs` and `RISCV_HWPROBE_*` constant block for hwprobe capabilities/extensions.
- Dependencies: Generated from riscv64 Linux headers.
- Integration role: Enables both baseline syscall ABI and RISC-V hw feature probing through `unix`.
- Risks: `RISCV_HWPROBE_*` set can evolve with kernel/ISA extensions; stale vendored copies may miss capabilities.
- Study notes: This file has the most architecture-feature constants beyond generic ztypes.

### `ztypes_linux_s390x.go`
- Purpose: Linux s390x ABI bindings.
- Important symbols/configuration: build tag `s390x && linux`; complex ptrace sub-structs (`PtracePsw`, `PtraceFpregs`, `PtracePer`); `FADV_DONTNEED/NOREUSE = 0x6/0x7`; `Statfs_t` uses `uint32` type fields.
- Dependencies: Generated from s390x headers.
- Integration role: Handles IBM Z-specific syscall/ptrace/ioctl ABI mapping.
- Risks: Nonstandard `FADV_*` values vs other Linux arches can break portable constant assumptions.
- Study notes: Strong example where same API names map to arch-specific numeric constants.

### `ztypes_linux_sparc64.go`
- Purpose: Linux sparc64 ABI bindings.
- Important symbols/configuration: build tag `sparc64 && linux`; `Timeval` uses `Usec int32` + padding; `OPEN_TREE_CLOEXEC=0x400000`, `POLLRDHUP=0x800`; `SIG_BLOCK/UNBLOCK/SETMASK=1/2/4`; `PIDFD_NONBLOCK=0x4000`.
- Dependencies: Generated from sparc64 headers.
- Integration role: SPARC64 syscall ABI support for `unix`.
- Risks: Multiple constants diverge from mainstream Linux values; copy/paste from amd64 can misconfigure flags.
- Study notes: Treat sparc64 constants as independent truth, not Linux-wide defaults.

### `ztypes_netbsd_386.go`
- Purpose: NetBSD 32-bit x86 ABI bindings.
- Important symbols/configuration: build tag `386 && netbsd`; `Statfs_t` intentionally empty (`[0]byte`) while `Statvfs_t` is real; NetBSD routing/BPF/sysctl/`Uvmexp` blocks included.
- Dependencies: Generated from `types_netbsd.go` + `mkpost.go`, tied to NetBSD kernel ABI.
- Integration role: Provides broad NetBSD syscall/network/ioctl struct coverage in `unix`.
- Risks: NetBSD uses many large legacy structs; wrong selection between `Statfs_t`/`Statvfs_t` can cause logic errors.
- Study notes: NetBSD files bundle much more system-control metadata than Linux ztypes files.

### `ztypes_netbsd_amd64.go`
- Purpose: NetBSD amd64 ABI bindings.
- Important symbols/configuration: build tag `amd64 && netbsd`; 64-bit `Iovec`/`Msghdr` with explicit padding fields; `BpfProgram` includes pointer alignment padding; large `Uvmexp`.
- Dependencies: Generated from NetBSD headers for amd64.
- Integration role: NetBSD 64-bit ABI mapping for file/network/proc/sysctl operations.
- Risks: Padding fields are intentional ABI shims; removing/ignoring them breaks binary compatibility.
- Study notes: Compare against `netbsd_386` to see width/padding-only vs semantic differences.

### `ztypes_netbsd_arm.go`
- Purpose: NetBSD 32-bit ARM ABI bindings.
- Important symbols/configuration: build tag `arm && netbsd`; padded `Timespec/Timeval`; `Statvfs_t.Spare` differs in width; NetBSD routing/BPF/sysctl collections retained.
- Dependencies: Generated from NetBSD ARM headers.
- Integration role: Ensures arm NetBSD syscalls use correct struct alignment.
- Risks: ARM alignment/padding differences from x86 can break direct struct reuse.
- Study notes: Cross-check with `netbsd_386` for subtle field-size and padding shifts.

### `ztypes_netbsd_arm64.go`
- Purpose: NetBSD arm64 ABI bindings.
- Important symbols/configuration: build tag `arm64 && netbsd`; 64-bit variant of NetBSD system structs; padded `Msghdr` fields; `BpfHdr`/`BpfTimeval` widened.
- Dependencies: Generated from NetBSD arm64 headers.
- Integration role: arm64 NetBSD syscall ABI bridge in `unix`.
- Risks: NetBSD-specific struct conventions differ from Linux arm64 despite same CPU family.
- Study notes: Good reminder to key on OS+arch, not just arch.

### `ztypes_openbsd_386.go`
- Purpose: OpenBSD 32-bit x86 ABI bindings.
- Important symbols/configuration: build tag `386 && openbsd`; OpenBSD-specific `Statfs_t` with mount metadata + `Mount_info`; `Sigset_t` is scalar `uint32`; OpenBSD-style `IfMsghdr/RtMsghdr` and `Uvmexp`.
- Dependencies: Generated from `types_openbsd.go` and OpenBSD kernel headers.
- Integration role: OpenBSD ABI compatibility layer for `unix` wrappers.
- Risks: OpenBSD signal/set semantics and filesystem structs differ materially from NetBSD/FreeBSD/Linux; inter-BSD assumptions are unsafe.
- Study notes: This file is a good contrast case for BSD family divergence even on same CPU width.

