# Research: sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_nearbyintf.S

Source group: `group-003041-996942a35a3b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/e_sqrtl.c`
- Purpose: SPARC64 `long double` sqrt entrypoint; delegates actual computation to `_Qp_sqrt`.
- Important symbols/configuration: `__ieee754_sqrtl`, extern `_Qp_sqrt(long double*, const long double*)`, `libm_alias_finite(__ieee754_sqrtl, __sqrtl)`.
- Dependencies: `<math.h>`, `<libm-alias-finite.h>`, and architecture-provided quad-precision helper ABI.
- Integration role: Bridges generic libm symbol surface to SPARC64 quad-precision backend.
- Risks: Behavior (exceptions/NaN signaling/rounding) is fully dependent on `_Qp_sqrt`; ABI mismatch would be catastrophic.
- Study notes: Trace `_Qp_sqrt` implementation to confirm IEEE-754 edge-case behavior and symbol versioning.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_finite.S`
- Purpose: Implements `finite(double)` / `__finite` using bit-pattern checks.
- Important symbols/configuration: `0x7ff00000` exponent mask constant, `hidden_def(__finite)`, `weak_alias(__finite, finite)`.
- Dependencies: `sysdep.h` macros (`ENTRY/END`, `STACK_BIAS`), SPARC64 FP register calling convention.
- Integration role: Fast arch-specific classifier used by libm classification APIs.
- Risks: Relies on exact register/stack word layout after `st %f0`; fragile if ABI assumptions change.
- Study notes: Logic is subtract-and-sign-test after `fabsd`; returns nonzero for finite, zero for Inf/NaN.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_finitef.S`
- Purpose: Implements `finitef(float)` / `__finitef`.
- Important symbols/configuration: `0x7f800000` float Inf threshold, `fabss %f1`, `weak_alias(__finitef, finitef)`.
- Dependencies: `sysdep.h`, single-precision arg in `%f1` per ABI.
- Integration role: Float specialization of finite classification.
- Risks: Same ABI-layout sensitivity as double version.
- Study notes: Same arithmetic trick as double variant, scaled to 32-bit float encoding.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_isinf.S`
- Purpose: Implements `isinf(double)` returning sign-aware result.
- Important symbols/configuration: absolute-value extraction via shift pair, Inf pattern `0x7ff00000 << 32`, `movrne` to zero non-Inf cases.
- Dependencies: `sysdep.h`, SPARC integer/FP data movement (`std`, `ldx`).
- Integration role: Low-level classifier underpinning `isinf` behavior on SPARC64.
- Risks: Subtle return encoding (`+1/-1/0`) depends on arithmetic shift/sign extraction details.
- Study notes: Path preserves sign-derived value only when absolute bits match exact Inf pattern.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_isinff.S`
- Purpose: Implements `isinff(float)` with sign-aware infinity result.
- Important symbols/configuration: `0x7f800000` Inf constant, sign from `sra %g1, 30`, conditional zeroing via `movrne`.
- Dependencies: `sysdep.h`, float argument/register ABI.
- Integration role: Float counterpart to `isinf`.
- Risks: Same subtle sign semantics as double version.
- Study notes: Clear-sign compare + preserved sign code path mirrors double logic in 32-bit width.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_isnan.S`
- Purpose: Implements `isnan(double)` via raw-bit compare against Inf boundary.
- Important symbols/configuration: builds `0x7ff00000 << 32`, clears sign bit, computes `sub` then top-bit extract.
- Dependencies: `sysdep.h`, bitwise integer ops on spilled FP value.
- Integration role: Fast NaN classifier for double.
- Risks: Bit-hack readability is low; easy to mis-maintain without IEEE encoding context.
- Study notes: Returns 1 only when `abs(x) > +Inf` encoding (i.e., NaN payload space).

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_isnanf.S`
- Purpose: Implements `isnanf(float)`.
- Important symbols/configuration: `0x7f800000` boundary, sign-clear by left/right shifts, MSB of subtraction result.
- Dependencies: `sysdep.h`, 32-bit load/shift behavior.
- Integration role: Float NaN classification primitive.
- Risks: Same maintainability risk from compact bit arithmetic.
- Study notes: Equivalent of double algorithm on 32-bit representation.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_llrint.S`
- Purpose: Stub note only; no code.
- Important symbols/configuration: Declares `llrint` implemented in `s_lrint.S`.
- Dependencies: Build system/source layout conventions.
- Integration role: Redirect marker to avoid duplicate implementation.
- Risks: None in code path itself; risk is navigation confusion if tooling ignores comment-only indirection.
- Study notes: Actual aliasing/entrypoint wiring is in `s_lrint.S`.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_llrintf.S`
- Purpose: Stub note only; no code.
- Important symbols/configuration: Declares `llrintf` implemented in `s_lrint.S`.
- Dependencies: Source organization conventions.
- Integration role: Float long-long rounding implementation is shared via aliases in `s_lrint.S`.
- Risks: Same indirection discoverability issue.
- Study notes: Confirm symbol aliases in `s_lrint.S` when debugging `llrintf`.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_lrint.S`
- Purpose: Implements `lrint(double)` and aliases for `llrint`.
- Important symbols/configuration: magic constant `TWO_FIFTYTWO (2**52)`, `ZERO`/`SIGN_BIT` regs, `fdtox` conversion, `strong_alias(__lrint, __llrint)`.
- Dependencies: `sysdep.h`, `<libm-alias-double.h>`, SPARC VIS-friendly FP ops.
- Integration role: Core integer-rounding path for double and long-long variants.
- Risks: Depends on current FP rounding mode and IEEE behavior; large-constant trick is architecture-sensitive.
- Study notes: Uses add/sub with signed `2**52` to round without PIC constants, then converts to integer.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_lrintf.S`
- Purpose: Implements `lrintf(float)` and aliases for `llrintf`.
- Important symbols/configuration: `TWO_TWENTYTHREE (2**23)`, `fstox`, `strong_alias(__lrintf, __llrintf)`, float alias macros.
- Dependencies: `sysdep.h`, `<libm-alias-float.h>`, single-precision FP ABI.
- Integration role: Float specialization of lrint/llrint path.
- Risks: Macro alias naming is non-obvious and easy to misread as typo; requires knowing `libm_alias_float` conventions.
- Study notes: Same algorithmic structure as `s_lrint.S`, scaled to float mantissa width.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_nearbyint.S`
- Purpose: Implements `nearbyint(double)` without raising inexact.
- Important symbols/configuration: saves/restores `%fsr`, mask constant `0xf8003e0` via `andn`, `TWO_FIFTYTWO` rounding trick.
- Dependencies: `sysdep.h`, `<libm-alias-double.h>`, precise FSR bit semantics.
- Integration role: Exception-safe rounding primitive distinct from `rint`.
- Risks: FSR manipulation is subtle; wrong mask would alter trap/exception behavior globally for the call.
- Study notes: Begins with self-compare to force proper sNaN handling before FSR tweaks; restores original `%fsr` in delay slot.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_nearbyintf.S`
- Purpose: Implements `nearbyintf(float)` without inexact exception.
- Important symbols/configuration: `%fsr` save/restore, mask `0xf8003e0`, `TWO_TWENTYTHREE`.
- Dependencies: `sysdep.h`, `<libm-alias-float.h>`, float ABI in `%f1`.
- Integration role: Float counterpart of exception-suppressed rounding.
- Risks: Same FSR state-handling sensitivity as double version.
- Study notes: Mirrors double implementation structure with single-precision operations.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_rint.S`
- Purpose: Implements `rint(double)` (round-to-integer in FP domain, normal exception behavior).
- Important symbols/configuration: `TWO_FIFTYTWO`, sign-propagation via `fand/for`, exported with `libm_alias_double(__rint, rint)`.
- Dependencies: `sysdep.h`, `<libm-alias-double.h>`.
- Integration role: Baseline rounding API where inexact may be raised.
- Risks: Same magic-constant method assumptions as `lrint`; behavior tied to active rounding mode.
- Study notes: Essentially `lrint` algorithm minus integer conversion.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_rintf.S`
- Purpose: Implements `rintf(float)`.
- Important symbols/configuration: `TWO_TWENTYTHREE`, float ops (`fadds/fsubs`), float alias macro.
- Dependencies: `sysdep.h`, `<libm-alias-float.h>`.
- Integration role: Float specialization of rint.
- Risks: Alias macro naming again looks counterintuitive without macro knowledge.
- Study notes: Direct float-width analog of `s_rint.S`.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_signbit.S`
- Purpose: Implements `signbit(double)` and reuses it for `signbitl`.
- Important symbols/configuration: extracts MSB via spill/load + `srl 31`, `strong_alias(__signbit, __signbitl)`, `hidden_def(__signbitl)`.
- Dependencies: `sysdep.h`, ABI guarantee that sign-containing word is in `%f0`.
- Integration role: Shared sign-bit primitive for double and long double on SPARC64.
- Risks: Critically depends on documented register-word placement for both precisions.
- Study notes: Comment explicitly documents why long double can alias double implementation on 64-bit SPARC.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_signbitf.S`
- Purpose: Implements `signbitf(float)`.
- Important symbols/configuration: uses `%f1` input word, `srl 31` result.
- Dependencies: `sysdep.h`, float ABI.
- Integration role: Float sign-bit classifier.
- Risks: Minimal logic, but still ABI/register-layout dependent.
- Study notes: Straight single-precision variant of `s_signbit.S` extraction pattern.

## FILE: `sources/base-system/glibc/sysdeps/sparc/sparc64/fpu/s_signbitl.S`
- Purpose: Stub note only; no code.
- Important symbols/configuration: states `signbitl` is implemented in `s_signbit.S`.
- Dependencies: Build/source organization.
- Integration role: Documents long-double signbit implementation sharing.
- Risks: None at runtime; only discoverability/traceability concern.
- Study notes: Real exported long-double symbol comes from aliasing in `s_signbit.S`.

