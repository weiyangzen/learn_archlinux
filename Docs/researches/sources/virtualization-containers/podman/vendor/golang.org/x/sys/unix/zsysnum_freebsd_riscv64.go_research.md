# Research: sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsysnum_freebsd_riscv64.go

Source group: `group-035867-5916c440b89b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsysnum_freebsd_arm64.go`
- **Purpose:** Generated syscall-number table for `freebsd/arm64` in `golang.org/x/sys/unix`.
- **Important symbols/config:** Build tag `//go:build arm64 && freebsd`; large `const` block of `SYS_*` numeric IDs; generated from FreeBSD `syscalls.master` on `stable/12`.
- **Dependencies:** FreeBSD kernel syscall ABI and the `mksysnum.go` generator.
- **Integration role:** Provides canonical numbers used by low-level syscall wrappers in this vendored unix package when compiling for FreeBSD ARM64.
- **Risks:** ABI drift if kernel baseline changes; easy to break if manually edited (explicitly forbidden); subtle bugs if numbers mismatch other generated syscall wrapper files.
- **Study notes:** This file is effectively data; review generator inputs/version pinning rather than line-level constants.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsysnum_freebsd_riscv64.go`
- **Purpose:** Same as above, but for `freebsd/riscv64`.
- **Important symbols/config:** Build tag `//go:build riscv64 && freebsd`; `SYS_*` constants mirror FreeBSD stable/12 numbering.
- **Dependencies:** Same FreeBSD source-of-truth and generation pipeline.
- **Integration role:** Architecture selector for syscall IDs on FreeBSD RISC-V builds.
- **Risks:** Cross-arch assumptions in callers can fail if they assume Linux-style numbering or fixed values across OSes.
- **Study notes:** Content is near-identical to FreeBSD ARM64 table; difference is compile-time target gating.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsysnum_linux_386.go`
- **Purpose:** Syscall-number map for `linux/386`.
- **Important symbols/config:** Build tag `//go:build 386 && linux`; includes legacy entries (`SYS_SOCKETCALL`, old stat variants) plus modern additions (`IO_URING_*`, `LANDLOCK_*`, `*_TIME64`).
- **Dependencies:** Linux UAPI `asm/unistd.h` for 32-bit x86 and `linux/mksysnum.go`.
- **Integration role:** Enables raw syscalls on 32-bit Linux where numbering differs materially from amd64/arm64.
- **Risks:** 32-bit compatibility traps (time64 migration, legacy syscall aliases); accidental use of deprecated IDs by higher layers.
- **Study notes:** Good reference for historical syscall evolution and where time64 split happened on 32-bit ABIs.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsysnum_linux_amd64.go`
- **Purpose:** Syscall table for `linux/amd64`.
- **Important symbols/config:** Build tag `//go:build amd64 && linux`; numbering starts at `SYS_READ=0`; sparse modern tail (`424+`) for newer kernel features.
- **Dependencies:** x86_64 `asm/unistd.h` and generator.
- **Integration role:** Primary syscall-ID source for most Linux server/container builds on x86_64.
- **Risks:** Newer constants may exist here before runtime/kernel supports them; callers must still handle `ENOSYS`.
- **Study notes:** Compare against 386 to spot ABI differences (no `socketcall`, different base ordering, no 32-bit-specific compatibility calls).

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsysnum_linux_arm.go`
- **Purpose:** Syscall-number constants for `linux/arm` (32-bit ARM).
- **Important symbols/config:** Build tag `//go:build arm && linux`; includes ARM-specific names like `SYS_ARM_FADVISE64_64`, `SYS_ARM_SYNC_FILE_RANGE`, and `SYS_SYSCALL_MASK`.
- **Dependencies:** ARM UAPI syscall header and generator.
- **Integration role:** Target-specific raw syscall mapping for 32-bit ARM binaries.
- **Risks:** Mixed legacy/new numbering, 32-bit time transition complexity, and ARM-specific aliases can confuse portable code.
- **Study notes:** This table shows how ARM diverges from both x86_32 and arm64 despite many shared syscall names.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsysnum_linux_arm64.go`
- **Purpose:** Syscall table for `linux/arm64`.
- **Important symbols/config:** Build tag `//go:build arm64 && linux`; “generic modern” ordering (starts with `IO_*`, xattr, fd ops) and includes recent syscalls up to `OPEN_TREE_ATTR`.
- **Dependencies:** arm64 `asm/unistd.h` and generator.
- **Integration role:** Canonical IDs for AArch64 syscall wrappers.
- **Risks:** Gaps/reserved ranges (e.g., jump around `ARCH_SPECIFIC_SYSCALL`/`WAIT4`) are intentional; hardcoding contiguous assumptions is unsafe.
- **Study notes:** Useful baseline for newer Linux ABIs; compare with loong64 for near-parity.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsysnum_linux_loong64.go`
- **Purpose:** Syscall constants for `linux/loong64`.
- **Important symbols/config:** Build tag `//go:build loong64 && linux`; structure closely follows arm64-style modern table.
- **Dependencies:** loong64 UAPI headers and generator.
- **Integration role:** Enables raw syscall support on LoongArch64 builds.
- **Risks:** New/less-common architecture means higher risk of ecosystem assumptions based on amd64 numbers.
- **Study notes:** Near arm64 parity, but observed numeric/name gaps should be treated as ABI-defined, not generation bugs.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsysnum_linux_mips.go`
- **Purpose:** Syscall mapping for `linux/mips` (o32-style numbering).
- **Important symbols/config:** Build tag `//go:build mips && linux`; base offset at `4000`; many `UNUSED`/`RESERVED` entries preserved.
- **Dependencies:** MIPS UAPI headers and generator.
- **Integration role:** Provides ABI-correct syscall IDs for 32-bit MIPS builds.
- **Risks:** Offset-based numbering and legacy compatibility entries make cross-arch assumptions especially error-prone.
- **Study notes:** Treat as architecture ABI artifact; compare with `mipsle` for endianness-targeted build gating.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsysnum_linux_mips64.go`
- **Purpose:** Syscall table for `linux/mips64`.
- **Important symbols/config:** Build tag `//go:build mips64 && linux`; base offset at `5000`; includes modern tail (`5424+`) and reserved slots.
- **Dependencies:** MIPS64 syscall header and generator.
- **Integration role:** Raw syscall IDs for big-endian MIPS64 targets.
- **Risks:** Presence of reserved numbers and non-contiguous ranges; brittle if code expects generic Linux numbering patterns.
- **Study notes:** Compare directly with `mips64le`; values are expected to match while build tags split endianness targets.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsysnum_linux_mips64le.go`
- **Purpose:** Syscall constants for `linux/mips64le`.
- **Important symbols/config:** Build tag `//go:build mips64le && linux`; essentially same numeric map as mips64 with little-endian target selection.
- **Dependencies:** mips64le UAPI header and generation script.
- **Integration role:** Architecture/endianness-specific switch for syscall numbers.
- **Risks:** Semantic mismatch risk comes from ABI assumptions in callers, not from this data file itself.
- **Study notes:** Good pairwise check file with `mips64` when auditing generator consistency.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsysnum_linux_mipsle.go`
- **Purpose:** Syscall-number table for `linux/mipsle` (32-bit little-endian MIPS).
- **Important symbols/config:** Build tag `//go:build mipsle && linux`; same 4000-offset style and legacy-rich set as `mips`.
- **Dependencies:** mipsle kernel headers and generator.
- **Integration role:** Supplies little-endian 32-bit MIPS syscall IDs.
- **Risks:** Large legacy surface (`SOCKETCALL`, old stat/sysctl forms) plus modern additions can mislead portability layers.
- **Study notes:** Compare against `mips` for parity; differences should generally be build-target gating rather than syscall semantics.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsysnum_linux_ppc.go`
- **Purpose:** Syscall constants for `linux/ppc` (32-bit PowerPC).
- **Important symbols/config:** Build tag `//go:build ppc && linux`; contains classic 32-bit Linux entries and modern appended syscalls.
- **Dependencies:** PPC UAPI `unistd.h` and generator.
- **Integration role:** Raw syscall mapping for 32-bit PPC builds.
- **Risks:** Legacy/deprecated syscall names remain for ABI compatibility; new code should avoid relying on obsolete interfaces.
- **Study notes:** Similar profile to 386/arm tables: historical baggage plus time64-era additions.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsysnum_linux_ppc64.go`
- **Purpose:** Syscall map for `linux/ppc64`.
- **Important symbols/config:** Build tag `//go:build ppc64 && linux`; mixes classic numbering lineage with modern syscalls through recent kernels.
- **Dependencies:** ppc64 headers and generation pipeline.
- **Integration role:** Backend numeric source for ppc64 raw syscall invocations.
- **Risks:** Non-uniform numbering versus amd64/arm64 can break shared low-level code that assumes one Linux syscall namespace.
- **Study notes:** Pair with `ppc64le`; main distinction here is target endianness build selection.

### `sources/virtualization-containers/podman/vendor/golang.org/x/sys/unix/zsysnum_linux_ppc64le.go`
- **Purpose:** Syscall-number constants for `linux/ppc64le`.
- **Important symbols/config:** Build tag `//go:build ppc64le && linux`; table closely mirrors ppc64.
- **Dependencies:** ppc64le UAPI headers and generator.
- **Integration role:** Provides little-endian PPC64 syscall IDs at compile time.
- **Risks:** Caller-side portability assumptions remain the key risk; file itself is generated static data.
- **Study notes:** Useful for validating arch coverage breadth in vendored `x/sys/unix`; expect near-identical symbol set with ppc64.

