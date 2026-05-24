# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_atan28_core_avx512.S

Source group: `group-003237-da3bc70e632b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `svml_d_acosh8_core_avx512.S`
- **Purpose:** AVX-512/SKL implementation of `_ZGVeN8v_acosh_skx` (8-lane double `acosh`), using `acosh(x)=log(x+sqrt(x*x-1))`.
- **Key symbols/config:** Large constant block `__svml_dacosh_data_internal_avx512` (log tables, polynomial coeffs, thresholds like `SmallThreshold`, `Threshold`, `LargeThreshold`); mask regs `%k0-%k3` steer path selection.
- **Dependencies:** `sysdep.h`, AVX-512 FP/mask instructions (`vrsqrt14pd`, `vpermt2pd`, FMA), scalar fallback `acosh@PLT`.
- **Integration role:** Leaf math kernel for vector ABI symbol; handles normal lanes vectorized, special lanes via scalar loop and lane writeback.
- **Risks:** Accuracy depends on rsqrt refinement and table indexing; special-case mask correctness is critical for NaN/Inf/x<1 behavior and exceptions.
- **Study notes:** Compare with `asinh` AVX-512 core: both share log-table/reciprocal reduction pipeline and similar special-lane fallback scaffolding.

## `svml_d_asin2_core-sse2.S`
- **Purpose:** SSE2 wrapper renaming `_ZGVbN2v_asin` to `_ZGVbN2v_asin_sse2` and including generic core.
- **Key symbols/config:** Single macro define plus include of `../svml_d_asin2_core.S`.
- **Dependencies:** Shared core source, build-time symbol aliasing.
- **Integration role:** Baseline ISA variant selectable by IFUNC dispatcher.
- **Risks:** Wrapper/core symbol mismatch would break dispatch linkage.
- **Study notes:** Pattern repeats across many `*-sse2.S`/`*-avx2.S` wrappers in this group.

## `svml_d_asin2_core.c`
- **Purpose:** IFUNC dispatcher unit for 2-lane vector `asin`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVbN2v_asin`, `ifunc-mathvec-sse4_1.h`, `libc_ifunc_redirected`, hidden alias in shared builds.
- **Dependencies:** glibc IFUNC machinery and resolver macros.
- **Integration role:** Chooses best implementation (e.g., SSE4.1 vs SSE2 baseline) at load/runtime.
- **Risks:** Resolver/header mismatch can silently select wrong ISA path.
- **Study notes:** This C file contains no math; all numerics live in arch-specific `.S` files.

## `svml_d_asin2_core_sse4.S`
- **Purpose:** SSE4 2-lane `asin` kernel `_ZGVbN2v_asin_sse4`.
- **Key symbols/config:** Domain split at `|x|>=0.5`; uses `sqrt(0.5-0.5|x|)` transform; tables `sqrt_coeff`, `poly_coeff`, `Pi2H`; `SmallNorm` gate for rsqrt path stability.
- **Dependencies:** `sysdep.h`, SSE/SSE4 instructions, scalar fallback `asin@PLT`.
- **Integration role:** Primary fast path for 2-lane `asin` when SSE4.1 present.
- **Risks:** Sensitive near `|x|≈1`; fallback mask (`movmskpd`) must correctly catch out-of-domain/special values.
- **Study notes:** Same polynomial constants/shape reappear in AVX2/AVX-512 wider-lane versions.

## `svml_d_asin4_core-sse.S`
- **Purpose:** SSE wrapper for 4-lane `asin` symbol `_ZGVdN4v_asin_sse_wrapper`.
- **Key symbols/config:** Macro rename + include `../svml_d_asin4_core.S`.
- **Dependencies:** Shared core source and wrapper symbol convention.
- **Integration role:** Baseline path feeding IFUNC family.
- **Risks:** Minimal; mainly build/link symbol wiring.
- **Study notes:** Naming `_sse_wrapper` indicates indirection into common implementation.

## `svml_d_asin4_core.c`
- **Purpose:** IFUNC dispatcher for 4-lane vector `asin`.
- **Key symbols/config:** Uses `ifunc-mathvec-avx2.h`; exports redirected `_ZGVdN4v_asin`.
- **Dependencies:** glibc IFUNC resolver for AVX2-capable targets.
- **Integration role:** Selects AVX2 or fallback variant.
- **Risks:** Wrong IFUNC header choice could reduce performance or misdispatch on old CPUs.
- **Study notes:** Mirrors structure of other `*_core.c` dispatch units.

## `svml_d_asin4_core_avx2.S`
- **Purpose:** AVX2 4-lane `asin` kernel `_ZGVdN4v_asin_avx2`.
- **Key symbols/config:** Same `|x|>=0.5` transform; rsqrt seed from packed-single path (`vcvtpd2ps`/`vrsqrtps`); polynomial + sqrt correction constants in `__svml_dasin_data_internal`.
- **Dependencies:** `sysdep.h`, AVX2/FMA instructions, scalar `asin@PLT` fallback lane loop.
- **Integration role:** High-throughput 4-lane backend for IFUNC-selected symbol.
- **Risks:** Mixed-precision rsqrt bootstrap can be numerically fragile without proper correction; special mask `edx` must preserve IEEE semantics.
- **Study notes:** Compare instruction-level differences vs SSE4 and AVX-512 (same math structure, different masking mechanics).

## `svml_d_asin8_core-avx2.S`
- **Purpose:** AVX2 wrapper for 8-lane ABI symbol `_ZGVeN8v_asin`.
- **Key symbols/config:** Macro rename to `_ZGVeN8v_asin_avx2_wrapper` + include generic 8-lane core.
- **Dependencies:** Shared core file.
- **Integration role:** Intermediate variant beneath AVX-512 dispatch tier.
- **Risks:** Wrapper naming consistency only.
- **Study notes:** Used as non-AVX512 alternative for `N8` ABI.

## `svml_d_asin8_core.c`
- **Purpose:** IFUNC dispatcher for 8-lane `asin`.
- **Key symbols/config:** `ifunc-mathvec-avx512-skx.h` for selecting AVX-512 SKX path.
- **Dependencies:** glibc IFUNC infra.
- **Integration role:** Exposes `_ZGVeN8v_asin` with runtime CPU-based backend selection.
- **Risks:** AVX512 resolver assumptions on non-SKX AVX512 subsets.
- **Study notes:** Shared-library hidden alias enables internal calls without PLT.

## `svml_d_asin8_core_avx512.S`
- **Purpose:** AVX-512 8-lane `asin` kernel `_ZGVeN8v_asin_skx`.
- **Key symbols/config:** Mask regs `%k0-%k2` for sign/threshold/special; constants split into individually addressed coeff vectors (`poly_coeff_1..12`, `sqrt_coeff_1..4`, `Pi2H`).
- **Dependencies:** `sysdep.h`, AVX-512 masked ops, scalar `asin@PLT` fallback.
- **Integration role:** Fastest wide-vector `asin` path on SKX-class CPUs.
- **Risks:** Branch/mask interactions around domain boundary (`|x|>1`) and tiny-argument handling.
- **Study notes:** Clear evolution of same algorithm from SSE4/AVX2 but with native masks replacing movemask blends.

## `svml_d_asinh2_core-sse2.S`
- **Purpose:** SSE2 wrapper for 2-lane `asinh`.
- **Key symbols/config:** `_ZGVbN2v_asinh` → `_ZGVbN2v_asinh_sse2`, include shared core.
- **Dependencies:** Generic core include.
- **Integration role:** Baseline ISA target.
- **Risks:** Symbol glue only.
- **Study notes:** Same wrapper idiom as `asin`/`atan`.

## `svml_d_asinh2_core.c`
- **Purpose:** IFUNC dispatcher for 2-lane `asinh`.
- **Key symbols/config:** `ifunc-mathvec-sse4_1.h`, `libc_ifunc_redirected`, hidden alias.
- **Dependencies:** IFUNC resolver headers.
- **Integration role:** Routes to SSE4 or fallback core.
- **Risks:** Dispatch config drift.
- **Study notes:** No algorithmic logic in C wrapper.

## `svml_d_asinh2_core_sse4.S`
- **Purpose:** SSE4 2-lane `asinh` kernel using `log(x+sqrt(x*x+1))` with robust compensated arithmetic.
- **Key symbols/config:** Very large `__svml_dasinh_data_internal` includes log lookup tables (`Log_HA_table`, `Log_LA_table`), masks (`dTopMask*`), thresholds (`dBigThreshold`, `dLittleThreshold`), polynomial coeffs.
- **Dependencies:** `sysdep.h`; scalar `asinh@PLT` fallback.
- **Integration role:** Numerically careful path handling small-x series, medium log1p-like reduction, and large-x scaling trick (`XScale`, exponent tweak by 31).
- **Risks:** Complex control/data flow; table-index and exponent-bit manipulations are high-risk for subtle bugs.
- **Study notes:** This is one of the most intricate kernels in the set; study with a step map (small/normal/huge x branches).

## `svml_d_asinh4_core-sse.S`
- **Purpose:** SSE wrapper for 4-lane `asinh`.
- **Key symbols/config:** Macro alias to `_ZGVdN4v_asinh_sse_wrapper`, include shared core.
- **Dependencies:** Shared assembly core.
- **Integration role:** Baseline vector-width variant.
- **Risks:** Link-symbol correctness.
- **Study notes:** Thin wrapper only.

## `svml_d_asinh4_core.c`
- **Purpose:** IFUNC dispatch file for 4-lane `asinh`.
- **Key symbols/config:** Uses `ifunc-mathvec-avx2.h`.
- **Dependencies:** glibc IFUNC framework.
- **Integration role:** Picks AVX2 or fallback implementation for `_ZGVdN4v_asinh`.
- **Risks:** Resolver/header coupling.
- **Study notes:** Follows common multiarch pattern.

## `svml_d_asinh4_core_avx2.S`
- **Purpose:** AVX2 4-lane `asinh` kernel.
- **Key symbols/config:** Similar to SSE4 version but FMA-heavy and “no split X when FMA available”; uses same large tables (`Log_HA/LA`) and thresholds; special lane fallback via `asinh@PLT`.
- **Dependencies:** `sysdep.h`, AVX2/FMA, scalar libm call.
- **Integration role:** Main performance path for 4-lane on AVX2 CPUs.
- **Risks:** Heavy bit/exponent arithmetic for log reduction and table addressing; lane extraction for table loads is complex.
- **Study notes:** Good reference for how FMA simplifies compensated-sum sections versus SSE4 code.

## `svml_d_asinh8_core-avx2.S`
- **Purpose:** AVX2 wrapper for 8-lane `asinh`.
- **Key symbols/config:** `_ZGVeN8v_asinh` mapped to `_ZGVeN8v_asinh_avx2_wrapper`.
- **Dependencies:** Included generic 8-lane core.
- **Integration role:** Fallback/alternate implementation under AVX512 dispatch.
- **Risks:** Minimal wrapper risk.
- **Study notes:** No numeric logic here.

## `svml_d_asinh8_core.c`
- **Purpose:** IFUNC dispatch file for 8-lane `asinh`.
- **Key symbols/config:** `ifunc-mathvec-avx512-skx.h`.
- **Dependencies:** IFUNC runtime resolver.
- **Integration role:** Exposes runtime-selected `_ZGVeN8v_asinh`.
- **Risks:** CPU feature detection path.
- **Study notes:** Same structure as `asin8` dispatcher.

## `svml_d_asinh8_core_avx512.S`
- **Purpose:** AVX-512 8-lane `asinh` kernel `_ZGVeN8v_asinh_skx`.
- **Key symbols/config:** Shared-style log-table pipeline (`Log_tbl_H/L`, reciprocal rounding with `AddB5`/`RcpBitMask`), small-input polynomial correction (`ca*`, `c*s`), thresholds (`SmallThreshold`, `Threshold`, `LargeThreshold`), sign reinjection by XOR.
- **Dependencies:** `sysdep.h`, AVX-512, scalar `asinh@PLT`.
- **Integration role:** Wide-vector high-performance backend with masked special-lane handling.
- **Risks:** Correctness hinges on mask choreography (`%k0/%k1/%k2`) and table index extraction from reciprocal bits.
- **Study notes:** Architecturally parallel to `acosh8` AVX512 with domain/sign differences.

## `svml_d_atan22_core-sse2.S`
- **Purpose:** SSE2 wrapper for 2-lane vector `atan2(y,x)`.
- **Key symbols/config:** Macro alias to `_ZGVbN2vv_atan2_sse2`, include shared core.
- **Dependencies:** Generic core file.
- **Integration role:** Baseline variant for IFUNC family.
- **Risks:** Symbol wiring only.
- **Study notes:** `vv` ABI indicates two vector arguments.

## `svml_d_atan22_core.c`
- **Purpose:** IFUNC dispatcher for 2-lane vector `atan2`.
- **Key symbols/config:** `ifunc-mathvec-sse4_1.h`, redirected symbol `_ZGVbN2vv_atan2`.
- **Dependencies:** glibc IFUNC macros.
- **Integration role:** Selects SSE4.1 optimized implementation when available.
- **Risks:** Dispatch mismatch would affect both performance and possibly edge-case behavior.
- **Study notes:** Hidden alias used for internal calls in shared libc.

## `svml_d_atan22_core_sse4.S`
- **Purpose:** SSE4 2-lane `atan2` kernel.
- **Key symbols/config:** Computes reduced ratio via |y|/|x| swap logic; high-degree polynomial (`dA19..dA01`) for atan; quadrant/sign reconstruction with `dPI`, `dPIO2`; explicit auxiliary branch for zero-argument fast handling and NaN filtering.
- **Dependencies:** `sysdep.h`, scalar fallback `atan2@PLT` for flagged lanes.
- **Integration role:** Full-featured IEEE-aware vector `atan2` path, including quadrant corrections and zero semantics.
- **Risks:** Auxiliary mask logic is complex (multiple masks for NaN/zero/quadrant); easy place for sign-of-zero regressions.
- **Study notes:** Distinct from plain `atan` core due to dual-input quadrant management.

## `svml_d_atan24_core-sse.S`
- **Purpose:** SSE wrapper for 4-lane vector `atan2`.
- **Key symbols/config:** `_ZGVdN4vv_atan2_sse_wrapper` macro + shared include.
- **Dependencies:** Shared core.
- **Integration role:** Baseline non-AVX2 variant.
- **Risks:** Link-level only.
- **Study notes:** Wrapper-only file.

## `svml_d_atan24_core.c`
- **Purpose:** IFUNC dispatch for 4-lane `atan2`.
- **Key symbols/config:** `ifunc-mathvec-avx2.h`, redirected `_ZGVdN4vv_atan2`.
- **Dependencies:** IFUNC resolver.
- **Integration role:** Runtime selection between AVX2 and wrapper fallback.
- **Risks:** Low; dispatcher correctness.
- **Study notes:** Same minimal C pattern across vector math families.

## `svml_d_atan24_core_avx2.S`
- **Purpose:** AVX2 4-lane `atan2` kernel.
- **Key symbols/config:** Same piecewise atan polynomial + argument reduction as SSE4 version; vectorized blends (`vblendvpd`) for |y|/|x| cases; auxiliary zero/NaN handling branch; constants table `__svml_datan2_data_internal`.
- **Dependencies:** `sysdep.h`, AVX2/FMA, scalar `atan2@PLT` fallback.
- **Integration role:** Main 4-lane optimized `atan2` implementation.
- **Risks:** Mixed int/fp mask conversions (`vshufps`, `vpcmpgtd`, movemask) are subtle; correctness around signed zero and NaN payload propagation.
- **Study notes:** Good bridge between SSE4 and AVX512 styles.

## `svml_d_atan28_core-avx2.S`
- **Purpose:** AVX2 wrapper for 8-lane `atan2`.
- **Key symbols/config:** Symbol alias `_ZGVeN8vv_atan2_avx2_wrapper`, include generic core.
- **Dependencies:** Shared source include.
- **Integration role:** Alternate path under AVX512-dispatched family.
- **Risks:** Wrapper mismatch risk only.
- **Study notes:** No algorithmic content.

## `svml_d_atan28_core.c`
- **Purpose:** IFUNC dispatcher for 8-lane `atan2`.
- **Key symbols/config:** `ifunc-mathvec-avx512-skx.h`, `_ZGVeN8vv_atan2`.
- **Dependencies:** glibc IFUNC runtime.
- **Integration role:** Chooses AVX-512 SKX implementation when available.
- **Risks:** Feature detection assumptions.
- **Study notes:** Consistent with other `N8` dispatch files.

## `svml_d_atan28_core_avx512.S`
- **Purpose:** AVX-512 8-lane `atan2` kernel.
- **Key symbols/config:** Wide constant tables (`dA*`, masks); AVX-512 mask registers handle comparisons/merges; polynomial in grouped FMA chains; auxiliary zero/NaN branch with mask register logic and scalar `atan2@PLT` fallback.
- **Dependencies:** `sysdep.h`, AVX-512 EVEX ops, scalar libm for special lanes.
- **Integration role:** Top-tier wide-vector `atan2` backend for SKX.
- **Risks:** Very complex mask-state transitions (`%k1..%k6`) and int-lane conversions for path tests; high regression risk in edge cases.
- **Study notes:** Compare against AVX2 version to isolate mask-driven simplifications and new failure modes.

## `svml_d_atan2_core-sse2.S`
- **Purpose:** SSE2 wrapper for 2-lane vector `atan` (single input), not `atan2`.
- **Key symbols/config:** `_ZGVbN2v_atan` alias to `_ZGVbN2v_atan_sse2`, include common core.
- **Dependencies:** Shared core include.
- **Integration role:** Baseline ISA implementation target.
- **Risks:** Naming confusion (`atan2_core` filename but vector symbol is `atan`).
- **Study notes:** Track by symbol, not filename, when mapping functionality.

## `svml_d_atan2_core.c`
- **Purpose:** IFUNC dispatcher for 2-lane vector `atan`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVbN2v_atan`, `ifunc-mathvec-sse4_1.h`.
- **Dependencies:** IFUNC macros and resolver framework.
- **Integration role:** Dispatches to SSE4.1 or fallback.
- **Risks:** Low; dispatch metadata.
- **Study notes:** File naming mirrors Intel SVML naming, which can be counterintuitive.

## `svml_d_atan2_core_sse4.S`
- **Purpose:** SSE4 2-lane `atan` kernel `_ZGVbN2v_atan_sse4`.
- **Key symbols/config:** Table-driven range reduction using `Shifter`, `Tbl_H/Tbl_L`; saturation for very large x (`LargeX`); polynomial coeffs `coeff[6]`; sign restored by XOR with original sign bit.
- **Dependencies:** `sysdep.h`; no scalar special-case loop in this kernel.
- **Integration role:** Fast atan approximation path with lookup+polynomial correction.
- **Risks:** Table index extraction via bit ops (`psllq`, mask `.FLT_11`) must stay in bounds; precision near table boundaries.
- **Study notes:** Much leaner control flow than `atan2` because quadrant logic is absent.

## `svml_d_atan4_core-sse.S`
- **Purpose:** SSE wrapper for 4-lane vector `atan`.
- **Key symbols/config:** `_ZGVdN4v_atan_sse_wrapper` alias + include shared core.
- **Dependencies:** Common core source.
- **Integration role:** Baseline 4-lane variant.
- **Risks:** Link-time symbol alignment only.
- **Study notes:** Thin wrapper pattern repeated across library.

## `svml_d_atan4_core.c`
- **Purpose:** IFUNC dispatcher for 4-lane vector `atan`.
- **Key symbols/config:** `ifunc-mathvec-avx2.h`, redirected symbol `_ZGVdN4v_atan`.
- **Dependencies:** IFUNC runtime support.
- **Integration role:** Chooses AVX2 implementation when available.
- **Risks:** Minimal dispatcher risk.
- **Study notes:** Completes the atan multiarch ladder (`N2` SSE4, `N4` AVX2-dispatched, `N8` AVX512-dispatched in adjacent files).

