# Research: sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_freebsd_riscv64.go

Source group: `group-037166-69c5c33bf94e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_freebsd_riscv64.go`
- **Purpose:** Auto-generated Go ABI mirror for FreeBSD/riscv64 kernel/userland structs, socket types, ptrace, routing, BPF, termios, poll, and filesystem metadata.
- **Important symbols/config:** `//go:build riscv64 && freebsd`; size constants (`SizeofPtr`, `SizeofMsghdr`, etc.); FreeBSD-specific structs like `Statfs_t`, `PtraceLwpInfoStruct`, `IfMsghdr`/`RtMsghdr`, `CapRights`.
- **Dependencies:** Consumed by `golang.org/x/sys/unix` syscall wrappers and any vendored callers (here, runc) needing exact binary layouts.
- **Integration role:** Compile-time arch/OS selection ensures FreeBSD+riscv64 gets correct memory layout for syscalls/ioctl/kevent data exchange.
- **Risks:** Regeneration drift vs kernel headers can silently corrupt syscall marshaling; sensitive to padding/alignment fields (`_`, `Pad*`).
- **Study notes:** Compare with Linux ztypes for same arch to spot semantic differences (e.g., ptrace shapes, poll flags, iface routing structs).

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux_386.go`
- **Purpose:** Linux i386 ABI type definitions for x/sys/unix.
- **Important symbols/config:** `//go:build 386 && linux`; 32-bit widths (`Time_t int32`, `Iovec.Len uint32`), `PtraceRegs` x86 register map, `Taskstats`, `SysvShmDesc`.
- **Dependencies:** Linux headers via `godefs`; used by syscall helpers (`sendmsg`, epoll, stat, termios, shm, crypto netlink structs).
- **Integration role:** Enables 32-bit container/runtime binaries to encode/decode kernel structs correctly.
- **Risks:** 32-bit time/size fields and split high/low timestamp fields in SysV SHM can cause portability bugs if code assumes 64-bit layouts.
- **Study notes:** Track endian/word-size-sensitive constants (`_NCPUBITS=0x20`, cbit masks, ioctl values like `PPS_*`).

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux_amd64.go`
- **Purpose:** Linux amd64 ABI mappings.
- **Important symbols/config:** `//go:build amd64 && linux`; 64-bit `Msghdr`, `Cmsghdr`, `PtraceRegs` (x86_64), `Stat_t`, `Statfs_t`, `LoopInfo`.
- **Dependencies:** Same x/sys syscall layer; base target for most runc Linux deployments.
- **Integration role:** Primary layout source for mainstream Linux host interaction (filesystems, sockets, ptrace, taskstats, IPC).
- **Risks:** Subtle differences vs 32-bit variants (field widths/padding, ioctl constants) can break cross-arch assumptions in shared code.
- **Study notes:** Treat as reference baseline; diff against other arch files for portability audits.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux_arm.go`
- **Purpose:** Linux 32-bit ARM ABI mappings.
- **Important symbols/config:** `//go:build arm && linux`; 32-bit pointer/long; ARM-specific `PtraceRegs` (`Uregs [18]uint32`); `EpollEvent` includes `PadFd`.
- **Dependencies:** Arch-selected by Go build tags in x/sys callers.
- **Integration role:** Supports syscall correctness on ARMv7/armhf style environments.
- **Risks:** Struct padding differs from i386 despite both being 32-bit; direct cast/reinterpret patterns are fragile.
- **Study notes:** Pay attention to signedness differences (`uint8` vs `int8` in name buffers) when converting to strings.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux_arm64.go`
- **Purpose:** Linux arm64 ABI mappings.
- **Important symbols/config:** `//go:build arm64 && linux`; AArch64 `PtraceRegs` (`Regs [31]uint64` + `Sp/Pc/Pstate`); 64-bit message/header types.
- **Dependencies:** Used by x/sys wrappers for networking, ptrace, epoll, fs stats, taskstats.
- **Integration role:** Critical for modern ARM servers and cloud hosts running container workloads.
- **Risks:** Similar to amd64 but not identical (some field ordering/padding and legacy structs differ).
- **Study notes:** Compare with `linux_amd64` to isolate truly common portable assumptions.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux_loong64.go`
- **Purpose:** Linux loong64 ABI mappings.
- **Important symbols/config:** `//go:build loong64 && linux`; loongarch `PtraceRegs` with `Era/Badv`; 64-bit syscall struct widths.
- **Dependencies:** Same x/sys generation pipeline; newer architecture support path.
- **Integration role:** Ensures runc/x/sys can build and run on LoongArch Linux with correct ABI.
- **Risks:** Newer arch support may lag kernel evolution; ptrace/reg and perf details more likely to change.
- **Study notes:** Validate constants and struct shape against kernel headers when upgrading x/sys.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux_mips.go`
- **Purpose:** Linux 32-bit MIPS ABI mappings.
- **Important symbols/config:** `//go:build mips && linux`; MIPS-specific signal constants (`SIG_BLOCK=1..3`, `_C__NSIG=0x80`), reversed `CBitFieldMaskBit*`, `BLKPG=0x20001269`, `PIDFD_NONBLOCK=0x80`.
- **Dependencies:** x/sys syscall marshaling for MIPS big-endian 32-bit.
- **Integration role:** Supports container runtime portability on legacy/embedded MIPS.
- **Risks:** Endianness-sensitive bitmask ordering and nonstandard constants can break generic bit operations.
- **Study notes:** Do not assume Linux constants are identical across arches; MIPS is a strong counterexample.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux_mips64.go`
- **Purpose:** Linux mips64 ABI mappings.
- **Important symbols/config:** `//go:build mips64 && linux`; 64-bit widths but MIPS-specific constants/signals retained (`_C__NSIG=0x80`, SIG values 1/2/3, `BLKPG=0x20001269`, `PIDFD_NONBLOCK=0x80`).
- **Dependencies:** MIPS64 syscall wrappers in x/sys.
- **Integration role:** Big-endian 64-bit MIPS correctness for networking/fs/ptrace/ipc.
- **Risks:** Mixed generic-64-bit and MIPS-specific semantics can mislead portability work.
- **Study notes:** Contrast with mips64le for endianness and bitmask direction differences.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux_mips64le.go`
- **Purpose:** Linux mips64 little-endian ABI mappings.
- **Important symbols/config:** `//go:build mips64le && linux`; largely mips64-equivalent layout with LE-ordered bitmask constants.
- **Dependencies:** Selected for little-endian MIPS64 targets.
- **Integration role:** Same syscall interoperability role as mips64, LE flavor.
- **Risks:** Confusing mips64 vs mips64le bit ordering/constants can cause subtle CPU-set or flag bugs.
- **Study notes:** Treat BE/LE variants as separate ABI contracts despite similar field lists.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux_mipsle.go`
- **Purpose:** Linux 32-bit little-endian MIPS ABI mappings.
- **Important symbols/config:** `//go:build mipsle && linux`; 32-bit time/pointer widths; `_C__NSIG=0x80`; LE `CBitFieldMaskBit*`; `PIDFD_NONBLOCK=0x800`.
- **Dependencies:** x/sys marshaling for mipsle.
- **Integration role:** Needed for embedded/legacy mipsle runtime compatibility.
- **Risks:** Differs from `mips` in bit ordering and some constants; do not merge logic blindly.
- **Study notes:** For portability tests, pair with `mips` as a mandatory endian regression set.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux_ppc.go`
- **Purpose:** Linux 32-bit PowerPC ABI mappings.
- **Important symbols/config:** `//go:build ppc && linux`; PPC `PtraceRegs` (`Gpr`, `Nip`, `Msr`, etc.), big-endian-style cbit mask ordering, 32-bit widths.
- **Dependencies:** x/sys for ppc syscall ABI.
- **Integration role:** PowerPC 32-bit compatibility path.
- **Risks:** Register struct and endian-sensitive masks differ strongly from x86/arm paths.
- **Study notes:** Watch termios and epoll field ordering/padding differences on ppc.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux_ppc64.go`
- **Purpose:** Linux ppc64 (big-endian) ABI mappings.
- **Important symbols/config:** `//go:build ppc64 && linux`; 64-bit widths; PPC64 `PtraceRegs`; BE-style `CBitFieldMaskBit*`; `BLKPG=0x20001269`.
- **Dependencies:** x/sys syscall wrappers for ppc64.
- **Integration role:** 64-bit PPC runtime support in containerized environments.
- **Risks:** Constant differences vs ppc64le (bitmask orientation, some struct signedness) can break shared assumptions.
- **Study notes:** Verify endian-dependent code paths explicitly with ppc64 + ppc64le comparisons.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux_ppc64le.go`
- **Purpose:** Linux ppc64 little-endian ABI mappings.
- **Important symbols/config:** `//go:build ppc64le && linux`; 64-bit layouts similar to ppc64 but LE bitmask constants; includes `RISCVHWProbePairs`? no (only in riscv file).
- **Dependencies:** x/sys on ppc64le hosts.
- **Integration role:** Common modern POWER Linux deployment target.
- **Risks:** Easy to conflate with ppc64; endianness alters bit semantics.
- **Study notes:** If debugging cross-platform failures, inspect cbit masks and ioctl constants first.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux_riscv64.go`
- **Purpose:** Linux riscv64 ABI mappings.
- **Important symbols/config:** `//go:build riscv64 && linux`; RISC-V register map in `PtraceRegs`; unique `RISCVHWProbePairs` and many `RISCV_HWPROBE_*` constants.
- **Dependencies:** x/sys syscall wrappers plus hardware-capability probing APIs.
- **Integration role:** Standard ABI types plus RISC-V feature discovery integration for runtime capability decisions.
- **Risks:** HWProbe constant set may evolve with kernel ISA extension support; stale vendor copy can miss features.
- **Study notes:** This file is the key source for RISC-V extension flag definitions used in userspace detection logic.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux_s390x.go`
- **Purpose:** Linux s390x ABI mappings.
- **Important symbols/config:** `//go:build s390x && linux`; `PtraceRegs` composed of `PtracePsw`, `PtraceFpregs`, `PtracePer`; `FADV_*` values differ (`DONTNEED=6`, `NOREUSE=7`).
- **Dependencies:** x/sys for IBM Z syscall interactions.
- **Integration role:** Enables correct ptrace/perf/fs/socket struct exchanges on s390x.
- **Risks:** Non-x86 constants and highly specialized ptrace layout are easy portability traps.
- **Study notes:** Flag-value differences on s390x should be explicitly tested in any arch-generic advisory/optimization code.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_linux_sparc64.go`
- **Purpose:** Linux sparc64 ABI mappings.
- **Important symbols/config:** `//go:build sparc64 && linux`; special constants (`OPEN_TREE_CLOEXEC=0x400000`, `POLLRDHUP=0x800`, `PIDFD_NONBLOCK=0x4000`), SPARC `PtraceRegs`.
- **Dependencies:** x/sys on sparc64.
- **Integration role:** ABI correctness for less common SPARC deployments.
- **Risks:** Multiple constant deviations from “typical Linux” values can silently break feature flags.
- **Study notes:** Treat this file as a high-variance case for arch-agnostic constant handling.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_netbsd_386.go`
- **Purpose:** NetBSD 386 ABI types for x/sys/unix.
- **Important symbols/config:** `//go:build 386 && netbsd`; `Statvfs_t` (not Linux-style `Statfs_t`), NetBSD routing/interface message structs, `Sysctlnode`, `Uvmexp`.
- **Dependencies:** NetBSD kernel headers through `types_netbsd.go`.
- **Integration role:** Provides syscall and ioctl struct compatibility for NetBSD/i386.
- **Risks:** BSD networking and fs-stat structs differ materially from Linux; portability assumptions around `if_msghdr`, `kevent_t` are unsafe.
- **Study notes:** NetBSD exports rich VM/sysctl structs (`Uvmexp`, `Clockinfo`) that may be used by monitoring code.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_netbsd_amd64.go`
- **Purpose:** NetBSD amd64 ABI mappings.
- **Important symbols/config:** `//go:build amd64 && netbsd`; 64-bit padded `Msghdr`, `Stat_t`, `BpfHdr`; same NetBSD-specific control-plane structs.
- **Dependencies:** NetBSD amd64 syscall wrappers.
- **Integration role:** Main NetBSD 64-bit target support for file/socket/event/sysctl operations.
- **Risks:** Padding fields (`Pad_cgo_*`) are required ABI glue; skipping them in manual parsing breaks alignment.
- **Study notes:** Compare with NetBSD 386 to learn how the same OS API shifts across word sizes.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_netbsd_arm.go`
- **Purpose:** NetBSD 32-bit ARM ABI mappings.
- **Important symbols/config:** `//go:build arm && netbsd`; 32-bit pointer sizes with many explicit pad fields; `Statvfs_t` and networking/routing/BPF structs preserved.
- **Dependencies:** NetBSD/arm syscall interface.
- **Integration role:** Ensures correct kernel struct exchange on ARM NetBSD devices.
- **Risks:** Mixed 64-bit counters in 32-bit ABI plus padding can cause serialization mistakes.
- **Study notes:** Useful for understanding how NetBSD keeps cross-arch logical API parity via arch-specific packing.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_netbsd_arm64.go`
- **Purpose:** NetBSD arm64 ABI mappings.
- **Important symbols/config:** `//go:build arm64 && netbsd`; 64-bit variant of NetBSD struct set with padded `Msghdr`, `BpfProgram`, `Stat_t`.
- **Dependencies:** NetBSD arm64 syscall wrappers.
- **Integration role:** Arm64 NetBSD compatibility for sockets, events, fs stats, routing, sysctl.
- **Risks:** Although close to netbsd/amd64, alignment/padding should still be treated as arch-specific contract.
- **Study notes:** Cross-check with netbsd/amd64 for shared behavior and with netbsd/arm for width-driven changes.

### FILE: `sources/virtualization-containers/runc/vendor/golang.org/x/sys/unix/ztypes_openbsd_386.go`
- **Purpose:** OpenBSD i386 ABI mappings.
- **Important symbols/config:** `//go:build 386 && openbsd`; OpenBSD `Statfs_t`, routing (`RtMsghdr`), interface data, BPF header with `Ifidx/Flowid/Drops`, `Sigset_t uint32`.
- **Dependencies:** OpenBSD header extraction via `types_openbsd.go`.
- **Integration role:** ABI glue for OpenBSD syscall usage in x/sys/runc dependency chain.
- **Risks:** OpenBSD constants and structs diverge from both Linux and NetBSD (e.g., `AT_*` flag values, BPF/OpenBSD routing layouts).
- **Study notes:** OpenBSD file is a good reference for BSD-family divergence in socket/routing/event and fs-stat metadata.

