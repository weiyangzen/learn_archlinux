# Research: sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsysnum_freebsd_riscv64.go

Source group: `group-028128-f580f9955097`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsysnum_freebsd_arm64.go`
- **Purpose:** Generated syscall number table for `freebsd/arm64` in `golang.org/x/sys/unix`.
- **Key symbols/config:** `//go:build arm64 && freebsd`; `SYS_*` constants map names to FreeBSD stable/12 syscall IDs (e.g., `SYS_READ=3`, `SYS_OPENAT=499`, `SYS_CLOSE_RANGE=575`).
- **Dependencies:** Generated from FreeBSD `syscalls.master` via `mksysnum.go`; consumed by syscall wrappers elsewhere in `unix`.
- **Integration role:** Provides compile-time numeric ABI contract so generic wrapper code can invoke correct kernel entry points on this target.
- **Risks:** Staleness vs newer FreeBSD branches; manual edits would desync ABI; any wrong number causes silent mis-syscall behavior.
- **Study notes:** Compare with other FreeBSD arch files to validate parity and spot architecture-specific exceptions.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsysnum_freebsd_riscv64.go`
- **Purpose:** Same function as above, but for `freebsd/riscv64`.
- **Key symbols/config:** `//go:build riscv64 && freebsd`; large `SYS_*` constant block with stable/12 numbering.
- **Dependencies:** Same generator source (`syscalls.master?h=stable/12`), architecture-specific output file selected by build tags.
- **Integration role:** Enables the same `unix` API surface to compile/run on FreeBSD RISC-V with correct syscall IDs.
- **Risks:** FreeBSD version drift and vendored snapshot drift; accidental cross-arch constant reuse would be subtle to detect.
- **Study notes:** This file appears intentionally near-identical to arm64 FreeBSD mapping; useful baseline for cross-arch consistency checks.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsysnum_linux_386.go`
- **Purpose:** Linux syscall number map for `386` ABI.
- **Key symbols/config:** `//go:build 386 && linux`; includes legacy calls and modern additions (`*_TIME64`, `io_uring`, `landlock`, `open_tree_attr`).
- **Dependencies:** Generated from `asm/unistd.h` through `linux/mksysnum.go` with 32-bit include/toolchain flags.
- **Integration role:** Core numeric backing for 32-bit x86 syscall wrappers in `unix`.
- **Risks:** 32-bit ABI quirks (legacy aliases, time64 transition) can cause compatibility bugs if wrappers pick wrong variant.
- **Study notes:** Important transition points are `SYS_CLOCK_GETTIME64` range and late-number modern syscalls (`424+`).

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsysnum_linux_amd64.go`
- **Purpose:** Linux syscall constants for `amd64`.
- **Key symbols/config:** `//go:build amd64 && linux`; canonical x86_64 numbering (`SYS_READ=0`, `SYS_WRITE=1`), modern syscalls through `SYS_OPEN_TREE_ATTR=467`.
- **Dependencies:** Generated from amd64 `asm/unistd.h`; used by low-level syscall entry helpers.
- **Integration role:** Primary table for most Linux x86_64 builds of `buildah` via vendored `x/sys/unix`.
- **Risks:** Gaps/nonlinear regions (e.g., jump to `424+`) require generator correctness; hand-maintenance would be error-prone.
- **Study notes:** Good reference “baseline” when comparing other Linux arch tables.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsysnum_linux_arm.go`
- **Purpose:** Linux syscall number map for 32-bit ARM EABI.
- **Key symbols/config:** `//go:build arm && linux`; has ARM-specific entries (e.g., `SYS_ARM_FADVISE64_64`, `SYS_ARM_SYNC_FILE_RANGE`) and `SYS_SYSCALL_MASK`.
- **Dependencies:** Generated from ARM `asm/unistd.h`; includes both old and newer syscall families.
- **Integration role:** Enables ARM32 builds to resolve correct syscall IDs despite ABI-specific naming/numbering.
- **Risks:** High risk of subtle bugs around 32-bit/time64 split and ARM-only variants.
- **Study notes:** Distinguish generic names vs ARM-prefixed syscall variants when tracing wrapper behavior.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsysnum_linux_arm64.go`
- **Purpose:** Linux syscall constants for AArch64.
- **Key symbols/config:** `//go:build arm64 && linux`; “new-style” numbering starting at `SYS_IO_SETUP=0`, no old `socketcall` pattern.
- **Dependencies:** Generated from arm64 headers; compilation gated strictly by build tag.
- **Integration role:** Numeric ABI map for arm64 syscall wrappers and direct `RawSyscall` call sites.
- **Risks:** Missing/shifted numbers for recent syscalls can break newer kernel feature detection paths.
- **Study notes:** Compare with loong64 table; many sequences are structurally similar.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsysnum_linux_loong64.go`
- **Purpose:** Linux syscall constants for `loong64`.
- **Key symbols/config:** `//go:build loong64 && linux`; numbering closely follows modern 64-bit non-x86 patterns.
- **Dependencies:** Generated from LoongArch `asm/unistd.h`.
- **Integration role:** Supports newer architecture portability in vendored `x/sys/unix`.
- **Risks:** Newer arch ecosystems can lag in CI coverage; stale syscall tables may go unnoticed longer.
- **Study notes:** Notable omission differences vs arm64 (e.g., selective legacy entries) should be validated when debugging arch-specific failures.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsysnum_linux_mips.go`
- **Purpose:** Linux syscall table for MIPS O32 ABI.
- **Key symbols/config:** `//go:build mips && linux`; base offset style (`SYS_*` starts at `4000+`), many `UNUSED/RESERVED` entries.
- **Dependencies:** Generated from MIPS headers; architecture ABI conventions heavily influence numbering.
- **Integration role:** Essential compatibility layer for MIPS32 runtime syscall dispatch.
- **Risks:** ABI confusion (o32 vs n64/n32) is a common failure mode; wrong table yields catastrophic syscall mismatch.
- **Study notes:** Treat this as legacy-rich mapping; reserved holes are expected and should not be “cleaned up.”

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsysnum_linux_mips64.go`
- **Purpose:** Linux syscall constants for `mips64` (64-bit ABI table).
- **Key symbols/config:** `//go:build mips64 && linux`; numbering anchored at `5000+`.
- **Dependencies:** Generated from `mips64` unistd headers.
- **Integration role:** Provides correct syscall IDs distinct from MIPS32 tables.
- **Risks:** Cross-using mips vs mips64 constants is a critical ABI bug; similar names hide incompatible numbers.
- **Study notes:** Compare with `mips64le` for endianness parity (should mostly match numerically).

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsysnum_linux_mips64le.go`
- **Purpose:** Linux syscall map for `mips64le`.
- **Key symbols/config:** `//go:build mips64le && linux`; same `5000+` family as mips64.
- **Dependencies:** Generated from `mips64le` headers; endian-specific target separation done by build tags.
- **Integration role:** Ensures little-endian MIPS64 builds use proper per-arch constant set.
- **Risks:** Endianness-specific runtime issues are hard to attribute; keeping dedicated files avoids accidental sharing.
- **Study notes:** Near-identity with `mips64` file is expected; differences would be high-signal for header divergence.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsysnum_linux_mipsle.go`
- **Purpose:** Linux syscall map for MIPS little-endian 32-bit (o32-style `4000+` base).
- **Key symbols/config:** `//go:build mipsle && linux`; includes legacy blocks, reserved IDs, and modern appended syscalls.
- **Dependencies:** Generated from `mipsle` headers.
- **Integration role:** Arch-specific syscall ABI source for MIPS LE builds.
- **Risks:** Legacy/modern coexistence and numbering offset make manual reasoning error-prone.
- **Study notes:** Validate parity against `linux_mips.go`; large overlap should exist with endian-specific separation.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsysnum_linux_ppc.go`
- **Purpose:** Linux syscall constants for 32-bit PowerPC.
- **Key symbols/config:** `//go:build ppc && linux`; classic numbering with many historical syscalls and later modern additions.
- **Dependencies:** Generated from PPC `asm/unistd.h`.
- **Integration role:** Supports syscall wrappers on 32-bit PPC targets.
- **Risks:** Presence of obsolete/legacy entries can mislead feature assumptions in higher-level code.
- **Study notes:** Watch for PPC-specific calls and old interface remnants (`socketcall`, legacy stat variants).

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsysnum_linux_ppc64.go`
- **Purpose:** Linux syscall table for 64-bit PowerPC big-endian.
- **Key symbols/config:** `//go:build ppc64 && linux`; shares much of PPC lineage, including long historical syscall set.
- **Dependencies:** Generated from ppc64 headers; build-tag controls selection.
- **Integration role:** Provides ABI-accurate syscall IDs for ppc64 wrapper compilation/runtime.
- **Risks:** Similar-looking `ppc`/`ppc64` tables can mask ABI differences; incorrect selection can compile but fail at runtime.
- **Study notes:** Compare with `ppc64le`; most numbering expected to match barring header-era divergence.

## `sources/virtualization-containers/buildah/vendor/golang.org/x/sys/unix/zsysnum_linux_ppc64le.go`
- **Purpose:** Linux syscall constants for 64-bit PowerPC little-endian.
- **Key symbols/config:** `//go:build ppc64le && linux`; near-parallel to `ppc64` table with modern syscall tail (`424+`, etc.).
- **Dependencies:** Generated from ppc64le headers through the same generator pipeline.
- **Integration role:** Final architecture-specific table for ppc64le binaries in this vendored `unix` package.
- **Risks:** Drift between ppc64 and ppc64le header snapshots can introduce subtle target-only regressions.
- **Study notes:** This file is primarily data; auditing should focus on generator provenance and synchronization, not manual edits.

