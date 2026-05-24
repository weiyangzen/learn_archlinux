# Research: sources/base-system/glibc/soft-fp/trunctfbf2.c

Source group: `group-002587-51df949a503c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/soft-fp/op-common.h`
- **Purpose:** Core shared macro implementation for soft-fp arithmetic, conversion, packing/unpacking, comparison, NaN/Inf/denorm handling, and exception signaling.
- **Important symbols/config:** `_FP_UNPACK_CANONICAL`, `_FP_PACK_CANONICAL`, `_FP_PACK_SEMIRAW`, `_FP_ADD_INTERNAL`, `_FP_MUL`, `_FP_FMA`, `_FP_DIV`, `_FP_CMP*`, `_FP_TO_INT*`, `_FP_FROM_INT`, `FP_TRUNC`, `FP_EXTEND`, `_FP_FRAC_SNANP`, `_FP_SETQNAN`.
- **Dependencies/integration:** Parameterized by format (`fs`) and word-count (`wc`), relies on low-level fraction ops from `op-1.h/op-2.h/op-4.h/op-8.h` and policy knobs from `soft-fp.h`/`sfp-machine.h`.
- **Risks:** Heavy macro side effects (arguments are mutated), control-flow labels inside macros, many behavior branches from platform policy (`FP_DENORM_ZERO`, rounding mode, trap masks), easy to misread NaN/signaling behavior.
- **Study notes:** Best read by operation pipeline: unpack → class/align → meat op → normalize/round → pack; track exception bits (`_fex`) alongside value flow.

### `sources/base-system/glibc/soft-fp/quad.h`
- **Purpose:** IEEE-754 quad-precision (`TFtype`) format definition and macro bindings to generic soft-fp engine.
- **Important symbols/config:** Quad constants (`_FP_FRACBITS_Q=113`, `_FP_EXPBITS_Q=15`, `_FP_EXPBIAS_Q=16383`), union layout `_FP_UNION_Q`, and wrapper macros (`FP_UNPACK_Q`, `FP_PACK_Q`, `FP_ADD_Q`, `FP_TRUNC`, etc.).
- **Dependencies/integration:** Uses `soft-fp.h` generic ops; selects 2-word vs 4-word representation based on `_FP_W_TYPE_SIZE`; endian-aware bitfield layout.
- **Risks:** ABI/bitfield layout sensitivity (`_FP_STRUCT_LAYOUT`, endianness), width-dependent paths can diverge subtly across targets.
- **Study notes:** Compare both `_FP_W_TYPE_SIZE < 64` and `>=64` branches; verify same semantic behavior despite different storage decomposition.

### `sources/base-system/glibc/soft-fp/single.h`
- **Purpose:** IEEE single-precision (`SFtype`) format definition and front-end macros to generic soft-fp operations.
- **Important symbols/config:** Single constants (`_FP_FRACBITS_S=24`, `_FP_EXPBITS_S=8`, `_FP_EXPBIAS_S=127`), `_FP_UNION_S`, wrappers like `FP_ADD_S`, `FP_SUB_S`, `FP_TO_INT_S`.
- **Dependencies/integration:** Bridges single precision to macros in `op-common.h` and per-word primitive ops in `op-1.h` etc.
- **Risks:** Bitfield packing/endianness assumptions; FMA width switches on `_FP_W_TYPE_SIZE` can affect corner-path behavior/perf.
- **Study notes:** Good minimal format to understand generic machinery before double/quad.

### `sources/base-system/glibc/soft-fp/soft-fp.h`
- **Purpose:** Global soft-fp framework header: machine hook-in, defaults, exception/rounding policy, and shared macro utilities.
- **Important symbols/config:** `FP_DECL_EX`, `FP_INIT_*`, `FP_HANDLE_EXCEPTIONS`, `FP_SET_EXCEPTION`, rounding macros (`_FP_ROUND_*`), class constants (`FP_CLS_*`), policy toggles (`FP_DENORM_ZERO`, `FP_NO_EXCEPTIONS`).
- **Dependencies/integration:** Includes `sfp-machine.h` and operation layers `op-1.h/op-2.h/op-4.h/op-8.h/op-common.h`; provides common contract for all wrapper C files.
- **Risks:** Behavior is highly configuration-driven; changing machine hooks or defaults silently changes all operations.
- **Study notes:** Start here to understand what each target must define in `sfp-machine.h`.

### `sources/base-system/glibc/soft-fp/subdf3.c`
- **Purpose:** Implements `__subdf3` (`double` subtraction) via soft-fp pipeline.
- **Important symbols/config:** `FP_DECL_D`, `FP_UNPACK_SEMIRAW_D`, `FP_SUB_D`, `FP_PACK_SEMIRAW_D`.
- **Dependencies/integration:** Thin wrapper over generic subtraction in `op-common.h`; exported libgcc/glibc helper symbol.
- **Risks:** Correctness fully depends on semiraw add/sub and exception policy; wrapper itself is straightforward.
- **Study notes:** Representative template for many arithmetic entrypoints.

### `sources/base-system/glibc/soft-fp/subsf3.c`
- **Purpose:** Implements `__subsf3` (`float` subtraction).
- **Important symbols/config:** `FP_DECL_S`, `FP_UNPACK_SEMIRAW_S`, `FP_SUB_S`, `FP_PACK_SEMIRAW_S`.
- **Dependencies/integration:** Single-precision specialization of shared subtraction flow.
- **Risks:** Same as `subdf3.c`; no local algorithmic complexity.
- **Study notes:** Compare with `subdf3.c`/`subtf3.c` to see format-only differences.

### `sources/base-system/glibc/soft-fp/subtf3.c`
- **Purpose:** Implements `__subtf3` (quad `TFtype` subtraction).
- **Important symbols/config:** `FP_DECL_Q`, `FP_UNPACK_SEMIRAW_Q`, `FP_SUB_Q`, `FP_PACK_SEMIRAW_Q`.
- **Dependencies/integration:** Quad front-end over generic subtract macro.
- **Risks:** Quad path depends on `quad.h` word-size branching.
- **Study notes:** Useful to validate that one macro engine scales across precisions.

### `sources/base-system/glibc/soft-fp/testit.c`
- **Purpose:** Standalone test harness comparing soft-fp helper functions against native C operations/conversions/comparisons.
- **Important symbols/config:** Random/special generators, `print_float/print_double`, operation dispatch via compact CLI parsing, `NSPECIALS`.
- **Dependencies/integration:** Uses `soft-fp.h`, `single.h`, `double.h`, and many `__*` runtime helper symbols (`__addsf3`, `__truncdfsf2`, etc.).
- **Risks:** Not production code quality; likely bug in `test_double_int_conv` (calls `r_fixsfsi`/`__fixsfsi` on `double`), architecture-specific FPU control hacks, terse control flow is hard to maintain.
- **Study notes:** Good source for edge-case construction (NaN payloads, denormals), but treat as legacy diagnostic utility.

### `sources/base-system/glibc/soft-fp/truncbfhf2.c`
- **Purpose:** Converts bfloat16 (`BFtype`) to IEEE half (`HFtype`) by lossless BF→SF extension then SF→HF truncation.
- **Important symbols/config:** Fast-path bit shift for 16-bit BF to 32-bit SF, fallback `FP_EXTEND`, then `FP_TRUNC(H,S,...)`.
- **Dependencies/integration:** Depends on `brain.h`, `half.h`, `single.h`; reuses generic truncation/exception machinery.
- **Risks:** Multiple type widths and union reinterpretation assumptions; fast-path and fallback must remain behavior-equivalent for NaN/exception semantics.
- **Study notes:** Demonstrates “bridge through superset format” pattern for unordered formats.

### `sources/base-system/glibc/soft-fp/truncdfbf2.c`
- **Purpose:** Truncates double to bfloat16 (`__truncdfbf2`).
- **Important symbols/config:** `FP_UNPACK_SEMIRAW_D`, `FP_TRUNC(B,D,...)`, `_FP_W_TYPE_SIZE` branch chooses source word-count.
- **Dependencies/integration:** `double.h` + `brain.h` with generic `FP_TRUNC`.
- **Risks:** Precision-loss path correctness hinges on rounding + NaN handling in shared truncation macro.
- **Study notes:** Minimal wrapper; focus analysis on `FP_TRUNC` internals in `op-common.h`.

### `sources/base-system/glibc/soft-fp/truncdfhf2.c`
- **Purpose:** Truncates double to half (`__truncdfhf2`).
- **Important symbols/config:** Same structure as `truncdfbf2.c`, destination `H`.
- **Dependencies/integration:** `double.h`, `half.h`, shared truncation macros.
- **Risks:** Underflow/denormal and signaling-NaN behavior are macro-driven and target-policy-dependent.
- **Study notes:** Pair with `truncsfhf2.c` and `trunctfhf2.c` for source-width comparison.

### `sources/base-system/glibc/soft-fp/truncdfsf2.c`
- **Purpose:** Truncates double to single (`__truncdfsf2`).
- **Important symbols/config:** `FP_TRUNC(S,D,...)`, word-count branch for 32-bit vs 64-bit `_FP_W_TYPE`.
- **Dependencies/integration:** Core runtime conversion used widely by compiler-generated code.
- **Risks:** Any regressions in rounding/inexact exception rules propagate broadly.
- **Study notes:** Canonical “narrowing float conversion” wrapper.

### `sources/base-system/glibc/soft-fp/trunchfbf2.c`
- **Purpose:** Converts half to bfloat16 via lossless HF→SF extension then SF→BF truncation.
- **Important symbols/config:** `FP_EXTEND(S,H,...)`, `FP_TRUNC(B,S,...)`.
- **Dependencies/integration:** `half.h`, `brain.h`, `single.h`.
- **Risks:** Two-stage conversion means exceptions/NaN handling should be audited for equivalence to direct path.
- **Study notes:** Symmetric counterpart to `truncbfhf2.c`.

### `sources/base-system/glibc/soft-fp/truncsfbf2.c`
- **Purpose:** Truncates single to bfloat16.
- **Important symbols/config:** `FP_UNPACK_SEMIRAW_S`, `FP_TRUNC(B,S,1,1,...)`.
- **Dependencies/integration:** Simple wrapper over generic truncation.
- **Risks:** Mostly inherited from `FP_TRUNC`.
- **Study notes:** Good baseline for bfloat destination behavior before wider sources.

### `sources/base-system/glibc/soft-fp/truncsfhf2.c`
- **Purpose:** Truncates single to half.
- **Important symbols/config:** `FP_TRUNC(H,S,1,1,...)`.
- **Dependencies/integration:** `single.h` + `half.h`, shared rounding/exception policy.
- **Risks:** Half precision has tight exponent range; overflow-to-inf vs max-finite mode behavior depends on round mode macros.
- **Study notes:** Useful test target for denormal/overflow edges.

### `sources/base-system/glibc/soft-fp/trunctfbf2.c`
- **Purpose:** Truncates quad to bfloat16.
- **Important symbols/config:** `FP_UNPACK_SEMIRAW_Q`, `FP_TRUNC(B,Q,1,4|2,...)` by word size.
- **Dependencies/integration:** `quad.h`, `brain.h`.
- **Risks:** Very large exponent differences stress underflow/overflow and sticky-bit logic.
- **Study notes:** Stress case for truncation correctness across huge precision gap.

### `sources/base-system/glibc/soft-fp/trunctfdf2.c`
- **Purpose:** Truncates quad to double.
- **Important symbols/config:** `FP_TRUNC(D,Q,2,4)` on 32-bit words, `FP_TRUNC(D,Q,1,2)` on 64-bit words.
- **Dependencies/integration:** Standard quad→double runtime helper.
- **Risks:** Branch-specific word-count code paths need cross-arch coverage.
- **Study notes:** Compare with `trunctfsf2.c` for destination-width effects.

### `sources/base-system/glibc/soft-fp/trunctfhf2.c`
- **Purpose:** Truncates quad to half.
- **Important symbols/config:** Same pipeline with destination `H`.
- **Dependencies/integration:** `quad.h`, `half.h`, generic truncation.
- **Risks:** Extreme narrowing; likely frequent inexact/underflow/overflow signaling depending on input distribution.
- **Study notes:** Good candidate for special-value and boundary tests.

### `sources/base-system/glibc/soft-fp/trunctfsf2.c`
- **Purpose:** Truncates quad to single.
- **Important symbols/config:** `FP_TRUNC(S,Q,...)` with arch-dependent word counts.
- **Dependencies/integration:** Conversion helper used when no hardware quad support.
- **Risks:** Same macro complexity as other truncators.
- **Study notes:** Middle-ground narrowing (less extreme than to half/bfloat).

### `sources/base-system/glibc/soft-fp/trunctfxf2.c`
- **Purpose:** Truncates quad to extended precision (`XFtype`).
- **Important symbols/config:** `FP_TRUNC(E,Q,4,4)` or `(2,2)` by word size.
- **Dependencies/integration:** Uses `extended.h` format frontend plus generic truncation.
- **Risks:** Extended format ABI differences across targets make integration-sensitive.
- **Study notes:** Verify target-specific `extended.h` assumptions when porting.

### `sources/base-system/glibc/soft-fp/truncxfbf2.c`
- **Purpose:** Truncates extended to bfloat16.
- **Important symbols/config:** `FP_UNPACK_SEMIRAW_E`, `FP_TRUNC(B,E,...)`.
- **Dependencies/integration:** `extended.h` + `brain.h`.
- **Risks:** Extended input format diversity can expose edge cases not seen in IEEE-only paths.
- **Study notes:** Pair with `truncxfhf2.c` for shared source-format behavior.

### `sources/base-system/glibc/soft-fp/truncxfhf2.c`
- **Purpose:** Truncates extended to half.
- **Important symbols/config:** `FP_TRUNC(H,E,...)`.
- **Dependencies/integration:** Generic conversion path from `extended.h` to `half.h`.
- **Risks:** Same as above plus half-range saturation behavior.
- **Study notes:** Useful for testing non-IEEE-quad source handling.

### `sources/base-system/glibc/soft-fp/unorddf2.c`
- **Purpose:** Implements unordered check for double (`__unorddf2`): returns 1 if either operand is NaN.
- **Important symbols/config:** Raw unpack (`FP_UNPACK_RAW_D`) and `FP_CMP_UNORD_D(r, A, B, 1)`.
- **Dependencies/integration:** Uses comparison helper that can raise invalid for signaling NaNs.
- **Risks:** Behavior depends on `ex=1` semantics in `_FP_CMP_CHECK_NAN` and exception mask config.
- **Study notes:** Raw unpack is deliberate to preserve NaN classification details before compare logic.

### `sources/base-system/glibc/soft-fp/unordsf2.c`
- **Purpose:** Single-precision unordered check (`__unordsf2`).
- **Important symbols/config:** `FP_UNPACK_RAW_S`, `FP_CMP_UNORD_S(...,1)`.
- **Dependencies/integration:** Same logic as double/quad variants with single frontend.
- **Risks:** Mostly policy-driven exception behavior.
- **Study notes:** Direct format-scaled twin of `unorddf2.c`.

### `sources/base-system/glibc/soft-fp/unordtf2.c`
- **Purpose:** Quad-precision unordered check (`__unordtf2`).
- **Important symbols/config:** `FP_UNPACK_RAW_Q`, `FP_CMP_UNORD_Q(...,1)`.
- **Dependencies/integration:** Quad frontend + shared compare core.
- **Risks:** Quad word-size branches in `quad.h` still apply though wrapper is thin.
- **Study notes:** Together with `unord{sf,df}2.c`, confirms unified compare API across precisions.

