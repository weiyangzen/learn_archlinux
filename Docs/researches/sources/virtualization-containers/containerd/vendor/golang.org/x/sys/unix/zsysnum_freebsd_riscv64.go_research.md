# Research: sources/virtualization-containers/containerd/vendor/golang.org/x/sys/unix/zsysnum_freebsd_riscv64.go

Source group: `group-029163-62d2f64b1408`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `zsysnum_freebsd_arm64.go`
- Purpose: Generated syscall-number table for `golang.org/x/sys/unix` on FreeBSD/ARM64.
- Important symbols/configuration: `//go:build arm64 && freebsd`; large `const` block mapping `SYS_*` names to FreeBSD stable/12 numbers (includes jail, capsicum, kqueue, ACL/MAC, time, IPC, sockets).
- Dependencies: Generated from FreeBSD `syscalls.master` via `mksysnum.go`; consumed by unix syscall wrappers in the same package.
- Integration role: Provides the numeric ABI contract used by low-level `Syscall`/`RawSyscall` paths when building containerd vendored code for FreeBSD ARM64.
- Risks: If generator input/version drifts from runtime kernel ABI, wrong syscall numbers can cause subtle runtime failures.
- Study notes: This table is policy-free data; correctness depends on regeneration discipline, not hand edits.

### `zsysnum_freebsd_riscv64.go`
- Purpose: Same as above for FreeBSD/RISC-V64.
- Important symbols/configuration: `//go:build riscv64 && freebsd`; `SYS_*` list closely matches ARM64 FreeBSD table.
- Dependencies: Same FreeBSD `stable/12` `syscalls.master` source and generator pipeline.
- Integration role: Architecture-specific numeric backend for unix package on FreeBSD RISC-V64 targets.
- Risks: Cross-arch assumptions are dangerous even if tables currently look identical; ABI changes must be regenerated per arch/branch.
- Study notes: Near-identity with ARM64 suggests shared FreeBSD syscall numbering policy for these 64-bit arches in this source baseline.

### `zsysnum_linux_386.go`
- Purpose: Linux i386 syscall-number constants for vendored `x/sys/unix`.
- Important symbols/configuration: `//go:build 386 && linux`; includes legacy calls (`SYS_SOCKETCALL`, old stat variants, `*_32`, `*_TIME64`) plus modern calls (`io_uring`, `openat2`, Landlock, etc.).
- Dependencies: Generated from i386 `asm/unistd.h` via `linux/mksysnum.go`.
- Integration role: Enables correct syscall dispatch for 32-bit x86 builds where numbering and compatibility layers differ from amd64.
- Risks: i386 has heavy historical baggage; mixing “old” and modern constants increases chance of choosing incompatible entrypoints.
- Study notes: Presence of explicit `*_TIME64` syscalls is key for Y2038-safe paths on 32-bit Linux.

### `zsysnum_linux_amd64.go`
- Purpose: Linux amd64 syscall-number map.
- Important symbols/configuration: `//go:build amd64 && linux`; canonical amd64 numbering starting at `SYS_READ=0`; includes modern additions through `SYS_OPEN_TREE_ATTR=467`.
- Dependencies: Generated from amd64 `asm/unistd.h`.
- Integration role: Primary syscall-number source for most Linux containerd deployments on x86_64.
- Risks: New kernel features may exist before vendored table refresh; callers must handle `ENOSYS` for unavailable runtime syscalls.
- Study notes: Has sparse ranges/jumps (e.g., newer blocks near 424+) that reflect kernel evolution, not mistakes.

### `zsysnum_linux_arm.go`
- Purpose: Linux 32-bit ARM syscall constants.
- Important symbols/configuration: `//go:build arm && linux`; includes ARM-specific entries (`SYS_SYSCALL_MASK`, `SYS_ARM_FADVISE64_64`, `SYS_ARM_SYNC_FILE_RANGE`) and both legacy + modern calls.
- Dependencies: Generated from ARM `asm/unistd.h`.
- Integration role: ARM EABI numeric layer for unix package syscall wrappers.
- Risks: 32-bit ABI quirks (time64 split, ARM-specific call variants) make portability bugs likely if code assumes amd64 numbering/semantics.
- Study notes: Socket syscalls are direct numbered entries here (not only `socketcall` style), showing ARM ABI divergence from older i386 style.

### `zsysnum_linux_arm64.go`
- Purpose: Linux AArch64 syscall-number table.
- Important symbols/configuration: `//go:build arm64 && linux`; asm-generic-style numbering (`SYS_IO_SETUP=0`), broad modern syscall coverage.
- Dependencies: Generated from arm64 `asm/unistd.h`.
- Integration role: Numeric syscall backbone for arm64 container/runtime builds.
- Risks: Calls may compile but fail on older kernels lacking newer numbers; runtime feature probing still required.
- Study notes: 64-bit ABI avoids many `*_TIME64` dual-entry complexities seen on 32-bit arches.

### `zsysnum_linux_loong64.go`
- Purpose: Linux LoongArch64 syscall constants.
- Important symbols/configuration: `//go:build loong64 && linux`; numbering pattern closely follows arm64/asm-generic layout.
- Dependencies: Generated from loong64 `asm/unistd.h`.
- Integration role: Enables unix package portability to loong64 targets in vendored containerd builds.
- Risks: Newer architecture support can lag in downstream tooling/tests despite table presence.
- Study notes: Very similar shape to arm64 table, useful for cross-checking asm-generic syscall evolution.

### `zsysnum_linux_mips.go`
- Purpose: Linux MIPS (o32) syscall-number map.
- Important symbols/configuration: `//go:build mips && linux`; numbering base starts at `4000`; many `UNUSED/RESERVED` entries and legacy forms.
- Dependencies: Generated from mips `asm/unistd.h`.
- Integration role: Correct numeric translation layer for MIPS32 builds where syscall IDs are offset and ABI-specific.
- Risks: High risk of confusion across MIPS ABIs (o32/n32/n64) due to different bases and call availability.
- Study notes: Contains both very old interfaces and modern additions, reflecting long ABI continuity requirements.

### `zsysnum_linux_mips64.go`
- Purpose: Linux MIPS64 syscall constants.
- Important symbols/configuration: `//go:build mips64 && linux`; numbering base starts at `5000`; includes modern syscall block and newer fs/security calls.
- Dependencies: Generated from mips64 `asm/unistd.h`.
- Integration role: 64-bit MIPS syscall numbering source for unix package.
- Risks: Easy to misapply mips32 vs mips64 constants; numeric overlap assumptions are invalid.
- Study notes: Shares broad structure with mips64le; endian changes do not change syscall numbering table shape.

### `zsysnum_linux_mips64le.go`
- Purpose: Linux MIPS64 little-endian syscall-number table.
- Important symbols/configuration: `//go:build mips64le && linux`; same `5000`-based family and modern syscall tail.
- Dependencies: Generated from mips64le `asm/unistd.h`.
- Integration role: LE variant of MIPS64 syscall constants for vendored unix package builds.
- Risks: Endianness does not alter syscall IDs but still affects surrounding struct ABI/memory layout in wrappers.
- Study notes: Practically mirrors `mips64`; maintenance should keep both regenerated together.

### `zsysnum_linux_mipsle.go`
- Purpose: Linux MIPS little-endian (32-bit/o32) syscall constants.
- Important symbols/configuration: `//go:build mipsle && linux`; `4000`-base numbering, legacy/reserved entries, plus modern syscall additions and time64 block.
- Dependencies: Generated from mipsle `asm/unistd.h`.
- Integration role: LE MIPS32 numeric syscall backend.
- Risks: Same o32 complexity as mips; additional risk of stale legacy constants being accidentally preferred in higher-level code.
- Study notes: Compare with `mips` to track endianness parity and with `mips64*` to avoid ABI mix-ups.

### `zsysnum_linux_ppc.go`
- Purpose: Linux 32-bit PowerPC syscall-number map.
- Important symbols/configuration: `//go:build ppc && linux`; includes classic legacy entries and modern/syscall-tail entries up to recent kernels.
- Dependencies: Generated from ppc `asm/unistd.h`.
- Integration role: Numeric syscall definitions for ppc builds of unix package.
- Risks: 32-bit platform keeps compatibility baggage; choosing wrong variant around time/futex/syscall evolution can break behavior.
- Study notes: Good reference for how ppc32 retains historical numbering while still appending modern interfaces.

### `zsysnum_linux_ppc64.go`
- Purpose: Linux 64-bit PowerPC syscall constants.
- Important symbols/configuration: `//go:build ppc64 && linux`; largely historical PPC numbering lineage with modern appended syscalls.
- Dependencies: Generated from ppc64 `asm/unistd.h`.
- Integration role: Syscall-number source for big-endian ppc64 builds.
- Risks: Similar numeric table to ppc64le, but runtime ABI still differs by endianness/data layout outside raw syscall numbers.
- Study notes: Lacks many explicit `*_TIME64` aliases because 64-bit time ABI is native.

### `zsysnum_linux_ppc64le.go`
- Purpose: Linux 64-bit little-endian PowerPC syscall-number table.
- Important symbols/configuration: `//go:build ppc64le && linux`; nearly identical call set/numbering to ppc64.
- Dependencies: Generated from ppc64le `asm/unistd.h`.
- Integration role: LE ppc64 numeric syscall backend used by unix wrappers.
- Risks: Numbering parity with ppc64 can hide endian-sensitive bugs in argument structs and calling code.
- Study notes: Best treated as paired with `ppc64` during audits/regeneration to avoid drift.

