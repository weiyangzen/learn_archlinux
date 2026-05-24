# Research: sources/base-system/glibc/sysdeps/riscv/rvd/fix-float-double-convert-nan.h

Source group: `group-002998-887cb1bc1d8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/riscv/rvd/fix-float-double-convert-nan.h`
- Purpose: RISC-V-specific workaround for `float -> double` conversion where NaN sign bit is not preserved by `rvd` conversion instructions.
- Important symbols/config: `keep_sign_conversion(float)`, `__glibc_unlikely`, `isnan`, `copysignf`, `copysign`.
- Dependencies: `<math.h>` and glibc branch prediction macro.
- Integration role: Helper used by math paths that must preserve NaN sign semantics across precision widening.
- Risks: Only guards NaN path; non-NaN path returns plain cast. Correctness depends on caller actually using this helper where required.
- Study notes: The sign is re-applied via `copysign((double)flt, (double)x)` where `x` encodes original float sign.

### `sources/base-system/glibc/sysdeps/riscv/rvd/math-use-builtins-fma.h`
- Purpose: Per-arch build-time policy for FMA builtin usage.
- Important symbols/config: `USE_FMA_BUILTIN=1`, `USE_FMAF_BUILTIN=1`, `USE_FMAL_BUILTIN=0`, `USE_FMAF128_BUILTIN=0`.
- Dependencies: Consumed by generic libm build logic/macros.
- Integration role: Enables builtin paths for `double/float` FMA on RVD; disables `long double`/`_Float128` builtin assumptions.
- Risks: Mismatch with actual ABI/`long double` format can cause wrong optimization choices if reused outside intended config.
- Study notes: Encodes capability split, not runtime detection.

### `sources/base-system/glibc/sysdeps/riscv/rvd/math-use-builtins-sqrt.h`
- Purpose: Per-arch build-time policy for sqrt builtin usage.
- Important symbols/config: `USE_SQRT_BUILTIN=1`, `USE_SQRTF_BUILTIN=1`, `USE_SQRTL_BUILTIN=0`, `USE_SQRTF128_BUILTIN=0`.
- Dependencies: Included by libm configuration logic.
- Integration role: Selects builtin sqrt for `double/float`; disables for wider formats.
- Risks: Same as FMA policy headers: correctness/perf sensitivity to type-format assumptions.
- Study notes: Simple feature gate layer, no runtime logic.

### `sources/base-system/glibc/sysdeps/riscv/rvd/s_finite.c`
- Purpose: RISC-V implementation of `finite`/`__finite` for `double`.
- Important symbols/config: `_FCLASS(x)`, `_FCLASS_INF`, `_FCLASS_NAN`, `hidden_def`, `weak_alias`.
- Dependencies: `<math.h>`, `<fenv_private.h>`.
- Integration role: Uses hardware/classification mask to test “not inf and not nan”; exports internal and public symbol alias.
- Risks: Relies on `_FCLASS` bit definitions matching ISA behavior.
- Study notes: Returns bitmask result (nonzero for finite) rather than explicit `1/0` normalization.

### `sources/base-system/glibc/sysdeps/riscv/rvd/s_fmax.c`
- Purpose: RISC-V `fmax` implementation with explicit signaling-NaN handling.
- Important symbols/config: `__fmax`, `_FCLASS_SNAN`, inline asm `fmax.d`, `libm_alias_double`.
- Dependencies: `<math.h>`, `<fenv_private.h>`, `<libm-alias-double.h>`.
- Integration role: Fast path uses hardware `fmax.d`; sNaN path does `x + y` to trigger required FP exception behavior.
- Risks: Inline asm ties to RVD instruction availability; exception semantics depend on `x+y` behavior and compiler not “optimizing away” intent.
- Study notes: `__glibc_unlikely` keeps sNaN branch cold.

### `sources/base-system/glibc/sysdeps/riscv/rvd/s_fmin.c`
- Purpose: RISC-V `fmin` counterpart to `s_fmax.c`.
- Important symbols/config: `__fmin`, `_FCLASS_SNAN`, asm `fmin.d`, `libm_alias_double`.
- Dependencies: Same as `s_fmax.c`.
- Integration role: Hardware min for normal path; `x + y` for signaling-NaN exception behavior.
- Risks: Same ISA/exception-semantics coupling as `fmax`.
- Study notes: Structure is intentionally symmetric with `fmax` for consistency.

### `sources/base-system/glibc/sysdeps/riscv/rvd/s_fpclassify.c`
- Purpose: Implement `__fpclassify(double)` via RISC-V class bits.
- Important symbols/config: `_FCLASS_*` masks, `FP_NORMAL/FP_ZERO/FP_SUBNORMAL/FP_INFINITE/FP_NAN`, `libm_hidden_def`.
- Dependencies: `<math.h>`, `<fenv_private.h>`.
- Integration role: Central classification primitive used by higher-level macros/functions.
- Risks: Priority order matters; assumes `_FCLASS` categories are mutually coherent for each input.
- Study notes: Uses `__builtin_expect` hints for branch prediction in classification chain.

### `sources/base-system/glibc/sysdeps/riscv/rvd/s_isinf.c`
- Purpose: RISC-V implementation of `isinf`.
- Important symbols/config: `_FCLASS_MINF`, `_FCLASS_PINF`, bit trick `-((...)?1:0) | ((...)?1:0)`, `hidden_def`, `weak_alias`.
- Dependencies: `<math.h>`, `<fenv_private.h>`.
- Integration role: Returns `-1` for `-inf`, `+1` for `+inf`, `0` otherwise (glibc-style sign-sensitive integer result).
- Risks: Non-obvious return expression may be misread; correctness tied to exact mask constants.
- Study notes: Avoids branches while preserving sign in return value.

### `sources/base-system/glibc/sysdeps/riscv/rvd/s_isnan.c`
- Purpose: RISC-V `isnan` implementation.
- Important symbols/config: `_FCLASS_NAN`, `hidden_def`, `weak_alias`.
- Dependencies: `<math.h>`, `<fenv_private.h>`.
- Integration role: Lightweight NaN predicate used by libm and exported as `isnan`.
- Risks: Assumes `_FCLASS_NAN` includes all NaN encodings (quiet + signaling).
- Study notes: Straight mask test, no branching.

### `sources/base-system/glibc/sysdeps/riscv/rvd/s_issignaling.c`
- Purpose: Implement signaling-NaN predicate for `double`.
- Important symbols/config: `_FCLASS_SNAN`, `libm_hidden_def(__issignaling)`.
- Dependencies: `<math.h>`, `<fenv_private.h>`.
- Integration role: Internal helper for IEEE-754 behavior-sensitive routines.
- Risks: If hardware/classification changes, signaling distinction could drift.
- Study notes: Internal symbol only in this snippet (no weak public alias shown).

### `sources/base-system/glibc/sysdeps/riscv/rvd/s_lrint.c`
- Purpose: RISC-V `lrint` conversion from `double` to `long int` using FP convert instruction.
- Important symbols/config: `OP` selected by `__WORDSIZE` (`fcvt.l.d` on 64-bit, `fcvt.w.d` on 32-bit), `libm_alias_double`.
- Dependencies: `<stdint.h>`, `<libm-alias-double.h>`.
- Integration role: Arch-tuned implementation respecting current rounding mode (no explicit rounding operand passed).
- Risks: Depends on hardware FP status/rounding environment; overflow/invalid behavior follows ISA/libm expectations, not software saturation.
- Study notes: Compile-time `#error Unsupported` guards unsupported word sizes.

### `sources/base-system/glibc/sysdeps/riscv/rvd/s_lround.c`
- Purpose: RISC-V `lround` implementation with fixed rounding mode in instruction.
- Important symbols/config: Same `OP` selection as `lrint`; asm uses `, rmm` rounding mode; `libm_alias_double`.
- Dependencies: `<stdint.h>`, `<libm-alias-double.h>`.
- Integration role: Implements round-to-nearest, ties-away-from-zero behavior pathway (through RISC-V rounding mode operand) independent of dynamic rounding mode.
- Risks: Correctness tightly coupled to interpretation of `rmm` by toolchain/ISA; overflow/invalid still hardware-exception-driven.
- Study notes: Key contrast with `lrint`: `lrint` uses current mode, `lround` encodes explicit mode in asm.

