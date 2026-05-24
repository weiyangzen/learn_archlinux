# Research: sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsysnum_openbsd_riscv64.go

Source group: `group-037652-2b9ec42cbbf9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsysnum_openbsd_riscv64.go`
- **Purpose:** Generated OpenBSD/riscv64 syscall-number table (`SYS_*`) for `golang.org/x/sys/unix`.
- **Important symbols/configuration:** Build tag `riscv64 && openbsd`; large constant block mapping names to syscall IDs; explicit deprecation note to prefer libc wrappers over direct syscalls.
- **Dependencies:** Generated from OpenBSD `syscalls.master` via `mksysnum.go`; consumed by syscall wrapper code in the same package.
- **Integration role:** Architecture/OS-specific numeric source of truth for low-level syscall dispatch.
- **Risks:** Number drift if generated data lags upstream OpenBSD; use of deprecated direct syscall path can create ABI/compat issues.
- **Study notes:** Trace where `SYS_*` constants are referenced in OpenBSD-specific wrapper/assembly files to confirm active call paths.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/zsysnum_zos_s390x.go`
- **Purpose:** Generated syscall/service-number catalog for z/OS s390x, far broader than POSIX kernel syscalls (includes libc/runtime entrypoints and aliases).
- **Important symbols/configuration:** Build tag `zos && s390x`; huge `SYS_*` constant set with many synonym pairs sharing the same value.
- **Dependencies:** Generated alongside `zsyscall_zos_s390x.go` and `zsymaddr_zos_s390x.s` via `mksyscall_zos_s390x.go`.
- **Integration role:** Numeric backbone for z/OS call dispatch/trampoline generation in `x/sys/unix`.
- **Risks:** High maintenance and audit complexity due to table size and alias density; misusing a synonym can obscure intent during debugging.
- **Study notes:** Group symbols by domain (POSIX, socket, pthread, math, locale, `_A` variants) before deeper analysis; verify which subsets are actually referenced by wrappers.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_aix_ppc.go`
- **Purpose:** Generated AIX 32-bit PPC ABI type/layout definitions for Unix structs and constants.
- **Important symbols/configuration:** Build tag `ppc && aix`; 32-bit model (`SizeofPtr=4`, `_C_long=int32`, `off=int32`, `Time_t=int32`); key structs (`Stat_t`, `Msghdr`, `FdSet`, `Termios`, `Statfs_t`).
- **Dependencies:** Produced from `types_aix.go` via `cgo -godefs` + `mkpost.go`; used by AIX syscall/socket marshalling code.
- **Integration role:** Guarantees Go struct field order/size match AIX kernel/libc ABI on ppc.
- **Risks:** 32-bit truncation boundaries (`off`, timeval/time_t, iovec length) and strict layout/padding sensitivity.
- **Study notes:** Compare with ppc64 variant for width/padding deltas before changing shared AIX logic.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_aix_ppc64.go`
- **Purpose:** Generated AIX 64-bit PPC ABI type/layout definitions.
- **Important symbols/configuration:** Build tag `ppc64 && aix`; 64-bit model (`SizeofPtr=8`, `_C_long=int64`, `off=int64`, `Time_t=int64`), widened `Iovec.Len`, `Msghdr` size `0x30`, `Sigset_t` as `[4]uint64`.
- **Dependencies:** Same generation pipeline as ppc variant; consumed by ppc64 AIX syscall bindings.
- **Integration role:** 64-bit ABI contract for struct marshalling and syscall argument correctness.
- **Risks:** Hidden incompatibilities vs ppc (e.g., `Stat_t` layout includes `Ssize`/`Size` split and padding); wrong shared assumptions can break binary compatibility.
- **Study notes:** Audit any cross-arch AIX helpers for assumptions about `off`, `FdSet`, and `Sigset_t` representation.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_darwin_amd64.go`
- **Purpose:** Generated Darwin amd64 ABI structs/constants for filesystem, socket, routing, BPF, proc, IPC, and terminal APIs.
- **Important symbols/configuration:** Build tag `amd64 && darwin`; includes advanced Darwin-specific structs (`XVSockPCB`, `XSocket`, `IfMsghdr2`, `KinfoProc`, SysV IPC descriptors).
- **Dependencies:** Generated from `types_darwin.go`; used across Darwin syscall wrappers and socket/control-message helpers.
- **Integration role:** Type/size authority for marshalling kernel-facing data on macOS x86_64.
- **Risks:** Highly layout-sensitive areas (routing/BPF/proc structs); even small field/padding mistakes can corrupt parsing.
- **Study notes:** Treat `Sizeof*` constants as ABI assertions; validate call sites that manually cast or slice raw bytes.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_darwin_arm64.go`
- **Purpose:** Generated Darwin arm64 ABI structs/constants; functionally parallel to amd64 file.
- **Important symbols/configuration:** Build tag `arm64 && darwin`; same major struct families and constant sets as amd64.
- **Dependencies:** Same darwin generation source; selected at build by GOARCH.
- **Integration role:** Ensures Apple Silicon binaries use correct ABI layouts while sharing higher-level Unix API code.
- **Risks:** Architecture split can hide subtle divergence over time; cross-arch assumptions in shared darwin code are brittle.
- **Study notes:** Diff against amd64 periodically to detect unintended generator or platform drift.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_dragonfly_amd64.go`
- **Purpose:** Generated DragonFly BSD amd64 ABI definitions for core Unix/kernel interfaces.
- **Important symbols/configuration:** Build tag `amd64 && dragonfly`; includes `IfMsghdr`/`RtMsghdr` families, BPF layouts, kevent, poll, sockaddr variants.
- **Dependencies:** Generated from `types_dragonfly.go`; consumed by DragonFly-specific syscall and netlink/routing parsing code.
- **Integration role:** Provides exact in-memory contracts for DragonFly kernel interactions.
- **Risks:** Network/routing structs are version- and layout-sensitive; constant mismatches (e.g., `AT_*`, `POLL*`) can change behavior subtly.
- **Study notes:** Prioritize routing and interface message structs when debugging cross-BSD behavior differences.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_freebsd_386.go`
- **Purpose:** Generated FreeBSD 386 ABI type map and constants.
- **Important symbols/configuration:** Build tag `386 && freebsd`; 32-bit pointer model with several 64-bit kernel fields; includes ptrace register/siginfo structs and mixed `ifData` compatibility layers.
- **Dependencies:** Generated from `types_freebsd.go` (`-godefs`); used by 386 syscall wrappers and low-level tooling (ptrace, routing, BPF).
- **Integration role:** Compatibility bridge between FreeBSD kernel structs and 32-bit Go binaries.
- **Risks:** High risk of truncation/misalignment in pointer-sized fields (`Iovec`, ptrace IO, kevent ident width differences vs 64-bit).
- **Study notes:** Review `ifMsghdr` (internal) vs exported `IfMsghdr` mapping carefully; this file carries explicit compat shape translations.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_freebsd_amd64.go`
- **Purpose:** Generated FreeBSD amd64 ABI definitions.
- **Important symbols/configuration:** Build tag `amd64 && freebsd`; 64-bit-native layouts for stat, iovec, kevent, ptrace regs (`Reg`/`FpReg`), BPF zero-copy structs.
- **Dependencies:** Same FreeBSD generator path; consumed by amd64 runtime syscall and net/proc parsing code.
- **Integration role:** Primary 64-bit FreeBSD layout reference for `x/sys/unix`.
- **Risks:** Coupling to kernel struct evolution (routing/BPF/ptrace); unsafe casts are particularly fragile.
- **Study notes:** Compare with 386/arm files to isolate ABI-translation logic vs shared semantic logic.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_freebsd_arm.go`
- **Purpose:** Generated FreeBSD ARM (32-bit) ABI definitions.
- **Important symbols/configuration:** Build tag `arm && freebsd`; hybrid width layouts (`Timespec`/`Timeval` with padding, 32-bit pointers); ARM-specific `Reg`/`FpReg` and padded `Kevent_t`.
- **Dependencies:** Generated with `-fsigned-char`; consumed by arm syscall and ptrace paths.
- **Integration role:** Ensures 32-bit ARM FreeBSD binaries marshal kernel data correctly.
- **Risks:** Padding/alignment errors are easy here due to mixed 32/64 fields and explicit anonymous padding.
- **Study notes:** Any struct reinterpretation code should be rechecked against this file specifically, not inferred from amd64.

### FILE: `sources/virtualization-containers/skopeo/vendor/golang.org/x/sys/unix/ztypes_freebsd_arm64.go`
- **Purpose:** Generated FreeBSD ARM64 ABI definitions.
- **Important symbols/configuration:** Build tag `arm64 && freebsd`; 64-bit field widths with ARM64 register/FP layouts (`Reg`, `FpReg`), plus standard FreeBSD routing/BPF/socket structs.
- **Dependencies:** Same FreeBSD generation pipeline with signed-char mode; selected for arm64 builds.
- **Integration role:** ABI source for FreeBSD arm64 syscall interfaces and low-level diagnostics.
- **Risks:** Architecture-specific register and ptrace structures are easy to misuse if code assumes x86 register shape.
- **Study notes:** For cross-arch ptrace/debug code, branch explicitly on FreeBSD arch-specific `Reg` shape and `PtraceIoDesc.Len` width.

