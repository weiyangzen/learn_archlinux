# Research: sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_ilogb-impl.h

Source group: `group-002733-bda0cc70ada6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/uatan.tbl`
- Purpose: precomputed coefficient table for `uatan()` (arctangent kernel), covering intervals in `(1/16, 1)` as noted by `cij[241][7]`.
- Important symbols/configuration:
  - `cij[241][7]` stores per-segment constants (`x0` + polynomial-related coefficients).
  - Endianness split via `#ifdef BIG_ENDI` / `#ifdef LITTLE_ENDI`.
  - Includes `endian.h`; values encoded as raw 32-bit word pairs in `mynumber`.
- Dependencies/integration role:
  - Consumed by `uatan` implementation in IBM Accurate Math Library path.
  - Relies on `mynumber` layout and endian macros matching platform ABI.
- Risks:
  - Any single-word corruption changes numeric accuracy.
  - Endian macro mismatch would reinterpret constants incorrectly.
  - Hard to review manually due to table size and hex encoding.
- Study notes:
  - Treat as generated/reference data, not hand-edited logic.
  - Verify against upstream or generator scripts when changing.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/usncs.h`
- Purpose: shared constants for sin/cos-style argument reduction and polynomial evaluation.
- Important symbols/configuration:
  - Polynomial coefficients: `s1..s5`.
  - Split constants: `aa`, `bb` (high/low decomposition aid).
  - Reduction constants: `hp0`, `hp1`, `mp1..mp3`, `pp3`, `pp4`, `hpinv`, `toint`, `big`.
- Dependencies/integration role:
  - Included by trig kernels needing consistent constants across dbl-64 paths.
  - Uses C99 hex-float literals for exactness.
- Risks:
  - Small literal edits can silently degrade ulp bounds.
  - Duplicate-like constants (`mp3` vs `pp3`) are easy to confuse.
- Study notes:
  - Map each constant to the specific reduction step before modifying.
  - Keep comments and hex literals aligned with intended decimal values.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/utan.h`
- Purpose: coefficient/constants header for `utan()` tangent kernel.
- Important symbols/configuration:
  - Polynomial coefficients: `d3,d5,d7,d9,d11`, plus `e0,e1`.
  - Scaling/threshold constants: `mfftnhf`, `g1..g5`, `gy2`.
  - Argument-reduction constants: `mp1..mp3`, `pp3`, `pp4`, `hpinv`, `toint`.
  - Endian-conditional `mynumber` initializers.
- Dependencies/integration role:
  - Paired with `utan.tbl` and `uatan.tbl` in tangent/arctangent pipeline.
  - Depends on `mynumber` binary representation and endian macros.
- Risks:
  - Endian branch mistakes produce wrong constants at runtime.
  - Coefficients are tightly tuned; ad-hoc edits can break accuracy guarantees.
- Study notes:
  - Compare constants with `usncs.h` to understand shared reduction strategy.
  - Verify with exhaustive/libm ulp tests after any change.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/utan.tbl`
- Purpose: lookup table for `utan()` with 186 entries (`i=16..201`) of segment data.
- Important symbols/configuration:
  - `xfg[186][4]` stores per-cell values (`xi, Fi, Gi, FFi` per comment).
  - Big/little-endian dual definitions.
- Dependencies/integration role:
  - Runtime tangent kernel uses table-driven approximation plus correction terms.
  - Must stay consistent with polynomial constants in `utan.h`.
- Risks:
  - Table/index drift from algorithm expectations causes localized large errors.
  - High maintenance burden from raw hex words.
- Study notes:
  - If investigating bugs, start by validating index mapping and boundary entries.
  - Prefer regeneration/validation tooling over manual patching.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_cosh.c`
- Purpose: stub wrapper file; intentionally empty except `/* Not needed. */`.
- Dependencies/integration role:
  - Placeholder to satisfy architecture layout/build organization.
- Risks:
  - Low direct risk; confusion possible if expecting implementation here.
- Study notes:
  - Actual `cosh` implementation is elsewhere in glibc math tree.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_exp.c`
- Purpose: stub wrapper file; not needed in this path.
- Dependencies/integration role:
  - Keeps per-directory API surface consistent while implementation comes from another file.
- Risks:
  - Minimal; mostly discoverability issue.
- Study notes:
  - Trace symbol resolution in build system/other sysdeps layers for real `exp`.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_exp10.c`
- Purpose: stub wrapper file; not needed.
- Dependencies/integration role:
  - Same wrapper/override mechanism pattern as other `w_*` stubs.
- Risks:
  - Minimal runtime risk.
- Study notes:
  - Real implementation likely shared or provided by another sysdeps level.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_exp2.c`
- Purpose: stub wrapper file; not needed.
- Dependencies/integration role:
  - Build/layout placeholder.
- Risks:
  - Minimal.
- Study notes:
  - Check sibling directories for active `exp2` wrapper/entry.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_fmod.c`
- Purpose: stub wrapper file; not needed.
- Dependencies/integration role:
  - Indicates this dbl-64 layer does not provide a dedicated wrapper body.
- Risks:
  - Minimal.
- Study notes:
  - Actual `fmod` behavior comes from other implementation units.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_hypot.c`
- Purpose: stub wrapper file; not needed.
- Dependencies/integration role:
  - Placeholder in wrapper namespace.
- Risks:
  - Minimal.
- Study notes:
  - Use symbol map/build rules to locate effective `hypot` wrapper.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_ilogb-impl.h`
- Purpose: inline generic core for `ilogb`/`llogb` on `double`.
- Important symbols/configuration:
  - `IMPL_NAME(double x)` computes exponent via bit extraction.
  - Uses `asuint64`, `SIGN_MASK`, `MANTISSA_WIDTH`, `EXPONENT_MASK`.
  - Special-case handling:
    - zero/subnormal: uses `stdc_leading_zeros`.
    - NaN/Inf: routes through `RET_INVALID(...)`.
    - normal: returns unbiased exponent `ex - 1023`.
- Dependencies/integration role:
  - Macro-parameterized by includer (`RET_TYPE`, `RET_INVALID`, constants).
  - Shared implementation body included by `w_ilogb.c`.
- Risks:
  - Macro contract errors can mis-handle exceptions or return types.
  - Bit-width assumptions are specific to IEEE-754 binary64.
- Study notes:
  - Good example of glibc “template by macros” pattern.
  - Edge-case behavior is controlled by `RET_*` macros, not hardcoded.

## `sources/base-system/glibc/sysdeps/ieee754/dbl-64/w_ilogb.c`
- Purpose: instantiates wrapper for `ilogb` or `llogb` using the shared impl header.
- Important symbols/configuration:
  - Compile-time mode switch: `#ifdef DEF_AS_LLOGB`.
  - Defines macro set (`DECL_NAME`, `FUNC_NAME`, `RET_TYPE`, `RET_*`, `RET_INVALID`) then includes `w_ilogb-impl.h`.
  - Exports via `libm_alias_double (DECL_NAME, FUNC_NAME)`.
- Dependencies/integration role:
  - Depends on `math_config.h`, `<stdbit.h>`, and invalid-operation helpers (`__math_invalid_i/li`).
  - Bridges internal implementation to public libm symbols with correct ABI aliases.
- Risks:
  - Incorrect macro configuration can bind wrong return type or special-case constants.
  - Alias/wrapper mistakes could affect symbol export compatibility.
- Study notes:
  - Read together with `w_ilogb-impl.h`; this file is mostly configuration glue.
  - Useful template for other glibc dual-function wrappers (`int` vs `long`).

