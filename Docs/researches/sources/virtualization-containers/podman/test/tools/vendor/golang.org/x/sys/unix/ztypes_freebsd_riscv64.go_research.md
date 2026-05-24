# Research: sources/virtualization-containers/podman/test/tools/vendor/golang.org/x/sys/unix/ztypes_freebsd_riscv64.go

Source group: `group-035047-9eddbb505234`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `ztypes_freebsd_riscv64.go`
- **Purpose:** Auto-generated ABI mirror for `golang.org/x/sys/unix` on `freebsd/riscv64` (`//go:build riscv64 && freebsd`), defining C-compatible structs/constants for syscalls.
- **Important symbols/config:** `Sizeof*` ABI constants; FreeBSD-specific structs (`Stat_t`, `Statfs_t`, `Kevent_t`, `IfMsghdr`, `Bpf*`, `PtraceLwpInfoStruct`, `Reg`, `FpReg`); path/socket/poll constants.
- **Dependencies/integration role:** Consumed by higher-level syscall wrappers in the same `unix` package; correctness depends on exact kernel header layout from `godefs`.
- **Risks/study notes:** High sensitivity to padding/alignment (`_` fields). Do not hand-edit (generated). FreeBSD network routing/BPF and ptrace layouts differ materially from Linux equivalents.

### `ztypes_linux_386.go`
- **Purpose:** Linux `386` type/layout source for `unix` package.
- **Important symbols/config:** 32-bit widths (`SizeofPtr=4`, `Iovec.Len uint32`, `Msghdr` small); `PtraceRegs` x86 register set; `Sigset_t [32]uint32`; large `Taskstats`; many crypto/report structs.
- **Dependencies/integration role:** Selected only for `386 && linux`; provides binary contract for syscall argument/result marshaling.
- **Risks/study notes:** 32-bit overflow/truncation and different struct sizes vs 64-bit builds are common portability pitfalls.

### `ztypes_linux_amd64.go`
- **Purpose:** Linux `amd64` ABI definitions for `unix`.
- **Important symbols/config:** 64-bit widths (`SizeofPtr=8`, `Cmsghdr.Len uint64`, `Msghdr` padded); full x86_64 `PtraceRegs`; `Sigset_t [16]uint64`.
- **Dependencies/integration role:** Baseline Linux x86_64 syscall data model used across many tools/tests.
- **Risks/study notes:** Subtle differences from 32-bit files (field sizes, padding, ioctl constant encodings) can break cross-arch assumptions.

### `ztypes_linux_arm.go`
- **Purpose:** Linux `arm` (32-bit) generated syscall layout definitions.
- **Important symbols/config:** 32-bit pointer/long model; ARM-specific `PtraceRegs` (`Uregs [18]uint32`); `EpollEvent` has `PadFd` shape.
- **Dependencies/integration role:** Used whenever compiling `unix` for `arm && linux`.
- **Risks/study notes:** Watch mixed 32/64 fields (`Stat_t`, `Taskstats`) and ARM-specific event/ptrace struct shapes.

### `ztypes_linux_arm64.go`
- **Purpose:** Linux `arm64` ABI type map for `unix`.
- **Important symbols/config:** 64-bit ABI; `PtraceRegs` with `Regs [31]uint64`, `Sp/Pc/Pstate`; 64-bit message/control lengths.
- **Dependencies/integration role:** Supplies exact kernel-compatible structs for AArch64 syscall wrappers.
- **Risks/study notes:** Similar to amd64 but not identical (register structs and some legacy structs differ).

### `ztypes_linux_loong64.go`
- **Purpose:** Linux `loong64` generated ABI bindings.
- **Important symbols/config:** LoongArch `PtraceRegs` (`Era`, `Badv`, reserved slots); `EpollEvent` custom padding field arrangement.
- **Dependencies/integration role:** Enables syscall correctness on emerging LoongArch platforms.
- **Risks/study notes:** Less commonly exercised arch; regression risk is higher if generic code assumes x86/arm layouts.

### `ztypes_linux_mips.go`
- **Purpose:** Linux `mips` (32-bit) syscall ABI definitions.
- **Important symbols/config:** `_C__NSIG=0x80`; signal op constants are `1/2/3` (not `0/1/2`); reversed CPU bitmask ordering; `BLKPG=0x20001269`; `PIDFD_NONBLOCK=0x80`.
- **Dependencies/integration role:** MIPS-specific syscall marshaling substrate.
- **Risks/study notes:** Endianness/bit-order and ioctl constant differences are major portability hazards.

### `ztypes_linux_mips64.go`
- **Purpose:** Linux `mips64` ABI map.
- **Important symbols/config:** 64-bit pointers; `_C__NSIG=0x80`; reversed CPU bitmask constants; MIPS ioctl encodings (`BLKPG=0x20001269`, `PPS_*` values differ from x86).
- **Dependencies/integration role:** Used for big-endian 64-bit MIPS targets.
- **Risks/study notes:** Do not assume little-endian encodings/constants from mainstream arches.

### `ztypes_linux_mips64le.go`
- **Purpose:** Linux `mips64le` ABI definitions.
- **Important symbols/config:** Similar to mips64 but little-endian-oriented constant ordering (CPU bit masks ascend from bit0); same MIPS-specific ioctl families.
- **Dependencies/integration role:** 64-bit little-endian MIPS syscall compatibility layer.
- **Risks/study notes:** `mips64` vs `mips64le` constant ordering differences can affect bitset logic/tests.

### `ztypes_linux_mipsle.go`
- **Purpose:** Linux `mipsle` (32-bit little-endian) type layouts.
- **Important symbols/config:** 32-bit ABI; `_C__NSIG=0x80`; `SysvShmDesc` uses split high/low time fields; `BLKPG=0x20001269`.
- **Dependencies/integration role:** Provides 32-bit MIPS LE syscall struct contract.
- **Risks/study notes:** Time field splitting and 32-bit limits are common bug sources.

### `ztypes_linux_ppc.go`
- **Purpose:** Linux `ppc` (32-bit) ABI definitions.
- **Important symbols/config:** PPC `PtraceRegs` (`Gpr`, `Nip`, `Msr`, etc.); reversed CPU bitmask constant ordering; 32-bit `Iovec/Msghdr`.
- **Dependencies/integration role:** Required for syscall correctness on 32-bit PowerPC.
- **Risks/study notes:** Endian-sensitive assumptions and PPC-specific register struct use in ptrace code.

### `ztypes_linux_ppc64.go`
- **Purpose:** Linux `ppc64` ABI type map.
- **Important symbols/config:** 64-bit PowerPC register layouts; reversed CPU bitmask ordering; 64-bit messaging structs.
- **Dependencies/integration role:** Used when building for `ppc64 && linux`.
- **Risks/study notes:** Big-endian behavior and constant ordering differ from `ppc64le`.

### `ztypes_linux_ppc64le.go`
- **Purpose:** Linux `ppc64le` ABI definitions.
- **Important symbols/config:** Similar to ppc64 but LE-oriented constant ordering (bit masks ascend); many structs use unsigned byte arrays for text fields.
- **Dependencies/integration role:** Syscall ABI layer for little-endian PowerPC64.
- **Risks/study notes:** Easy to conflate with `ppc64`; check constants and byte-order expectations.

### `ztypes_linux_riscv64.go`
- **Purpose:** Linux `riscv64` syscall ABI bindings.
- **Important symbols/config:** RISC-V register-form `PtraceRegs`; `RISCVHWProbePairs` plus extensive `RISCV_HWPROBE_*` capability constants unique to this file.
- **Dependencies/integration role:** Supports modern RISC-V syscall/feature probing via `unix`.
- **Risks/study notes:** HW probe constants evolve with kernel features; consumers should handle unknown bits defensively.

### `ztypes_linux_s390x.go`
- **Purpose:** Linux `s390x` generated type definitions.
- **Important symbols/config:** Complex ptrace nested structs (`PtracePsw`, `PtraceFpregs`, `PtracePer`); unusual `FADV_DONTNEED=0x6`, `FADV_NOREUSE=0x7`.
- **Dependencies/integration role:** Main ABI contract for IBM Z syscall/ptrace interactions.
- **Risks/study notes:** Architecture-specific constant values differ from common Linux defaults; avoid hardcoding shared values across arches.

### `ztypes_linux_sparc64.go`
- **Purpose:** Linux `sparc64` ABI mapping for `unix`.
- **Important symbols/config:** Distinct constants (`OPEN_TREE_CLOEXEC=0x400000`, `POLLRDHUP=0x800`, `SIG_BLOCK/UNBLOCK/SETMASK=1/2/4`, `PIDFD_NONBLOCK=0x4000`); SPARC ptrace layout.
- **Dependencies/integration role:** Enables syscall correctness for SPARC64.
- **Risks/study notes:** Multiple constant divergences from x86/arm make generic assumptions especially risky.

### `ztypes_netbsd_386.go`
- **Purpose:** NetBSD `386` generated ABI structs/constants.
- **Important symbols/config:** NetBSD-specific `Statvfs_t` (with `Statfs_t` as empty placeholder), routing message structs, BPF types, `Uvmexp`.
- **Dependencies/integration role:** Backend type layer for NetBSD syscall wrappers in `unix`.
- **Risks/study notes:** NetBSD APIs differ from Linux/FreeBSD naming/layout (notably filesystem and routing structures).

### `ztypes_netbsd_amd64.go`
- **Purpose:** NetBSD `amd64` ABI map.
- **Important symbols/config:** 64-bit pointer model, padded `Msghdr`, 64-bit `BpfTimeval`, large `Statvfs_t`/`Uvmexp`.
- **Dependencies/integration role:** Used exclusively for `amd64 && netbsd`.
- **Risks/study notes:** Substantial layout differences from NetBSD 32-bit variants; keep arch-conditional handling strict.

### `ztypes_netbsd_arm.go`
- **Purpose:** NetBSD `arm` generated type definitions.
- **Important symbols/config:** 32-bit ABI with explicit alignment pads in time/stat structs; NetBSD routing/BPF/sysctl models.
- **Dependencies/integration role:** ARM NetBSD syscall ABI compatibility for `unix`.
- **Risks/study notes:** Padding fields are critical; manual reinterpretation/unsafe casts are fragile.

### `ztypes_netbsd_arm64.go`
- **Purpose:** NetBSD `arm64` ABI definitions.
- **Important symbols/config:** 64-bit variant of NetBSD layouts; padded `Msghdr`; 64-bit `Statvfs_t`, `Uvmexp`, `BpfTimeval`.
- **Dependencies/integration role:** Arm64 NetBSD syscall data contract.
- **Risks/study notes:** Very close to NetBSD amd64, but treat each file as authoritative rather than assuming full equivalence.

### `ztypes_openbsd_386.go`
- **Purpose:** OpenBSD `386` generated syscall type/layout file.
- **Important symbols/config:** OpenBSD-specific `Statfs_t` with mount metadata blobs, route/if message families, `Sigset_t uint32`, compact `Uvmexp`.
- **Dependencies/integration role:** OpenBSD compatibility layer for `unix` syscalls and network/bpf interfaces.
- **Risks/study notes:** OpenBSD constants/struct fields differ from NetBSD despite BSD family similarity; avoid cross-BSD struct reuse assumptions.

**Cross-file study takeaway:** These `ztypes_*` files are architecture/OS ABI truth tables for `x/sys/unix`; portability work should compare field widths, padding markers, signal/ioctl constants, and per-arch ptrace/network structs before sharing logic.

