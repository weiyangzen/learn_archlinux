# Research: sources/base-system/glibc/sysdeps/riscv/rv64/rvd/s_roundeven.c

Source group: `group-002995-3ed4493f9292`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/riscv/rv64/rvd/Implies`
- **Purpose:** Declares sysdeps inheritance for this RISC-V RV64+RVD variant.
- **Important config/symbols:** Lists `riscv/rv64/rvf`, `riscv/rvd`, `riscv/rvf`.
- **Dependencies:** glibc sysdeps resolver uses these paths to pull shared implementations.
- **Integration role:** Ensures double-precision (`rvd`) code also inherits relevant single-precision/rv64 layers.
- **Risks:** Ordering/duplication can be subtle; repeated `riscv/rvf` implies resolver behavior must tolerate duplicates.
- **Study notes:** This file is build-selection metadata, not runtime logic.

## `sources/base-system/glibc/sysdeps/riscv/rv64/rvd/s_ceil.c`
- **Purpose:** RV64/RVD `ceil(double)` implementation (`__ceil` + alias to `ceil`).
- **Important symbols/config:** `NO_MATH_REDIRECT`, `riscv_getflags`, `riscv_setflags`, `fcvt.l.d ... rup`, `fcvt.d.l ... rup`, `copysign`, `__DBL_MANT_DIG__`.
- **Dependencies:** `math.h`, `fenv_private.h`, `libm-alias-double.h`, `stdint.h`, RISC-V FP conversion instructions.
- **Integration role:** Arch-tuned libm path for upward rounding, preserving sign of zero and restoring prior FP flags.
- **Risks:** Behavior relies on ISA-level `fcvt` exception semantics and flag save/restore correctness.
- **Study notes:** Magnitude gate `< 2^mantissa_bits` avoids conversion path for already-integral-representable large values.

## `sources/base-system/glibc/sysdeps/riscv/rv64/rvd/s_floor.c`
- **Purpose:** RV64/RVD `floor(double)` implementation.
- **Important symbols/config:** `fcvt.l.d ... rdn` and back-convert, `copysign`, flag save/restore.
- **Dependencies:** Same pattern as `s_ceil.c` with `fenv_private.h` and libm aliasing.
- **Integration role:** Provides downward rounding specialization in RISC-V sysdeps.
- **Risks:** Any mismatch between C/POSIX floor semantics and ISA rounding mode behavior would surface here.
- **Study notes:** NaN handled via `x + x`; preserves NaN propagation behavior without extra branches.

## `sources/base-system/glibc/sysdeps/riscv/rv64/rvd/s_llrint.c`
- **Purpose:** RV64/RVD `llrint(double)` returning `long long`.
- **Important symbols/config:** Single instruction path `fcvt.l.d` (current rounding mode).
- **Dependencies:** `libm-alias-double.h`, `stdint.h`, hardware FP conversion.
- **Integration role:** Minimal fast-path integer rounding-to-long-long implementation for this arch.
- **Risks:** Overflow/invalid handling fully delegated to ISA/FP environment; no software range checks.
- **Study notes:** Distinct from `llround`: no explicit rounding-mode suffix, so it tracks current FP mode.

## `sources/base-system/glibc/sysdeps/riscv/rv64/rvd/s_llround.c`
- **Purpose:** RV64/RVD `llround(double)` implementation.
- **Important symbols/config:** `fcvt.l.d ... rmm` (round to nearest, ties to max magnitude).
- **Dependencies:** Same minimal headers as `s_llrint.c`.
- **Integration role:** Implements fixed rounding behavior independent of current FP mode.
- **Risks:** As with `llrint`, overflow/NaN/invalid behavior is ISA-driven.
- **Study notes:** Very compact path; correctness hinges on `rmm` matching `llround` contract.

## `sources/base-system/glibc/sysdeps/riscv/rv64/rvd/s_nearbyint.c`
- **Purpose:** RV64/RVD `nearbyint(double)` implementation.
- **Important symbols/config:** `riscv_getflags`/`riscv_setflags`, `fcvt.l.d` + `fcvt.d.l`, `copysign`.
- **Dependencies:** `math.h`, `fenv_private.h`, libm aliasing, RISC-V FP convert ops.
- **Integration role:** Implements nearby integer rounding while restoring prior FP flags.
- **Risks:** Flag restoration is critical; missing it would alter exception-visible behavior.
- **Study notes:** Differs from `rint` mainly by explicit flag preservation strategy.

## `sources/base-system/glibc/sysdeps/riscv/rv64/rvd/s_rint.c`
- **Purpose:** RV64/RVD `rint(double)` implementation.
- **Important symbols/config:** `NO_MATH_REDIRECT`, `fcvt.l.d` + `fcvt.d.l`, magnitude threshold, `copysign`.
- **Dependencies:** `math.h`, `stdbool.h`, `libm-alias-double.h`, `stdint.h`.
- **Integration role:** Arch-optimized round-to-integer using current FP rounding mode.
- **Risks:** No FP flag save/restore here, so exception behavior differs from nearbyint by design.
- **Study notes:** NaN and sign-of-zero handling mirrors other files; this one intentionally leaves FP status effects intact.

## `sources/base-system/glibc/sysdeps/riscv/rv64/rvd/s_round.c`
- **Purpose:** RV64/RVD `round(double)` implementation.
- **Important symbols/config:** `fcvt.l.d ... rmm`, reverse convert, saved/restored FP flags.
- **Dependencies:** Same as ceil/floor/trunc family.
- **Integration role:** Fixed-mode nearest-integer rounding for double with architecture-specific instructions.
- **Risks:** Correct tie behavior depends on `rmm` semantics aligning with C `round`.
- **Study notes:** Uses `copysign` after conversion to ensure `-0.0` is preserved.

## `sources/base-system/glibc/sysdeps/riscv/rv64/rvd/s_roundeven.c`
- **Purpose:** Implements `roundeven(double)` (ties-to-even).
- **Important symbols/config:** `fcvt.l.d ... rne`, `fcvt.d.l ... rne`, FP flag save/restore.
- **Dependencies:** `math.h`, `fenv_private.h`, alias header, stdint.
- **Integration role:** Supplies C23-style round-to-even entry point for RV64/RVD.
- **Risks:** Requires hardware `rne` behavior to match language/library expectation exactly for halfway cases.
- **Study notes:** Structurally identical to sibling files except rounding mode mnemonic.

## `sources/base-system/glibc/sysdeps/riscv/rv64/rvd/s_trunc.c`
- **Purpose:** RV64/RVD `trunc(double)` implementation.
- **Important symbols/config:** `fcvt.l.d ... rtz` and back-convert, flag restoration, `copysign`.
- **Dependencies:** Same as other flag-preserving variants.
- **Integration role:** Arch-specific truncate-toward-zero path in libm.
- **Risks:** Depends on `rtz` conversion correctness and FP flag handling in `fenv_private` helpers.
- **Study notes:** Shares common template with ceil/floor/round; only rounding mode changes.

