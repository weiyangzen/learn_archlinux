# Research: sources/base-system/glibc/soft-fp/extenddftf2.c

Source group: `group-002586-1368a2ba0206`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/soft-fp/Makefile`
- **Purpose:** Build manifest for `soft-fp` helper/libgcc-ABI routines inside glibc.
- **Important symbols/config:** `subdir := soft-fp`; routine lists `gcc-single-routines`, `gcc-double-routines`, `gcc-quad-routines`.
- **Dependencies/integration:** Pulls shared build logic from `../Makeconfig` and `../Rules`; exports symbols expected by compiler runtime (`__addsf3`, `__fixdfsi`, etc.).
- **Risks/study notes:** List drift is high-risk (missing symbol => link failures on soft-float targets); review against compiler-emitted builtins when adding/removing formats.

### FILE: `sources/base-system/glibc/soft-fp/adddf3.c`
- **Purpose:** Software `double` addition entrypoint `__adddf3`.
- **Important symbols/config:** `FP_UNPACK_SEMIRAW_D`, `FP_ADD_D`, `FP_PACK_SEMIRAW_D`, `FP_INIT_ROUNDMODE`, `FP_HANDLE_EXCEPTIONS`.
- **Dependencies/integration:** Uses `soft-fp.h` core engine + `double.h` format traits; implements libgcc ABI hook.
- **Risks/study notes:** Uses *semiraw* path (not full canonical unpack), so NaN/subnormal behavior is delegated to macro layer; verify consistency with `subdf3`/`muldf3` paths.

### FILE: `sources/base-system/glibc/soft-fp/addsf3.c`
- **Purpose:** Software `float` addition (`__addsf3`).
- **Important symbols/config:** `FP_UNPACK_SEMIRAW_S`, `FP_ADD_S`, `FP_PACK_SEMIRAW_S`.
- **Dependencies/integration:** `single.h` specialization atop shared `soft-fp` macros.
- **Risks/study notes:** Same semiraw caveat as double; test NaN signaling and signed-zero cases.

### FILE: `sources/base-system/glibc/soft-fp/addtf3.c`
- **Purpose:** Software quad-precision addition (`__addtf3`).
- **Important symbols/config:** `FP_UNPACK_SEMIRAW_Q`, `FP_ADD_Q`, `FP_PACK_SEMIRAW_Q`.
- **Dependencies/integration:** `quad.h` format implementation.
- **Risks/study notes:** Quad path is performance-sensitive and macro-heavy; ensure target-specific quad meat macros are selected correctly.

### FILE: `sources/base-system/glibc/soft-fp/brain.h`
- **Purpose:** Defines bfloat16 (`BFtype`, mode `BF`) format traits/macros.
- **Important symbols/config:** `_FP_FRACBITS_B=8`, `_FP_EXPBITS_B=8`, bias `127`; union `_FP_UNION_B`; pack/unpack/int-conversion macros.
- **Dependencies/integration:** Relies on generic `_FP_*` machinery from `soft-fp.h` and op headers; enables BF conversion/comparison wrappers.
- **Risks/study notes:** Arithmetic explicitly “not implemented” for BF mode here (only conversion/compare scaffolding); host word-size guard (`_FP_W_TYPE_SIZE >= 32`) is mandatory.

### FILE: `sources/base-system/glibc/soft-fp/divdf3.c`
- **Purpose:** Software `double` division (`__divdf3`).
- **Important symbols/config:** Uses canonical `FP_UNPACK_D` / `FP_PACK_D` with `FP_DIV_D`.
- **Dependencies/integration:** `double.h` + target-selected division meat macros.
- **Risks/study notes:** Division correctness depends on target `_FP_DIV_MEAT_*`; edge behavior (0/0, inf/inf, sNaN) handled by macro core.

### FILE: `sources/base-system/glibc/soft-fp/divsf3.c`
- **Purpose:** Software `float` division (`__divsf3`).
- **Important symbols/config:** `FP_UNPACK_S`, `FP_DIV_S`, `FP_PACK_S`.
- **Dependencies/integration:** `single.h` format hooks.
- **Risks/study notes:** Same macro-selected divide engine risks as double.

### FILE: `sources/base-system/glibc/soft-fp/divtf3.c`
- **Purpose:** Software quad division (`__divtf3`).
- **Important symbols/config:** `FP_UNPACK_Q`, `FP_DIV_Q`, `FP_PACK_Q`.
- **Dependencies/integration:** `quad.h` + generic divide core.
- **Risks/study notes:** Highest complexity/latency among these wrappers; test rounding and underflow signaling paths.

### FILE: `sources/base-system/glibc/soft-fp/double.h`
- **Purpose:** IEEE-754 double format definition and operation macro bindings.
- **Important symbols/config:** `_FP_FRACBITS_D=53`, `_FP_EXPBITS_D=11`, bias `1023`; dual layout branches for `_FP_W_TYPE_SIZE < 64` vs `>=64`; full op macro map (`FP_ADD_D`, `FP_DIV_D`, `FP_TO_INT_D`, etc.).
- **Dependencies/integration:** Central format adapter between `soft-fp.h` generic engine and C ABI `DFtype`.
- **Risks/study notes:** Many compile-time branches (word-size/endian) are easy to regress; one-word branch leaves mul/div implementation target-selectable.

### FILE: `sources/base-system/glibc/soft-fp/eqdf2.c`
- **Purpose:** Equality comparator (`__eqdf2`, alias `__nedf2`) returning GCC runtime convention.
- **Important symbols/config:** `FP_UNPACK_RAW_D`; `FP_CMP_EQ_D(r, A, B, 1)`.
- **Dependencies/integration:** Exposes compare builtins expected by compiler-generated code.
- **Risks/study notes:** Uses raw unpack + compare macro to trigger invalid on NaN per `ex=1`; aliasing means both eq/ne entry names share semantics contract.

### FILE: `sources/base-system/glibc/soft-fp/eqhf2.c`
- **Purpose:** Half-precision equality compare (`__eqhf2`, alias `__nehf2`).
- **Important symbols/config:** `FP_UNPACK_RAW_H`, `FP_CMP_EQ_H(...,1)`.
- **Dependencies/integration:** `half.h` compare-only support.
- **Risks/study notes:** Half support is newer; pay attention to NaN payload/signaling compatibility.

### FILE: `sources/base-system/glibc/soft-fp/eqsf2.c`
- **Purpose:** Single-precision equality compare (`__eqsf2`, alias `__nesf2`).
- **Important symbols/config:** `FP_UNPACK_RAW_S`, `FP_CMP_EQ_S`.
- **Dependencies/integration:** libgcc-style compare ABI.
- **Risks/study notes:** Same NaN/invalid signaling caveat.

### FILE: `sources/base-system/glibc/soft-fp/eqtf2.c`
- **Purpose:** Quad equality compare (`__eqtf2`, alias `__netf2`).
- **Important symbols/config:** `FP_UNPACK_RAW_Q`, `FP_CMP_EQ_Q`.
- **Dependencies/integration:** quad compare runtime symbol.
- **Risks/study notes:** Quad NaN ordering behavior should be fuzz-tested due to wider payload paths.

### FILE: `sources/base-system/glibc/soft-fp/extendbfsf2.c`
- **Purpose:** Convert bfloat16 to IEEE single (`__extendbfsf2`).
- **Important symbols/config:** `#define FP_NO_EXACT_UNDERFLOW`; `FP_EXTEND(S,B,1,1,...)`; raw unpack/pack.
- **Dependencies/integration:** `brain.h` + `single.h` traits.
- **Risks/study notes:** Underflow-exception policy intentionally relaxed; confirm that’s desired for widening conversions.

### FILE: `sources/base-system/glibc/soft-fp/extenddftf2.c`
- **Purpose:** Widen double to quad (`__extenddftf2`).
- **Important symbols/config:** `FP_NO_EXACT_UNDERFLOW`; `FP_EXTEND(Q,D,4,2,...)` on 32-bit-word hosts else `(2,1)`.
- **Dependencies/integration:** Uses word-count parameters tied to `_FP_W_TYPE_SIZE`.
- **Risks/study notes:** Wrong lane-count parameters would silently corrupt significand placement.

### FILE: `sources/base-system/glibc/soft-fp/extended.h`
- **Purpose:** IEEE extended (`XFtype`) format definition and operation bindings.
- **Important symbols/config:** `_FP_FRACBITS_E=64`, `_FP_EXPBITS_E=15`; separate 32-bit-word and 64-bit-word layouts; custom `_FP_SQRT_MEAT_E`.
- **Dependencies/integration:** Bridges mode `XF` with generic soft-fp engine; used by `extendhfxf2`, `extendxftf2`.
- **Risks/study notes:** Extended format packing is target/ABI-sensitive (padding, explicit integer bit handling); high regression risk across endian/word-size variants.

### FILE: `sources/base-system/glibc/soft-fp/extendhfdf2.c`
- **Purpose:** Widen half to double (`__extendhfdf2`).
- **Important symbols/config:** `FP_NO_EXACT_UNDERFLOW`; `FP_EXTEND(D,H,2,1)` or `(1,1)` by word-size.
- **Dependencies/integration:** `half.h`→`double.h` bridge wrapper.
- **Risks/study notes:** Parameter branch depends on `_FP_FRACBITS_D`; verify on unusual word sizes.

### FILE: `sources/base-system/glibc/soft-fp/extendhfsf2.c`
- **Purpose:** Widen half to single (`__extendhfsf2`).
- **Important symbols/config:** `FP_EXTEND(S,H,1,1)`.
- **Dependencies/integration:** simple raw unpack/pack conversion wrapper.
- **Risks/study notes:** Underflow suppression macro present; confirm exception model against hardware expectations.

### FILE: `sources/base-system/glibc/soft-fp/extendhftf2.c`
- **Purpose:** Widen half to quad (`__extendhftf2`).
- **Important symbols/config:** `FP_EXTEND(Q,H,4,1)` or `(2,1)` depending `_FP_W_TYPE_SIZE`.
- **Dependencies/integration:** `half.h` + `quad.h`.
- **Risks/study notes:** Same lane-count sensitivity as other wideners.

### FILE: `sources/base-system/glibc/soft-fp/extendhfxf2.c`
- **Purpose:** Widen half to extended (`__extendhfxf2`).
- **Important symbols/config:** `FP_EXTEND(E,H,4,1)` or `(2,1)`.
- **Dependencies/integration:** uses `extended.h` raw packer.
- **Risks/study notes:** XF ABI differences make this path platform-fragile.

### FILE: `sources/base-system/glibc/soft-fp/extendsfdf2.c`
- **Purpose:** Widen single to double (`__extendsfdf2`).
- **Important symbols/config:** `FP_NO_EXACT_UNDERFLOW`; `FP_EXTEND(D,S,2,1)` or `(1,1)`.
- **Dependencies/integration:** `single.h`→`double.h`.
- **Risks/study notes:** Exception suppression and word-size branch are key review points.

### FILE: `sources/base-system/glibc/soft-fp/extendsftf2.c`
- **Purpose:** Widen single to quad (`__extendsftf2`).
- **Important symbols/config:** `FP_EXTEND(Q,S,4,1)` or `(2,1)`.
- **Dependencies/integration:** used for compiler-emitted widening to TFmode.
- **Risks/study notes:** Ensure quad pack raw path matches target TF representation.

### FILE: `sources/base-system/glibc/soft-fp/extendxftf2.c`
- **Purpose:** Convert extended to quad (`__extendxftf2`).
- **Important symbols/config:** `FP_INIT_TRAPPING_EXCEPTIONS`; `FP_EXTEND(Q,E,4,4)` or `(2,2)`.
- **Dependencies/integration:** `extended.h` source + `quad.h` destination.
- **Risks/study notes:** Uses trapping-exception init (different from most wrappers); behavior differs under FE trap settings.

### FILE: `sources/base-system/glibc/soft-fp/fixdfdi.c`
- **Purpose:** Double to signed 64-bit integer (`__fixdfdi`).
- **Important symbols/config:** `FP_TO_INT_D(r, A, DI_BITS, 1)` (`1` = signed conversion).
- **Dependencies/integration:** integer-conversion builtin hook.
- **Risks/study notes:** Saturation/invalid behavior entirely macro-defined; wrapper stores into unsigned carrier (`UDItype`) then returns signed type.

### FILE: `sources/base-system/glibc/soft-fp/fixdfsi.c`
- **Purpose:** Double to signed 32-bit (`__fixdfsi`).
- **Important symbols/config:** `FP_TO_INT_D(..., SI_BITS, 1)`.
- **Dependencies/integration:** same pattern as above.
- **Risks/study notes:** Narrower range => frequent overflow/invalid paths to test.

### FILE: `sources/base-system/glibc/soft-fp/fixdfti.c`
- **Purpose:** Double to signed 128-bit (`__fixdfti`).
- **Important symbols/config:** `FP_TO_INT_D(..., TI_BITS, 1)`.
- **Dependencies/integration:** relies on `TItype/UTItype` availability in target toolchain.
- **Risks/study notes:** 128-bit ABI portability is a common integration pain point.

### FILE: `sources/base-system/glibc/soft-fp/fixhfdi.c`
- **Purpose:** Half to signed 64-bit (`__fixhfdi`).
- **Important symbols/config:** `FP_TO_INT_H(..., DI_BITS, 1)`.
- **Dependencies/integration:** half-mode conversion runtime.
- **Risks/study notes:** Half precision has coarse quantization; conversion tests need boundary coverage near integer thresholds.

### FILE: `sources/base-system/glibc/soft-fp/fixhfsi.c`
- **Purpose:** Half to signed 32-bit (`__fixhfsi`).
- **Important symbols/config:** `FP_TO_INT_H(..., SI_BITS, 1)`.
- **Dependencies/integration:** same macro conversion path.
- **Risks/study notes:** Same threshold/overflow sensitivity as other `fix*si`.

### FILE: `sources/base-system/glibc/soft-fp/fixhfti.c`
- **Purpose:** Half to signed 128-bit (`__fixhfti`).
- **Important symbols/config:** `FP_TO_INT_H(..., TI_BITS, 1)`.
- **Dependencies/integration:** half + 128-bit integer runtime.
- **Risks/study notes:** Large destination size with tiny source precision can hide logic bugs; verify sign/NaN handling.

### FILE: `sources/base-system/glibc/soft-fp/fixsfdi.c`
- **Purpose:** Single to signed 64-bit (`__fixsfdi`).
- **Important symbols/config:** `FP_TO_INT_S(..., DI_BITS, 1)`.
- **Dependencies/integration:** SFmode conversion builtin.
- **Risks/study notes:** wrapper minimal; correctness sits in macro engine.

### FILE: `sources/base-system/glibc/soft-fp/fixsfsi.c`
- **Purpose:** Single to signed 32-bit (`__fixsfsi`).
- **Important symbols/config:** `FP_TO_INT_S(..., SI_BITS, 1)`.
- **Dependencies/integration:** compiler helper symbol.
- **Risks/study notes:** boundary rounding/truncation behavior is key.

### FILE: `sources/base-system/glibc/soft-fp/fixsfti.c`
- **Purpose:** Single to signed 128-bit (`__fixsfti`).
- **Important symbols/config:** `FP_TO_INT_S(..., TI_BITS, 1)`.
- **Dependencies/integration:** SFmode + TI integer support.
- **Risks/study notes:** mostly ABI/portability risk.

### FILE: `sources/base-system/glibc/soft-fp/fixtfdi.c`
- **Purpose:** Quad to signed 64-bit (`__fixtfdi`).
- **Important symbols/config:** `FP_TO_INT_Q(..., DI_BITS, 1)`.
- **Dependencies/integration:** TFmode conversion helper.
- **Risks/study notes:** quad carries many edge cases (huge exponents, NaN payloads).

### FILE: `sources/base-system/glibc/soft-fp/fixtfsi.c`
- **Purpose:** Quad to signed 32-bit (`__fixtfsi`).
- **Important symbols/config:** `FP_TO_INT_Q(..., SI_BITS, 1)`.
- **Dependencies/integration:** same as above.
- **Risks/study notes:** strong overflow-path coverage needed.

### FILE: `sources/base-system/glibc/soft-fp/fixtfti.c`
- **Purpose:** Quad to signed 128-bit (`__fixtfti`).
- **Important symbols/config:** `FP_TO_INT_Q(..., TI_BITS, 1)`.
- **Dependencies/integration:** TFmode to TI helper.
- **Risks/study notes:** 128-bit destination can still overflow on TF; invalid signaling path should be validated.

### FILE: `sources/base-system/glibc/soft-fp/fixunsdfdi.c`
- **Purpose:** Double to unsigned 64-bit (`__fixunsdfdi`).
- **Important symbols/config:** `FP_TO_INT_D(..., DI_BITS, 0)` (`0` = unsigned).
- **Dependencies/integration:** unsigned conversion ABI symbol.
- **Risks/study notes:** negative input handling for unsigned conversions is subtle and macro-policy-dependent.

### FILE: `sources/base-system/glibc/soft-fp/fixunsdfsi.c`
- **Purpose:** Double to unsigned 32-bit (`__fixunsdfsi`).
- **Important symbols/config:** `FP_TO_INT_D(..., SI_BITS, 0)`.
- **Dependencies/integration:** runtime conversion helper.
- **Risks/study notes:** high chance of corner-case regressions at `-0`, NaN, and >UINT_MAX edges.

### FILE: `sources/base-system/glibc/soft-fp/fixunsdfti.c`
- **Purpose:** Double to unsigned 128-bit (`__fixunsdfti`).
- **Important symbols/config:** `FP_TO_INT_D(..., TI_BITS, 0)`.
- **Dependencies/integration:** DF→UTI conversion path.
- **Risks/study notes:** validates large-integer assembly/disassembly macros.

### FILE: `sources/base-system/glibc/soft-fp/fixunshfdi.c`
- **Purpose:** Half to unsigned 64-bit (`__fixunshfdi`).
- **Important symbols/config:** `FP_TO_INT_H(..., DI_BITS, 0)`.
- **Dependencies/integration:** half unsigned conversion hook.
- **Risks/study notes:** negative-half input semantics should be checked carefully.

### FILE: `sources/base-system/glibc/soft-fp/fixunshfsi.c`
- **Purpose:** Half to unsigned 32-bit (`__fixunshfsi`).
- **Important symbols/config:** `FP_TO_INT_H(..., SI_BITS, 0)`.
- **Dependencies/integration:** same framework.
- **Risks/study notes:** half quantization makes boundary tests mandatory.

### FILE: `sources/base-system/glibc/soft-fp/fixunshfti.c`
- **Purpose:** Half to unsigned 128-bit (`__fixunshfti`).
- **Important symbols/config:** `FP_TO_INT_H(..., TI_BITS, 0)`.
- **Dependencies/integration:** half + UTI support.
- **Risks/study notes:** mostly policy/ABI risk, not local code risk.

### FILE: `sources/base-system/glibc/soft-fp/fixunssfdi.c`
- **Purpose:** Single to unsigned 64-bit (`__fixunssfdi`).
- **Important symbols/config:** `FP_TO_INT_S(..., DI_BITS, 0)`.
- **Dependencies/integration:** SF unsigned conversion helper.
- **Risks/study notes:** ensure consistent behavior with hardware conversion intrinsics where used.

### FILE: `sources/base-system/glibc/soft-fp/fixunssfsi.c`
- **Purpose:** Single to unsigned 32-bit (`__fixunssfsi`).
- **Important symbols/config:** `FP_TO_INT_S(..., SI_BITS, 0)`.
- **Dependencies/integration:** compiler runtime symbol.
- **Risks/study notes:** negative and NaN inputs are key behavior points.

### FILE: `sources/base-system/glibc/soft-fp/fixunssfti.c`
- **Purpose:** Single to unsigned 128-bit (`__fixunssfti`).
- **Important symbols/config:** `FP_TO_INT_S(..., TI_BITS, 0)`.
- **Dependencies/integration:** SF→UTI soft conversion.
- **Risks/study notes:** verify toolchain support for TI types on all intended targets.

### FILE: `sources/base-system/glibc/soft-fp/fixunstfdi.c`
- **Purpose:** Quad to unsigned 64-bit (`__fixunstfdi`).
- **Important symbols/config:** `FP_TO_INT_Q(..., DI_BITS, 0)`.
- **Dependencies/integration:** TF unsigned helper.
- **Risks/study notes:** wide source range stresses overflow and invalid logic.

### FILE: `sources/base-system/glibc/soft-fp/fixunstfsi.c`
- **Purpose:** Quad to unsigned 32-bit (`__fixunstfsi`).
- **Important symbols/config:** `FP_TO_INT_Q(..., SI_BITS, 0)`.
- **Dependencies/integration:** same runtime family.
- **Risks/study notes:** edge-case conformance with GCC libgcc expectations is essential.

### FILE: `sources/base-system/glibc/soft-fp/fixunstfti.c`
- **Purpose:** Quad to unsigned 128-bit (`__fixunstfti`).
- **Important symbols/config:** `FP_TO_INT_Q(..., TI_BITS, 0)`.
- **Dependencies/integration:** TF→UTI conversion hook.
- **Risks/study notes:** test NaN, infinities, and boundary exponents.

### FILE: `sources/base-system/glibc/soft-fp/floatdibf.c`
- **Purpose:** Signed 64-bit int to bfloat16 (`__floatdibf`).
- **Important symbols/config:** `FP_FROM_INT_B(..., DI_BITS, UDItype)` + `FP_INIT_ROUNDMODE`.
- **Dependencies/integration:** `brain.h` conversion macros.
- **Risks/study notes:** bfloat16 has short mantissa; heavy rounding loss by design.

### FILE: `sources/base-system/glibc/soft-fp/floatdidf.c`
- **Purpose:** Signed 64-bit int to double (`__floatdidf`).
- **Important symbols/config:** `FP_FROM_INT_D(..., DI_BITS, UDItype)`.
- **Dependencies/integration:** DFmode int-to-float helper.
- **Risks/study notes:** exception and rounding mode are active (`FP_INIT_ROUNDMODE`).

### FILE: `sources/base-system/glibc/soft-fp/floatdihf.c`
- **Purpose:** Signed 64-bit int to half (`__floatdihf`).
- **Important symbols/config:** `FP_FROM_INT_H(..., DI_BITS, UDItype)`.
- **Dependencies/integration:** half conversion runtime.
- **Risks/study notes:** extreme rounding/overflow frequency due to half range.

### FILE: `sources/base-system/glibc/soft-fp/floatdisf.c`
- **Purpose:** Signed 64-bit int to single (`__floatdisf`).
- **Important symbols/config:** `FP_FROM_INT_S(..., DI_BITS, UDItype)`.
- **Dependencies/integration:** SFmode runtime symbol.
- **Risks/study notes:** precision truncation for large integers is expected.

### FILE: `sources/base-system/glibc/soft-fp/floatditf.c`
- **Purpose:** Signed 64-bit int to quad (`__floatditf`).
- **Important symbols/config:** `#define FP_NO_EXCEPTIONS`; raw from-int + pack.
- **Dependencies/integration:** TFmode conversion without exception handling overhead.
- **Risks/study notes:** different exception policy than neighboring converters; important for consistency audits.

### FILE: `sources/base-system/glibc/soft-fp/floatsidf.c`
- **Purpose:** Signed 32-bit int to double (`__floatsidf`).
- **Important symbols/config:** `FP_NO_EXCEPTIONS`; `FP_FROM_INT_D(..., SI_BITS, USItype)`.
- **Dependencies/integration:** lightweight helper with exceptions disabled.
- **Risks/study notes:** policy asymmetry (no exceptions here, exceptions enabled in other files) is deliberate but easy to misread.

### FILE: `sources/base-system/glibc/soft-fp/floatsihf.c`
- **Purpose:** Signed 32-bit int to half (`__floatsihf`).
- **Important symbols/config:** uses exception flow (`FP_DECL_EX`, `FP_HANDLE_EXCEPTIONS`).
- **Dependencies/integration:** half converter wrapper.
- **Risks/study notes:** unlike `floatsidf`, this one enables exceptions; reviewers should track these per-symbol ABI choices.

### FILE: `sources/base-system/glibc/soft-fp/floatsisf.c`
- **Purpose:** Signed 32-bit int to single (`__floatsisf`).
- **Important symbols/config:** `FP_FROM_INT_S(..., SI_BITS, USItype)` with roundmode/exceptions.
- **Dependencies/integration:** common int→SF helper.
- **Risks/study notes:** check against compiler expectations for FE_INVALID/INEXACT behavior.

### FILE: `sources/base-system/glibc/soft-fp/floatsitf.c`
- **Purpose:** Signed 32-bit int to quad (`__floatsitf`).
- **Important symbols/config:** `FP_NO_EXCEPTIONS`.
- **Dependencies/integration:** minimal TF conversion path.
- **Risks/study notes:** exception suppression difference vs `floattisf`/`floattitf`.

### FILE: `sources/base-system/glibc/soft-fp/floattibf.c`
- **Purpose:** Signed 128-bit int to bfloat16 (`__floattibf`).
- **Important symbols/config:** `FP_FROM_INT_B(..., TI_BITS, UTItype)`.
- **Dependencies/integration:** uses BF mode definitions in `brain.h`.
- **Risks/study notes:** massive precision collapse; roundmode correctness is the main concern.

### FILE: `sources/base-system/glibc/soft-fp/floattidf.c`
- **Purpose:** Signed 128-bit int to double (`__floattidf`).
- **Important symbols/config:** `FP_FROM_INT_D(..., TI_BITS, UTItype)`.
- **Dependencies/integration:** DF int-conversion helper for TI inputs.
- **Risks/study notes:** validates large-integer extraction macros.

### FILE: `sources/base-system/glibc/soft-fp/floattihf.c`
- **Purpose:** Signed 128-bit int to half (`__floattihf`).
- **Important symbols/config:** `FP_FROM_INT_H(..., TI_BITS, UTItype)`.
- **Dependencies/integration:** half conversion path.
- **Risks/study notes:** practically always rounded/overflowed for large TI values.

### FILE: `sources/base-system/glibc/soft-fp/floattisf.c`
- **Purpose:** Signed 128-bit int to single (`__floattisf`).
- **Important symbols/config:** `FP_FROM_INT_S(..., TI_BITS, UTItype)`.
- **Dependencies/integration:** SF converter wrapper.
- **Risks/study notes:** same large-range rounding behavior.

### FILE: `sources/base-system/glibc/soft-fp/floattitf.c`
- **Purpose:** Signed 128-bit int to quad (`__floattitf`).
- **Important symbols/config:** `FP_FROM_INT_Q(..., TI_BITS, UTItype)`.
- **Dependencies/integration:** TFmode converter symbol.
- **Risks/study notes:** broad input range makes this a good reference path for TI→FP correctness testing.

### FILE: `sources/base-system/glibc/soft-fp/floatundibf.c`
- **Purpose:** Unsigned 64-bit int to bfloat16 (`__floatundibf`).
- **Important symbols/config:** `FP_FROM_INT_B(..., DI_BITS, UDItype)`.
- **Dependencies/integration:** unsigned conversion variant.
- **Risks/study notes:** ensure sign handling stays strictly unsigned throughout macro path.

### FILE: `sources/base-system/glibc/soft-fp/floatundidf.c`
- **Purpose:** Unsigned 64-bit int to double (`__floatundidf`).
- **Important symbols/config:** `FP_FROM_INT_D(..., DI_BITS, UDItype)`.
- **Dependencies/integration:** unsigned DF helper.
- **Risks/study notes:** boundary around `2^53` is important for exactness testing.

### FILE: `sources/base-system/glibc/soft-fp/floatundihf.c`
- **Purpose:** Unsigned 64-bit int to half (`__floatundihf`).
- **Important symbols/config:** `FP_FROM_INT_H(..., DI_BITS, UDItype)`.
- **Dependencies/integration:** HF unsigned converter.
- **Risks/study notes:** high overflow frequency and limited mantissa.

### FILE: `sources/base-system/glibc/soft-fp/floatundisf.c`
- **Purpose:** Unsigned 64-bit int to single (`__floatundisf`).
- **Important symbols/config:** `FP_FROM_INT_S(..., DI_BITS, UDItype)`.
- **Dependencies/integration:** SF unsigned helper.
- **Risks/study notes:** exactness cutoff at `2^24` for single.

### FILE: `sources/base-system/glibc/soft-fp/floatunditf.c`
- **Purpose:** Unsigned 64-bit int to quad (`__floatunditf`).
- **Important symbols/config:** `FP_NO_EXCEPTIONS`.
- **Dependencies/integration:** fast TF unsigned conversion path.
- **Risks/study notes:** exception policy differs from many int→fp wrappers.

### FILE: `sources/base-system/glibc/soft-fp/floatunsidf.c`
- **Purpose:** Unsigned 32-bit int to double (`__floatunsidf`).
- **Important symbols/config:** `FP_NO_EXCEPTIONS`; `FP_FROM_INT_D(..., SI_BITS, USItype)`.
- **Dependencies/integration:** common compiler builtin helper.
- **Risks/study notes:** no FE side effects by design.

### FILE: `sources/base-system/glibc/soft-fp/floatunsihf.c`
- **Purpose:** Unsigned 32-bit int to half (`__floatunsihf`).
- **Important symbols/config:** roundmode + exception handling enabled.
- **Dependencies/integration:** HF unsigned conversion wrapper.
- **Risks/study notes:** differing exception model vs `floatunsidf` should be documented in tests.

### FILE: `sources/base-system/glibc/soft-fp/floatunsisf.c`
- **Purpose:** Unsigned 32-bit int to single (`__floatunsisf`).
- **Important symbols/config:** `FP_FROM_INT_S(..., SI_BITS, USItype)` with exceptions.
- **Dependencies/integration:** SF unsigned converter.
- **Risks/study notes:** verify inexact flag on non-representable values.

### FILE: `sources/base-system/glibc/soft-fp/floatunsitf.c`
- **Purpose:** Unsigned 32-bit int to quad (`__floatunsitf`).
- **Important symbols/config:** `FP_NO_EXCEPTIONS`.
- **Dependencies/integration:** TF unsigned conversion helper.
- **Risks/study notes:** exception suppression again differs from HF/SF variants.

### FILE: `sources/base-system/glibc/soft-fp/floatuntibf.c`
- **Purpose:** Unsigned 128-bit int to bfloat16 (`__floatuntibf`).
- **Important symbols/config:** `FP_FROM_INT_B(..., TI_BITS, UTItype)`.
- **Dependencies/integration:** BF unsigned converter.
- **Risks/study notes:** heavy rounding and potential overflow to inf for very large inputs.

### FILE: `sources/base-system/glibc/soft-fp/floatuntidf.c`
- **Purpose:** Unsigned 128-bit int to double (`__floatuntidf`).
- **Important symbols/config:** `FP_FROM_INT_D(..., TI_BITS, UTItype)`.
- **Dependencies/integration:** DF converter for UTI.
- **Risks/study notes:** validate correctness near `2^64`, `2^113` style boundaries.

### FILE: `sources/base-system/glibc/soft-fp/floatuntihf.c`
- **Purpose:** Unsigned 128-bit int to half (`__floatuntihf`).
- **Important symbols/config:** `FP_FROM_INT_H(..., TI_BITS, UTItype)`.
- **Dependencies/integration:** HF unsigned converter.
- **Risks/study notes:** almost all large inputs overflow; ensure exception path stable.

### FILE: `sources/base-system/glibc/soft-fp/floatuntisf.c`
- **Purpose:** Unsigned 128-bit int to single (`__floatuntisf`).
- **Important symbols/config:** `FP_FROM_INT_S(..., TI_BITS, UTItype)`.
- **Dependencies/integration:** SF unsigned conversion ABI symbol.
- **Risks/study notes:** verify inexact/overflow behavior on huge UTI values.

### FILE: `sources/base-system/glibc/soft-fp/floatuntitf.c`
- **Purpose:** Unsigned 128-bit int to quad (`__floatuntitf`).
- **Important symbols/config:** `FP_FROM_INT_Q(..., TI_BITS, UTItype)` with exceptions enabled.
- **Dependencies/integration:** TF unsigned converter.
- **Risks/study notes:** exception-enabled unlike some TF int→fp helpers; consistency should be explicitly tested.

### FILE: `sources/base-system/glibc/soft-fp/gedf2.c`
- **Purpose:** Ordered compare helper (`__gedf2`, alias `__gtdf2`) for double.
- **Important symbols/config:** `FP_CMP_D(r,A,B,-2,2)` chooses return code for unordered as `-2`.
- **Dependencies/integration:** compiler runtime compare ABI.
- **Risks/study notes:** return-code protocol is non-boolean and easy to misuse by callers.

### FILE: `sources/base-system/glibc/soft-fp/gesf2.c`
- **Purpose:** Ordered compare helper for single (`__gesf2`, alias `__gtsf2`).
- **Important symbols/config:** `FP_CMP_S(...,-2,2)`.
- **Dependencies/integration:** SF compare runtime.
- **Risks/study notes:** unordered NaN code path must match libgcc expectations.

### FILE: `sources/base-system/glibc/soft-fp/getf2.c`
- **Purpose:** Ordered compare helper for quad (`__getf2`, alias `__gttf2`).
- **Important symbols/config:** `FP_CMP_Q(...,-2,2)`.
- **Dependencies/integration:** TF compare symbol.
- **Risks/study notes:** quad compare correctness depends on robust classification macros.

### FILE: `sources/base-system/glibc/soft-fp/half.h`
- **Purpose:** IEEE half format traits and helper macros.
- **Important symbols/config:** `_FP_FRACBITS_H=11`, `_FP_EXPBITS_H=5`, bias `15`; `HFtype` mode `HF`; pack/unpack/int-conversion macros; only `FP_CMP_EQ_H` compare op exported.
- **Dependencies/integration:** plugs half format into shared engine without full arithmetic macro map.
- **Risks/study notes:** comment states HF arithmetic not implemented in this header; conversion/compare-only coverage is expected.

### FILE: `sources/base-system/glibc/soft-fp/ledf2.c`
- **Purpose:** “less/equal” style compare helper (`__ledf2`, alias `__ltdf2`) for double.
- **Important symbols/config:** `FP_CMP_D(...,2,2)` returns `2` for unordered.
- **Dependencies/integration:** libgcc comparator ABI variant.
- **Risks/study notes:** subtle difference from `gedf2` unordered code (`2` vs `-2`).

### FILE: `sources/base-system/glibc/soft-fp/lesf2.c`
- **Purpose:** Single counterpart of `ledf2` (`__lesf2`, alias `__ltsf2`).
- **Important symbols/config:** `FP_CMP_S(...,2,2)`.
- **Dependencies/integration:** SF compare ABI family.
- **Risks/study notes:** same unordered code semantics as `ledf2`.

### FILE: `sources/base-system/glibc/soft-fp/letf2.c`
- **Purpose:** Quad counterpart (`__letf2`, alias `__lttf2`).
- **Important symbols/config:** `FP_CMP_Q(...,2,2)`.
- **Dependencies/integration:** TF compare ABI family.
- **Risks/study notes:** NaN/unordered return protocol must be kept aligned with caller-side logic.

### FILE: `sources/base-system/glibc/soft-fp/muldf3.c`
- **Purpose:** Software `double` multiplication (`__muldf3`).
- **Important symbols/config:** canonical unpack/pack (`FP_UNPACK_D`, `FP_MUL_D`, `FP_PACK_D`).
- **Dependencies/integration:** `double.h` mul meat selection via target macros.
- **Risks/study notes:** multiplication engine choice in op headers materially affects performance and corner behavior.

### FILE: `sources/base-system/glibc/soft-fp/mulsf3.c`
- **Purpose:** Software `float` multiplication (`__mulsf3`).
- **Important symbols/config:** `FP_UNPACK_S`, `FP_MUL_S`, `FP_PACK_S`.
- **Dependencies/integration:** single format specialization.
- **Risks/study notes:** same target mul-meat dependency.

### FILE: `sources/base-system/glibc/soft-fp/multf3.c`
- **Purpose:** Software quad multiplication (`__multf3`).
- **Important symbols/config:** `FP_UNPACK_Q`, `FP_MUL_Q`, `FP_PACK_Q`.
- **Dependencies/integration:** quad format and multiword ops.
- **Risks/study notes:** highest computational complexity among mul wrappers.

### FILE: `sources/base-system/glibc/soft-fp/negdf2.c`
- **Purpose:** Negate double (`__negdf2`) by flipping sign.
- **Important symbols/config:** `FP_UNPACK_RAW_D`, `FP_NEG_D`, `FP_PACK_RAW_D`; no explicit exception handling.
- **Dependencies/integration:** lightweight unary helper symbol.
- **Risks/study notes:** raw path preserves payload bits directly; relies on macro correctness for `-0` handling.

### FILE: `sources/base-system/glibc/soft-fp/negsf2.c`
- **Purpose:** Negate single (`__negsf2`).
- **Important symbols/config:** `FP_UNPACK_RAW_S`, `FP_NEG_S`, `FP_PACK_RAW_S`.
- **Dependencies/integration:** SF unary helper.
- **Risks/study notes:** same raw-bit sign-toggle behavior.

### FILE: `sources/base-system/glibc/soft-fp/negtf2.c`
- **Purpose:** Negate quad (`__negtf2`).
- **Important symbols/config:** `FP_UNPACK_RAW_Q`, `FP_NEG_Q`, `FP_PACK_RAW_Q`.
- **Dependencies/integration:** TF unary helper.
- **Risks/study notes:** no exception path; only bit-level sign manipulation expected.

### FILE: `sources/base-system/glibc/soft-fp/op-1.h`
- **Purpose:** Core fraction arithmetic primitives for 1-word significands.
- **Important symbols/config:** declaration/copy/shift/sticky macros, raw pack/unpack helpers, multiply/divide/sqrt meat variants (`_imm`, `_wide`, `_hard`, `udiv`), int assemble/disassemble.
- **Dependencies/integration:** foundational layer used by `half.h`/`single.h`/`brain.h` and generic `_FP_*` algorithms.
- **Risks/study notes:** macro side effects and constant-fold branches (`__builtin_constant_p`) can be fragile; this file is central to correctness and performance.

### FILE: `sources/base-system/glibc/soft-fp/op-2.h`
- **Purpose:** Two-word fraction primitives for wider formats (notably 64-bit double on 32-bit words).
- **Important symbols/config:** `_FP_FRAC_*_2` shifts/add/sub/clz, raw pack/unpack, wide multiplication variants, division via `udiv_qrnnd`, sqrt meat, int assembly helpers.
- **Dependencies/integration:** relies on low-level helpers like `add_ssaaaa`, `sub_ddmmss`, `umul_ppmm`; consumed by `double.h` and others.
- **Risks/study notes:** carry/borrow logic and normalization in multiword divide are high-risk hotspots.

### FILE: `sources/base-system/glibc/soft-fp/op-4.h`
- **Purpose:** Four-word fraction primitives for quad/extended multiword math.
- **Important symbols/config:** generic shift/sticky ops over arrays, 4-word add/sub/dec/clz, raw pack/unpack, very large mul/div/sqrt meat, conversion between 1/2/4-word forms.
- **Dependencies/integration:** used by `quad.h`/`extended.h` style formats and high-precision wrappers.
- **Risks/study notes:** very macro-dense and historically bug-prone area (comments indicate prior breakage); regression tests should target shifts/sticky and long division.

### FILE: `sources/base-system/glibc/soft-fp/op-8.h`
- **Purpose:** Minimal eight-word primitive set primarily to support op-4 extended products/intermediate storage.
- **Important symbols/config:** `_FP_FRAC_DECL_8`, shifts, sticky right shift, add/sub/clz, copy helpers between 4 and 8 words.
- **Dependencies/integration:** utility layer for extreme-precision intermediate arithmetic (e.g., quad multiply/divide internals).
- **Risks/study notes:** loops over 8 limbs increase chance of off-by-one and carry bugs; only subset of operations exists, so assumptions about completeness are unsafe.

