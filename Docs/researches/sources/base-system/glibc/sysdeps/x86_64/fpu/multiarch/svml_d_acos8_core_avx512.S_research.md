# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acos8_core_avx512.S

Source group: `group-003236-217d54b0d946`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/Makefile`
- Purpose/role: central build matrix for x86_64 `math`/`mathvec` multiarch objects; key config is per-file ISA flags (`-mavx`, `-mfma`, `-mfma4`, `-msse4.1`) and ISA-gated lists (`libm-sysdep_routines`, `sysdep_calls`); deps are glibc make vars (`have-x86-isa-level`, `have-x86-apx`) and symbol naming rules (`s_` vs `m_`); integration is selecting which variants are built and installable for IFUNC dispatch; risk is silent coverage gaps/misbuilds if lists/flags drift from IFUNC selectors; study note: trace one function end-to-end from list entry -> object -> selector header.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_asin-fma.c`
- Purpose/role: FMA specialization wrapper for `asin/acos` core; key symbols are macro-renamed internal helpers and `SECTION .text.fma`; dep is shared scalar source `dbl-64/e_asin.c`; integration is codegen of `__ieee754_asin_fma`/`__ieee754_acos_fma`; risk is macro mismatch with core helper names; study note: compare macro set against base `e_asin.c` internals.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_asin-fma4.c`
- Purpose/role: FMA4 variant wrapper of `e_asin`; key config is `SECTION .text.fma4` and `_fma4` symbol renames; dep is same scalar core include; integration is optional FMA4 target in IFUNC path; risk is FMA4-only codepath aging on modern CPUs/APX builds; study note: correlate with `ifunc-fma4.h` `#ifndef HAVE_X86_APX`.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_asin.c`
- Purpose/role: IFUNC dispatcher/alias unit for `__ieee754_asin` and `__ieee754_acos`; key symbols are `__redirect_*`, `libc_ifunc_redirected`, `libm_alias_finite`; deps are `ifunc-fma4.h`, ISA-level guards, and shared `dbl-64/e_asin.c`; integration is runtime selection among sse2/fma/fma4; risk is ABI alias correctness across finite/non-finite entrypoints; study note: inspect generated symbol versions and fallback define remapping.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_atan2-avx.c`
- Purpose/role: AVX wrapper for `atan2`; key config maps math helpers (`__add`, `__mul`, etc.) to `_avx`; dep is `dbl-64/e_atan2.c`; integration is AVX candidate in IFUNC tree; risk is helper macro drift; study note: verify helper list matches upstream core expectations.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_atan2-fma.c`
- Purpose/role: FMA wrapper for `atan2`; key symbol additions include `__mpatan2_fma`; dep is same core include; integration is preferred when AVX2+FMA is usable; risk is inconsistent helper specialization between AVX/FMA versions; study note: compare codegen and call graph against AVX.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_atan2-fma4.c`
- Purpose/role: FMA4 wrapper for `atan2`; key config renames helpers to `_fma4`; dep is `dbl-64/e_atan2.c`; integration is legacy optimization path; risk is low test coverage on FMA4 CPUs; study note: ensure selector order prevents unreachable dead path assumptions.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_atan2.c`
- Purpose/role: IFUNC redirector for `__ieee754_atan2`; key symbol is `ifunc-avx-fma4.h` selector usage and finite aliasing; deps are ISA-level guard + shared scalar core include; integration is runtime choice sse2/avx/fma/fma4; risk is alias/redirect mismatch with exported `atan2`; study note: validate selector contract with objects built in Makefile.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_atanh-fma.c`
- Purpose/role: FMA wrapper for `atanh` binding `__log1p` helper to FMA variant; key config `SECTION .text.fma`; dep is `dbl-64/e_atanh.c`; integration is FMA fast path; risk is helper coupling to `log1p` implementation details; study note: inspect numerical edge behavior near |x|≈1.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_atanh.c`
- Purpose/role: IFUNC+alias layer for `atanh`; key symbols are redirect, selector from `ifunc-fma.h`, finite alias; deps include shared core and ISA guards; integration is sse2/fma runtime dispatch; risk is recent file (2025+) may have evolving ABI/versioning assumptions; study note: compare aliasing style with older math funcs.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_cosh-fma.c`
- Purpose/role: FMA wrapper for `cosh`; key config renames `__cosh` and sets `.text.fma`; dep is `dbl-64/e_cosh.c`; integration is optimized backend for IFUNC in `e_cosh.c`; risk is macro-only wrapper hides semantic changes in included core; study note: diff symbol map against non-FMA build.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_cosh.c`
- Purpose/role: dispatch/alias/versioning unit for `cosh` and `__ieee754_cosh`; key symbols include `versioned_symbol(GLIBC_2_44)` under `LIBM_SVID_COMPAT`; deps are `ifunc-fma.h`, alias headers, SVID compat macros; integration is runtime FMA selection with ABI-export management; risk is complex alias matrix can regress symbol version behavior; study note: audit both `LIBM_SVID_COMPAT` branches.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_exp-avx.c`
- Purpose/role: AVX wrapper for `__ieee754_exp`; key config uses `SECTION .text.avx`; dep is `dbl-64/e_exp.c`; integration is AVX candidate in exp IFUNC selection; risk is wrapper assumes core macro name `__exp`; study note: confirm no hidden math macro collisions.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_exp-fma.c`
- Purpose/role: FMA wrapper for `exp`; key config maps `__exp` to `_fma`; dep is shared exp core; integration is preferred AVX2+FMA path; risk is ISA flag mismatch if Makefile changes; study note: ensure this unit always built with `-mfma -mavx2`.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_exp-fma4.c`
- Purpose/role: FMA4 wrapper for exp core; key config uses `.text.fma4`; dep is same core; integration is optional legacy path; risk is stale optimization and limited testing; study note: inspect if still reachable when APX enabled.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_exp.c`
- Purpose/role: IFUNC redirect for `__ieee754_exp`; key symbols include `ifunc-avx-fma4.h` and `libm_alias_finite`; deps are ISA-level gating and scalar core include; integration is runtime exp backend choice; risk is finite aliasing correctness with exceptions/subnormals; study note: verify fallback define `__exp_sse2` path.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_exp2f-fma.c`
- Purpose/role: float FMA wrapper for `exp2f`; key symbol `__exp2f_fma`; dep is `flt-32/e_exp2f.c`; integration is FMA backend; risk is no explicit `SECTION`, relying on build flags only; study note: inspect text placement consistency vs other wrappers.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_exp2f.c`
- Purpose/role: IFUNC + alias/version wrapper for `exp2f`; key symbols include `versioned_symbol(...GLIBC_2_27)`, strong alias to ieee variant; deps are `ifunc-fma.h`, float alias headers, shared core; integration ensures runtime dispatch and exported `exp2f/exp2`; risk is dual symbol handling (`__exp2f`/`__exp2`) confusion; study note: trace symbol table in shared vs static builds.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_expf-fma.c`
- Purpose/role: float FMA wrapper for `expf`; key symbol `__expf_fma`; dep is `flt-32/e_expf.c`; integration is FMA backend object; risk is wrapper minimalism can hide required prototype nuances; study note: compare with `e_expf.c` hidden-version handling.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_expf.c`
- Purpose/role: IFUNC redirect/version unit for `expf`; key config includes hidden alias `__GI___expf`, GLIBC_2_27 versioning, finite alias; deps are `ifunc-fma.h`, float alias headers, core include; integration is ABI-safe runtime dispatch; risk is hidden symbol contracts in shared builds; study note: validate `__hidden_ver1` semantics in relocatable builds.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_log-avx.c`
- Purpose/role: AVX wrapper for `log`; key symbol `__ieee754_log_avx`; dep is `dbl-64/e_log.c`; integration is IFUNC candidate; risk is macro aliasing collisions with `<math.h>` names; study note: inspect generated symbol names.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_log-fma.c`
- Purpose/role: FMA wrapper for `log`; key `.text.fma` placement; dep is shared log core; integration is AVX2+FMA path; risk is numerical drift across variants; study note: compare ulp behavior with AVX/SSE2 on edge cases.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_log-fma4.c`
- Purpose/role: FMA4 wrapper for log core; key `_fma4` renaming and section tagging; deps/core same as others; integration is legacy path; risk is under-tested selector branch; study note: verify compile guards with `HAVE_X86_APX`.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_log.c`
- Purpose/role: IFUNC dispatch and finite aliasing for `__ieee754_log`; key `ifunc-avx-fma4.h` usage; deps are ISA guard + shared core; integration provides runtime backend resolution; risk is incorrect fallback alias to `__ieee754_log_sse2`; study note: inspect resolver in disassembly.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_log2-fma.c`
- Purpose/role: FMA wrapper for `log2`; key symbol `__log2_fma`; dep `dbl-64/e_log2.c`; integration is fast variant in `ifunc-fma.h` tree; risk is section/flag consistency with Makefile; study note: ensure it is built with AVX2+FMA flags.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_log2.c`
- Purpose/role: IFUNC+versioning layer for `log2`; key symbols include hidden alias and GLIBC_2_29 export; deps are `ifunc-fma.h`, alias headers, core include; integration is runtime dispatch and ABI exposure for `log2`; risk is symbol alias mix (`__log2` vs `__ieee754_log2`) complexity; study note: test shared/static symbol equivalence.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_log2f-fma.c`
- Purpose/role: float FMA wrapper for `log2f`; key symbol `__log2f_fma`; dep `flt-32/e_log2f.c`; integration is FMA backend; risk is no explicit section separation; study note: rely on object name + flags for placement.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_log2f.c`
- Purpose/role: IFUNC/version/alias unit for `log2f`; key GLIBC_2_27 symboling and `__hidden_ver1`; deps are `ifunc-fma.h`, float alias macros, shared core; integration maps public `log2f/log2` with runtime backend; risk is alias naming subtlety (`libm_alias_float_other (__log2, log2)`); study note: inspect exported aliases carefully.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_logf-fma.c`
- Purpose/role: float FMA wrapper for `logf`; key symbol `__logf_fma`; dep is `flt-32/e_logf.c`; integration is high-performance variant; risk is wrapper-only changes can mask missing compatibility glue; study note: pair review with `e_logf.c`.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_logf.c`
- Purpose/role: IFUNC + hidden/version alias layer for `logf`; key symbols mirror expf/log2f patterns; deps include `ifunc-fma.h` and float alias headers; integration handles runtime dispatch and exported ABI; risk is duplicated alias patterns easy to mis-edit; study note: consider templating consistency checks across float wrappers.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_pow-fma.c`
- Purpose/role: FMA wrapper for `pow`; key symbol `__ieee754_pow_fma` and `.text.fma`; dep is `dbl-64/e_pow.c`; integration is fast pow backend; risk is pow’s sensitive corner-case behavior across variants; study note: keep exhaustive tests for sign/NaN/integer exponent cases.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_pow-fma4.c`
- Purpose/role: FMA4 wrapper for pow core; key `_fma4` symbol mapping; dep is shared core include; integration is legacy dispatch target; risk is drift due low usage; study note: review with selector guard.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_pow.c`
- Purpose/role: IFUNC dispatch/finite alias for `__ieee754_pow`; key config uses `ifunc-fma4.h`; deps are ISA guard, `<math.h>`, shared core; integration is runtime pow backend resolution; risk is ABI/finite alias mismatch on exceptions; study note: validate fallback `__ieee754_pow_sse2`.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_powf-fma.c`
- Purpose/role: float FMA wrapper for `powf`; key symbol `__powf_fma`; dep `flt-32/e_powf.c`; integration is optimized variant in IFUNC path; risk is float precision sensitivity; study note: cross-check ulp budgets vs scalar.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_powf.c`
- Purpose/role: IFUNC, redirect, hidden/version aliases for `powf`; key config rewires `powf` macro before including `<math.h>` and exports GLIBC_2_27; deps are `ifunc-fma.h`, float alias macros, shared core; integration is ABI-safe runtime dispatch; risk is macro redirection complexity around SIMD declarations; study note: trace preprocessing output when debugging.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_sinh-fma.c`
- Purpose/role: FMA wrapper for `sinh`; key symbol `__sinh_fma`; dep `dbl-64/e_sinh.c`; integration is optimized backend selected via IFUNC; risk is hidden behavior coupling with alias logic in dispatcher; study note: inspect `sinh`/`__ieee754_sinh` mapping.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/e_sinh.c`
- Purpose/role: IFUNC + alias/version dispatcher for `sinh`; key symbols include `versioned_symbol(GLIBC_2_44)` under SVID compat and finite alias; deps `ifunc-fma.h`, alias headers, shared core; integration provides runtime backend and exported API; risk is branchy alias logic similar to `e_cosh.c`; study note: verify both compatibility modes.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/ifunc-avx-fma4.h`
- Purpose/role: generic resolver template for functions with sse2/avx/fma/fma4 variants; key symbols `OPTIMIZE(...)`, `IFUNC_SELECTOR`, APX guard disabling FMA4 path; deps `init-arch.h` CPU feature helpers; integration reused by many scalar math dispatchers; risk is selector precedence bugs affecting performance/correctness; study note: this is a high-leverage file for policy understanding.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/ifunc-fma.h`
- Purpose/role: resolver template for sse2 vs fma variants; key condition is `FMA && AVX2`; deps `init-arch.h`; integration used by newer functions that dropped AVX/FMA4 middle paths; risk is over-conservative gating (requires AVX2 for FMA path); study note: compare rationale with older selector headers.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/ifunc-fma4.h`
- Purpose/role: resolver template for sse2/fma/fma4 (no AVX-only branch); key APX guard excludes FMA4 when `HAVE_X86_APX`; deps CPU feature framework; integration supports functions with only FMA/FMA4 specialization; risk is legacy FMA4 maintenance burden; study note: compare with `ifunc-avx-fma4.h` to understand when AVX fallback is needed.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/ifunc-mathvec-avx2.h`
- Purpose/role: vector-math IFUNC selector for SSE wrapper vs AVX2 implementation; key symbols are mangled `PASTER2`, `OPTIMIZE(sse_wrapper|avx2)`; deps CPU feature API; integration used by `_ZGVd...` vector functions; risk is name-mangling macro misuse; study note: track how wrappers bridge calling convention differences.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/ifunc-mathvec-avx512-skx.h`
- Purpose/role: vector selector preferring SKX AVX-512DQ unless `MathVec_Prefer_No_AVX512`; deps `CPU_FEATURES_ARCH_P`; integration for 8-lane vector math IFUNCs; risk is microarchitecture preference mis-tuning; study note: understand arch policy flags vs raw ISA checks.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/ifunc-mathvec-avx512.h`
- Purpose/role: broader AVX512 selector choosing `skx`(DQ) then `knl`(F), else AVX2 wrapper; deps same CPU feature framework; integration for functions with both KNL/SKX tuned kernels; risk is wrong branch on mixed-feature CPUs; study note: compare with skx-only variant for policy evolution.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/ifunc-mathvec-sse4_1.h`
- Purpose/role: vector selector for SSE2 vs SSE4 kernels; key symbols `OPTIMIZE(sse2|sse4)`; deps CPU feature API; integration for 2-lane vector kernels; risk is assuming SSE4.1 availability when minimum ISA changes; study note: map to `_ZGVbN2...` wrappers.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/ifunc-sse4_1-avx.h`
- Purpose/role: scalar selector among sse2/sse4.1/avx for low-level helpers (`modf*`); key config special-cases `MINIMUM_X86_ISA_LEVEL == SSE4_1`; deps CPU feature API; integration bridges old baseline builds and AVX-capable runtime; risk is baseline-dependent control flow complexity; study note: verify compile-time + runtime path interplay.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/ifunc-sse4_1.h`
- Purpose/role: scalar selector for C fallback vs SSE4.1 implementation; key symbols `OPTIMIZE(c|sse41)`; deps CPU feature framework; integration used by ceil/floor/rint/trunc/roundeven families; risk is incorrectly choosing `c` when minimum ISA already SSE4.1; study note: pair with corresponding `.S` files.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_atan-avx.c`
- Purpose/role: AVX wrapper for atan core helper set; key renames math-polynomial helpers; dep `dbl-64/s_atan.c`; integration is AVX branch in IFUNC; risk is helper macro mismatch; study note: inspect generated symbols for `_avx` helpers.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_atan-fma.c`
- Purpose/role: FMA wrapper for atan including `__mpatan_fma`; dep shared core include; integration preferred on AVX2+FMA; risk is stale helper naming; study note: compare with FMA4 variant.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_atan-fma4.c`
- Purpose/role: FMA4 atan wrapper; key `_fma4` helper mapping and section tag; dep `dbl-64/s_atan.c`; integration legacy dispatch path; risk low practical runtime coverage; study note: validate build guarded by `have-x86-apx`.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_atan.c`
- Purpose/role: IFUNC/alias dispatcher for public `atan`; key selector `ifunc-avx-fma4.h`; deps alias headers and scalar core include; integration runtime selection among sse2/avx/fma/fma4; risk is alias export correctness; study note: use as canonical pattern for single-function dispatchers.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_ceil-avx.S`
- Purpose/role: AVX scalar `ceil` using `vroundsd $10`; key symbol `ENTRY(__ceil)` + libm alias; deps sysdep macros and alias header; integration AVX routine used when ISA level >=3 in Makefile; risk is rounding immediate mis-specification; study note: confirm immediate mapping to round-toward-+inf.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_ceil-c.c`
- Purpose/role: C fallback wrapper mapping `__ceil_c` to generic core; dep `dbl-64/s_ceil.c`; integration baseline fallback selected by IFUNC when SSE4.1 unavailable; risk minimal but slower; study note: useful reference behavior for differential testing.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_ceil-sse4_1.S`
- Purpose/role: SSE4.1 `ceil` implementation via `roundsd $10`; key config conditionally aliases to `__ceil` at SSE4.1 minimum; deps ISA-level header and alias macros; integration provides mid-tier backend; risk is dual section behavior (`.text` vs `.text.sse4.1`) confusion; study note: inspect link section placement rules.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_ceil.c`
- Purpose/role: IFUNC dispatcher for `ceil`; key redirect macros around `<math.h>` and selector `ifunc-sse4_1.h`; deps alias headers; integration chooses C vs SSE4.1 backend where needed; risk macro redirect fragility; study note: mirror pattern used by floor/rint/trunc families.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_ceilf-avx.S`
- Purpose/role: AVX `ceilf` via `vroundss $10`; key alias `libm_alias_float`; deps sysdep/alias headers; integration AVX float rounding backend; risk immediate constant misuse; study note: compare with double version for consistency.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_ceilf-c.c`
- Purpose/role: C fallback wrapper defining `__ceilf_c`; dep `flt-32/s_ceilf.c`; integration baseline fallback path; risk low; study note: baseline oracle for tests.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_ceilf-sse4_1.S`
- Purpose/role: SSE4.1 `ceilf` via `roundss $10`; key conditional alias behavior mirrors double variant; deps ISA and alias headers; integration mid-tier path; risk section/alias duality; study note: ensure emitted symbol names match IFUNC expectations.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_ceilf.c`
- Purpose/role: IFUNC dispatcher for `ceilf`; key redirect macros and `ifunc-sse4_1.h`; deps float alias headers; integration C/SSE4.1 selection for old baselines; risk macro collision with builtins; study note: compare `NO_MATH_REDIRECT` usage across files.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_cosf-fma.c`
- Purpose/role: FMA wrapper for `cosf` core using `COSF` macro; dep `flt-32/s_cosf.c`; integration with `s_cosf.c` IFUNC dispatcher; risk simplistic wrapper depends heavily on core macro contract; study note: verify macro name (`COSF`) conventions.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_cosf-sse2.c`
- Purpose/role: SSE2 wrapper for `cosf`; key symbol `__cosf_sse2`; dep `flt-32/s_cosf.c`; integration fallback backend for IFUNC; risk none beyond macro contract; study note: check whether SSE2 and FMA share identical edge-case tables.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_cosf.c`
- Purpose/role: IFUNC dispatcher for `cosf`; key symbols `__redirect_cosf`, selector `ifunc-fma.h`, alias to public `cos`; deps ISA-level guard and float aliases; integration runtime sse2/fma choice, or direct include when minimum ISA high; risk alias naming (`__cos` vs `cosf`) can be confusing; study note: inspect resolved symbol names in libm.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_exp10m1f-fma.c`
- Purpose/role: FMA wrapper for `exp10m1f`; key `SECTION .text.fma`; dep `flt-32/s_exp10m1f.c`; integration optimized backend in IFUNC path; risk function is newer and less battle-tested; study note: test near zero cancellation behavior.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_exp10m1f.c`
- Purpose/role: IFUNC dispatcher for `exp10m1f`; key `ifunc-fma.h` and float alias to `exp10m1`; deps math/alias headers and core include; integration runtime backend selection; risk naming divergence (`exp10m1f` internal vs `exp10m1` alias); study note: verify exported symbols in ABI map.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_exp2m1f-fma.c`
- Purpose/role: FMA wrapper for `exp2m1f`; key symbol/section macros; dep `flt-32/s_exp2m1f.c`; integration FMA fast path; risk table/polynomial sensitivity; study note: compare against expm1f-style error handling.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_exp2m1f.c`
- Purpose/role: IFUNC dispatcher for `exp2m1f`; key selector `ifunc-fma.h` and alias exports; deps math + alias headers and core include; integration runtime selection with baseline fallback; risk new API edge-case behavior not widely exercised; study note: target domain extremes and subnormals in tests.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_expm1-fma.c`
- Purpose/role: FMA wrapper for `expm1` with explicit long-double prototype guards; key symbol `__expm1_fma`; dep `dbl-64/s_expm1.c`; integration optimized path with compatibility for expanded macro names; risk macro substitution can break prototypes; study note: this file documents that hazard directly.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_expm1.c`
- Purpose/role: IFUNC dispatcher for `expm1`; key alias to public symbol and post-dispatch macro redefine to `__expm1_sse2`; deps `ifunc-fma.h` and core include; integration runtime sse2/fma path; risk macro-expanded prototypes for `__expm1l/__expm1f128`; study note: preserve prototype ordering in edits.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_floor-avx.S`
- Purpose/role: AVX `floor` via `vroundsd $9`; key alias macro export; deps sysdep/libm headers; integration ISA-3 backend; risk rounding immediate misuse; study note: map immediate `$9` to floor semantic.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_floor-c.c`
- Purpose/role: C fallback wrapper for `floor`; key undef/redefine to `__floor_c`; dep generic `dbl-64/s_floor.c`; integration baseline path; risk low; study note: compare behavior for NaN/sign-zero with SIMD versions.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_floor-sse4_1.S`
- Purpose/role: SSE4.1 floor implementation using `roundsd $9`; key conditional alias/section logic; deps ISA-level and alias headers; integration mid-tier backend; risk section confusion across minimum ISA settings; study note: verify symbol naming `__floor_sse41`.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_floor.c`
- Purpose/role: IFUNC dispatcher for floor; key redirect macros and `ifunc-sse4_1.h`; deps libm alias + math redirect guards; integration chooses C vs SSE4.1 when baseline low; risk preprocessing complexity; study note: same template as ceil/trunc/rint.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_floorf-avx.S`
- Purpose/role: AVX `floorf` via `vroundss $9`; deps sysdep/float alias; integration fast float floor path; risk instruction immediate correctness; study note: keep in sync with double variant semantics.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_floorf-c.c`
- Purpose/role: C fallback wrapper for `floorf`; dep `flt-32/s_floorf.c`; integration baseline path; risk low; study note: baseline comparator for SIMD tests.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_floorf-sse4_1.S`
- Purpose/role: SSE4.1 `floorf` kernel via `roundss $9`; key conditional alias logic; deps ISA/alias headers; integration fallback-mid path; risk symbol/section mismatch; study note: verify with IFUNC expected names.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_floorf.c`
- Purpose/role: IFUNC dispatcher for `floorf`; key redirect macros and `ifunc-sse4_1.h`; deps float alias headers; integration chooses C vs SSE4.1; risk builtin redirect fragility; study note: check compiled preprocessed output when debugging.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_fma.c`
- Purpose/role: explicit multi-ISA implementation of `fma` with inline asm for FMA3/FMA4 and IFUNC dispatch to SSE2 fallback; key symbols `__fma_fma3`, `__fma_fma4`, `libm_ifunc`; deps `init-arch.h`, alias headers, included scalar fallback; integration bypasses generic wrapper pattern because operation is one instruction; risk inline asm constraints/exception semantics; study note: confirm exact fused semantics and fallback consistency.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_fmaf.c`
- Purpose/role: float version of explicit FMA IFUNC implementation (`fmaf`); key asm ops `vfmadd213ss`/`vfmaddss`; deps CPU feature macros + float alias header + scalar include; integration mirrors double path; risk typo in alias macro target names can hide export issues; study note: compare alias line with `s_fma.c` for correctness.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_log1p-fma.c`
- Purpose/role: FMA wrapper for `log1p`; key symbol `__log1p_fma` and section attribute; dep `dbl-64/s_log1p.c`; integration FMA backend selected by IFUNC; risk cancellation-sensitive algorithm across variants; study note: emphasize near-zero tests.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_log1p.c`
- Purpose/role: IFUNC dispatcher for `log1p`; key redirect + selector from `ifunc-fma.h`; deps alias headers and scalar core include; integration runtime sse2/fma selection; risk missing public alias macro in this file means aliasing handled in included core; study note: check where final `log1p` export happens.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_modf-avx.c`
- Purpose/role: AVX wrapper for `modf` core with `TRUNC __trunc`; dep `dbl-64/s_modf.c`; integration AVX candidate for ifunc-sse4_1-avx dispatcher; risk builtin folding prevented via Makefile flags—critical for correctness; study note: verify compile flags `-fno-builtin-modf*`.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_modf-sse4_1.c`
- Purpose/role: SSE4.1 wrapper for modf core; key symbol `__modf_sse41`; dep generic core include; integration mid-tier path between sse2 and avx; risk same builtin-folding hazards; study note: confirm flags for this object include no-builtin guards.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_modf.c`
- Purpose/role: IFUNC dispatcher + fallback integration for `modf`; key selector `ifunc-sse4_1-avx.h`, conditional fallback define to sse41/sse2, then includes shared core with `trunc` binding; deps math private internals and redirect macros; integration is more complex than other rounding funcs due extra AVX path; risk macro/order errors can affect both resolver and final core compile; study note: this is a priority file for careful preprocessing review.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_modff-avx.c`
- Purpose/role: AVX wrapper for `modff` with `TRUNCF __truncf`; dep `flt-32/s_modff.c`; integration AVX float modf path; risk builtin substitution unless disabled by CFLAGS; study note: confirm no-builtin flags from Makefile.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_modff-sse4_1.c`
- Purpose/role: SSE4.1 wrapper for `modff`; key symbol `__modff_sse41`; dep float core include; integration mid-tier backend; risk naming confusion with `modf` aliases; study note: check symbol exports for float vs double consistently.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_modff.c`
- Purpose/role: IFUNC dispatcher for `modff` with AVX/SSE4.1/SSE2 logic and fallback include; key selector `ifunc-sse4_1-avx.h` and macro redirection around `<math.h>`; deps math private + float alias macros; integration float analog of `s_modf.c`; risk alias line `libm_alias_float (__modf, modf)` is subtle and easy to misread; study note: audit alias targets carefully.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_nearbyint-avx.S`
- Purpose/role: AVX `nearbyint` via `vroundsd $0xc`; deps sysdep + alias headers; integration high-ISA rounding backend; risk immediate encoding semantics; study note: `$0xc` means current rounding mode without exceptions.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_nearbyint-c.c`
- Purpose/role: C fallback wrapper `__nearbyint_c`; dep generic core; integration baseline path; risk low; study note: used for compatibility when SSE4.1 absent.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_nearbyint-sse4_1.S`
- Purpose/role: SSE4.1 `nearbyint` kernel (`roundsd $0xc`); key conditional alias logic; deps ISA headers; integration mid-tier backend; risk section split errors; study note: ensure ifunc resolver references `__nearbyint_sse41`.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_nearbyint.c`
- Purpose/role: IFUNC dispatcher for nearbyint; key redirects + `ifunc-sse4_1.h`; deps alias headers; integration runtime C/SSE4.1 choice; risk redirect macro misuse around `<math.h>`; study note: compare with rint/roundeven patterns.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_nearbyintf-avx.S`
- Purpose/role: AVX `nearbyintf` (`vroundss $0xc`); integration fast float backend; deps alias headers; risk typo in comment (“implmentation”) harmless but indicates less polish; study note: semantics should match double variant.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_nearbyintf-c.c`
- Purpose/role: C fallback wrapper for `nearbyintf`; dep `flt-32/s_nearbyintf.c`; integration baseline path; risk low; study note: reference path for correctness checks.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_nearbyintf-sse4_1.S`
- Purpose/role: SSE4.1 `nearbyintf` via `roundss $0xc`; deps ISA/alias headers; integration mid-tier float backend; risk alias name mismatches; study note: verify exported symbol in minimum-ISA build.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_nearbyintf.c`
- Purpose/role: IFUNC dispatcher for `nearbyintf`; key redirect + selector; deps float alias + math headers; integration float runtime dispatch; risk repetitive template copy mistakes; study note: compare alias line to neighbor files for consistency.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_rint-avx.S`
- Purpose/role: AVX `rint` (`vroundsd $4`); deps sysdep/alias; integration AVX rounding backend; risk immediate mode correctness; study note: `$4` = current rounding mode with inexact signaling behavior of rint.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_rint-c.c`
- Purpose/role: C fallback wrapper `__rint_c`; dep generic core; integration baseline path; risk low; study note: compare exception behavior with SIMD paths.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_rint-sse4_1.S`
- Purpose/role: SSE4.1 `rint` (`roundsd $4`); deps ISA/alias headers; integration mid-tier backend; risk section alias path divergence; study note: ensure same semantics as AVX variant.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_rint.c`
- Purpose/role: IFUNC dispatcher for rint; key redirects and `ifunc-sse4_1.h`; deps alias headers; integration C/SSE4.1 runtime choice; risk macro redirect complexity; study note: parallel with nearbyint but different exception semantics.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_rintf-avx.S`
- Purpose/role: AVX `rintf` (`vroundss $4`); integration float AVX backend; deps alias headers; risk immediate semantics; study note: test signaling behavior consistency.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_rintf-c.c`
- Purpose/role: C fallback wrapper `__rintf_c`; dep float core; integration baseline path; risk low; study note: baseline for exception tests.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_rintf-sse4_1.S`
- Purpose/role: SSE4.1 `rintf` via `roundss $4`; integration mid-tier float backend; deps ISA/alias; risk alias macro consistency; study note: compare with nearbyintf/truncf immediate values.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_rintf.c`
- Purpose/role: IFUNC dispatcher for `rintf`; key selector `ifunc-sse4_1.h`; deps float aliases and math redirects; integration runtime path for low baselines; risk template copy/paste mistakes; study note: validate public alias targets.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_roundeven-avx.S`
- Purpose/role: AVX `roundeven` via `vroundsd $8`; deps sysdep/alias; integration AVX backend for IEEE ties-to-even rounding function; risk immediate misuse; study note: this maps explicitly to round-to-nearest-even.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_roundeven-c.c`
- Purpose/role: C fallback wrapper `__roundeven_c`; dep generic core; integration baseline path; risk low; study note: use as behavior oracle.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_roundeven-sse4_1.S`
- Purpose/role: SSE4.1 `roundeven` kernel (`roundsd $8`); deps ISA/alias headers; integration mid-tier backend; risk section handling across ISA minima; study note: verify IFUNC selects this when SSE4.1 available.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_roundeven.c`
- Purpose/role: IFUNC dispatcher for roundeven; key redirects and `ifunc-sse4_1.h`; deps alias headers; integration C/SSE4.1 selection; risk newer API may have less external test coverage; study note: focus on tie cases and signed zero.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_roundevenf-avx.S`
- Purpose/role: AVX `roundevenf` via `vroundss $8`; integration float high-ISA backend; deps alias headers; risk immediate confusion; study note: keep parity with double implementation.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_roundevenf-c.c`
- Purpose/role: C fallback wrapper for `roundevenf`; dep float core include; integration baseline path; risk low; study note: reference for tie-even correctness.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_roundevenf-sse4_1.S`
- Purpose/role: SSE4.1 `roundevenf` (`roundss $8`); deps ISA + alias headers; integration mid-tier float backend; risk alias mismatch; study note: verify symbol naming `__roundevenf_sse41`.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_roundevenf.c`
- Purpose/role: IFUNC dispatcher for `roundevenf`; key selectors and redirect macros; deps float alias headers; integration runtime path when baseline < SSE4.1; risk repetitive boilerplate fragility; study note: compare with `s_roundeven.c` for consistency.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_sin-avx.c`
- Purpose/role: AVX wrapper for combined sin/cos core; key symbols `__sin_avx`, `__cos_avx`; dep `dbl-64/s_sin.c`; integration AVX backend for both functions; risk shared core means bug impacts two APIs; study note: inspect joint range-reduction helpers.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_sin-fma.c`
- Purpose/role: FMA wrapper for sin/cos with many helper remaps (`__mpsin*`, `__mpcos*`); dep shared core include; integration preferred backend on AVX2+FMA; risk helper macro set is large and brittle; study note: verify every helper has matching symbol in core.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_sin-fma4.c`
- Purpose/role: FMA4 wrapper analog for sin/cos; key `.text.fma4` section and helper remaps; dep core include; integration legacy dispatch path; risk low runtime coverage; study note: compare helper completeness with FMA variant.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_sin.c`
- Purpose/role: IFUNC dispatcher for `sin` and `cos`; key uses `ifunc-avx-fma4.h` twice with different `SYMBOL_NAME`; deps alias headers + shared core include; integration resolves both APIs to matched backend; risk dual-dispatch code can diverge if edited inconsistently; study note: ensure both selectors share policy.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_sincos-avx.c`
- Purpose/role: AVX wrapper for `sincos`; key symbol `__sincos_avx`; dep `dbl-64/s_sincos.c`; integration AVX backend for paired output function; risk ABI on pointer outputs if calling convention assumptions change; study note: verify vectorized/paired API semantics.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_sincos-fma.c`
- Purpose/role: FMA wrapper for `sincos`; key `.text.fma` placement; dep shared core include; integration high-performance backend; risk dependent on shared sin/cos helper accuracy; study note: compare with separate sin/cos paths for consistency.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_sincos-fma4.c`
- Purpose/role: FMA4 wrapper for sincos; dep `dbl-64/s_sincos.c`; integration optional legacy backend; risk reduced test exposure; study note: ensure selector header still references this symbol.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_sincos.c`
- Purpose/role: IFUNC dispatcher/alias for `sincos`; key selector `ifunc-fma4.h` (sse2/fma/fma4 only); deps math/alias headers and core include; integration runtime backend selection for paired trig API; risk lacking AVX-only branch may affect mid-tier CPUs; study note: intentional policy difference vs sin/cos file.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_sincosf-fma.c`
- Purpose/role: float FMA wrapper for `sincosf` using `SINCOSF` macro; dep `flt-32/s_sincosf.c`; integration optimized float paired trig backend; risk macro contract fragility; study note: verify core macro name expectations.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_sincosf-sse2.c`
- Purpose/role: float SSE2 wrapper for `sincosf`; dep shared float core; integration fallback backend; risk low; study note: compare with fma variant output consistency.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_sincosf.c`
- Purpose/role: IFUNC dispatcher for `sincosf`; key selector `ifunc-fma.h` and float aliasing to `sincos`; deps ISA guard + alias headers; integration runtime sse2/fma choice or direct include at high baseline; risk alias name (`__sincos`) cross-type confusion; study note: inspect symbol map for float/double pair variants.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_sinf-fma.c`
- Purpose/role: float FMA wrapper for `sinf`; key `SINF` macro; dep `flt-32/s_sinf.c`; integration FMA backend object; risk minimal wrapper dependency; study note: validate macro naming parity with cosf/sincosf wrappers.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_sinf-sse2.c`
- Purpose/role: float SSE2 wrapper for `sinf`; dep shared core; integration baseline backend for IFUNC; risk low; study note: compare codegen/accuracy with FMA.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_sinf.c`
- Purpose/role: IFUNC dispatcher for `sinf`; key selector `ifunc-fma.h` and alias export to `sin`; deps float alias headers; integration runtime path or direct include when baseline high; risk same alias naming ambiguity as cosf; study note: verify exported public symbol mapping.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_tan-avx.c`
- Purpose/role: AVX wrapper for tan core and helper mappings; dep `dbl-64/s_tan.c`; integration AVX backend; risk helper macro completeness; study note: inspect range reduction helper bindings.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_tan-fma.c`
- Purpose/role: FMA wrapper for tan with `__mpranred`/`__mptan` remaps; dep shared core include; integration preferred backend on AVX2+FMA; risk helper inconsistencies across variants; study note: compare with AVX/FMA4 wrappers.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_tan-fma4.c`
- Purpose/role: FMA4 wrapper for tan core; key `.text.fma4` and helper renames; integration legacy path; risk low runtime coverage; study note: ensure Makefile still compiles when APX disabled.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_tan.c`
- Purpose/role: IFUNC/alias dispatcher for tan; key selector `ifunc-avx-fma4.h`; deps alias headers and scalar core include; integration runtime selection across sse2/avx/fma/fma4; risk function shares helper infrastructure with sin/atan families; study note: check policy consistency across trig dispatchers.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_tanh-fma.c`
- Purpose/role: FMA wrapper for tanh with `__expm1_fma` dependency and prototype guards; dep `dbl-64/s_tanh.c`; integration optimized backend; risk macro expansion of `__expm1` affecting prototypes; study note: mirrors pattern in `s_expm1-fma.c`.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_tanh.c`
- Purpose/role: IFUNC dispatcher for tanh with unusual alias suppression (`#undef libm_alias_double`); key redirect call uses `tanh` symbol; deps `ifunc-fma.h` and shared core include; integration runtime path while preventing duplicate aliasing from included core; risk this customization is nonstandard and easy to break; study note: treat as special-case file during refactors.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_trunc-avx.S`
- Purpose/role: AVX `trunc` kernel (`vroundsd $11`); deps sysdep + alias headers; integration high-ISA backend; risk immediate mapping errors; study note: `$11` corresponds to toward-zero mode.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_trunc-c.c`
- Purpose/role: C fallback wrapper for trunc; dep `dbl-64/s_trunc.c`; integration baseline path; risk low; study note: use as correctness baseline.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_trunc-sse4_1.S`
- Purpose/role: SSE4.1 trunc kernel (`roundsd $11`); key conditional alias behavior; deps ISA/alias headers; integration mid-tier backend; risk symbol/section mismatch; study note: ensure IFUNC points to `__trunc_sse41`.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_trunc.c`
- Purpose/role: IFUNC dispatcher for trunc; key redirect + `ifunc-sse4_1.h`; deps alias headers; integration chooses C/SSE4.1 on low baselines; risk preprocessor complexity; study note: template shared with ceil/floor/rint.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_truncf-avx.S`
- Purpose/role: AVX `truncf` (`vroundss $11`); integration float high-ISA backend; deps alias headers; risk immediate semantics; study note: maintain parity with double trunc.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_truncf-c.c`
- Purpose/role: C fallback wrapper `__truncf_c`; dep `flt-32/s_truncf.c`; integration baseline path; risk low; study note: baseline comparator.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_truncf-sse4_1.S`
- Purpose/role: SSE4.1 truncf kernel (`roundss $11`); deps ISA/alias headers; integration mid-tier float backend; risk section handling; study note: check alias emission in minimum SSE4.1 builds.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/s_truncf.c`
- Purpose/role: IFUNC dispatcher for truncf; key redirects and selector header; deps float alias headers; integration runtime C/SSE4.1 path; risk template copy errors; study note: confirm symbol mapping to public `truncf`.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acos2_core-sse2.S`
- Purpose/role: symbol-rename wrapper exporting SSE2 2-lane vector acos by including shared SVML assembly; key symbol `_ZGVbN2v_acos_sse2`; dep `../svml_d_acos2_core.S`; integration baseline vector backend for IFUNC; risk relies on included core contract; study note: wrapper pattern repeats across SVML files.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acos2_core.c`
- Purpose/role: IFUNC dispatch unit for 2-lane vector acos; key `SYMBOL_NAME _ZGVbN2v_acos` with `ifunc-mathvec-sse4_1.h`; deps hidden symbol macros for shared builds; integration runtime SSE2 vs SSE4 dispatch; risk mangled symbol/redirect mismatch; study note: verify exported vector ABI names.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acos2_core_sse4.S`
- Purpose/role: full SSE4 implementation of 2-lane vector acos using polynomial/rsqrt path plus scalar `acos@PLT` fallback for special lanes; key data table `__svml_dacos_data_internal`; deps sysdep macros and libm scalar callouts; integration high-performance vector math kernel; risk algorithmic/constant accuracy and special-lane fallback correctness; study note: important to understand mask-driven scalar fallback loop.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acos4_core-sse.S`
- Purpose/role: wrapper naming SSE wrapper variant for 4-lane acos; key symbol `_ZGVdN4v_acos_sse_wrapper`; dep shared `../svml_d_acos4_core.S`; integration fallback implementation when AVX2 unavailable; risk minimal wrapper-only; study note: naming indicates wrapper, not true 128-bit 4-lane compute.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acos4_core.c`
- Purpose/role: IFUNC unit for 4-lane vector acos choosing SSE wrapper vs AVX2; key header `ifunc-mathvec-avx2.h`; deps hidden symbol macros; integration runtime vector dispatch; risk selector policy tied to FMA+AVX2 requirement; study note: check performance impact on AVX2-no-FMA systems.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acos4_core_avx2.S`
- Purpose/role: AVX2 4-lane vector acos kernel with polynomial and scalar fallback for specials; key data table + mask loop calling `acos@PLT`; deps sysdep and AVX instructions/FMA operations; integration main accelerated path for `_ZGVdN4v_acos`; risk correctness around special-value mask handling and `vzeroupper` boundaries; study note: compare algorithm with SSE4 and AVX512 variants for consistency.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acos8_core-avx2.S`
- Purpose/role: wrapper naming AVX2 wrapper symbol for 8-lane acos (`_ZGVeN8v_acos_avx2_wrapper`); dep shared core include; integration fallback path beneath AVX512 IFUNC dispatch; risk wrapper symbol mismatch can break dispatch chain; study note: wrapper role is bridging vector-width tiers.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acos8_core.c`
- Purpose/role: IFUNC dispatch for 8-lane vector acos using `ifunc-mathvec-avx512-skx.h`; key chooses AVX512 SKX vs AVX2 wrapper; deps hidden symbol macros; integration runtime top-level vector path; risk policy flag `MathVec_Prefer_No_AVX512` influences behavior strongly; study note: check runtime arch preference toggles.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acos8_core_avx512.S`
- Purpose/role: AVX-512 8-lane vector acos kernel with masked special-lane scalar callout; key extensive zmm polynomial pipeline and constants table; deps sysdep macros and scalar `acos@PLT`; integration highest-throughput backend on SKX-class CPUs; risk complexity (mask logic, tail callouts, constants) makes regression-prone; study note: focus on special-branch correctness and ULP validation.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acosh2_core-sse2.S`
- Purpose/role: symbol wrapper exposing SSE2 2-lane vector acosh via shared core include; key symbol `_ZGVbN2v_acosh_sse2`; dep `../svml_d_acosh2_core.S`; integration baseline vector path; risk minimal wrapper; study note: mirrors acos wrapper pattern.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acosh2_core.c`
- Purpose/role: IFUNC dispatcher for 2-lane vector acosh selecting SSE2/SSE4; key `ifunc-mathvec-sse4_1.h`; deps shared-build hidden symbol support; integration runtime dispatch for `_ZGVbN2v_acosh`; risk mangled-symbol/redirect mismatches; study note: verify ABI symbol visibility in shared builds.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acosh2_core_sse4.S`
- Purpose/role: SSE4 2-lane vector acosh kernel (`log(x+sqrt(x*x-1))`) with large lookup tables and scalar fallback callouts for specials; key constants include log tables, masks, thresholds; deps sysdep and scalar `acosh@PLT`; integration optimized small-width vector backend; risk very table-heavy code is fragile and hard to audit manually; study note: prioritize understanding range-splitting and big-x scaling logic.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acosh4_core-sse.S`
- Purpose/role: wrapper exporting SSE wrapper symbol for 4-lane acosh (`_ZGVdN4v_acosh_sse_wrapper`); dep shared core include; integration non-AVX2 fallback path; risk low wrapper complexity; study note: same structural pattern as acos4 wrapper.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acosh4_core.c`
- Purpose/role: IFUNC dispatcher for 4-lane acosh choosing SSE wrapper vs AVX2 via `ifunc-mathvec-avx2.h`; deps hidden symbol macros; integration vector runtime selection; risk selector requires FMA+AVX2, potentially conservative; study note: benchmark on AVX2-only machines.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acosh4_core_avx2.S`
- Purpose/role: AVX2 4-lane vector acosh kernel with polynomial/log-table method and lane-wise scalar fallback; key symbols include extensive constants (`dC1..dC5`, masks, tables); deps sysdep and scalar `acosh@PLT`; integration primary accelerated backend for 4-lane acosh; risk high complexity in table indexing and special-mask loops; study note: validate table lookup indices and `vzeroupper`/ABI transitions.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acosh8_core-avx2.S`
- Purpose/role: wrapper exposing AVX2 wrapper symbol for 8-lane acosh (`_ZGVeN8v_acosh_avx2_wrapper`); dep shared core include; integration fallback under AVX512 selection; risk symbol-chain mismatch if renamed; study note: wrapper-only but critical for dispatch linkage.

### FILE: `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_acosh8_core.c`
- Purpose/role: IFUNC dispatcher for 8-lane acosh using AVX512-SKX policy header; key symbol `_ZGVeN8v_acosh`; deps `ifunc-mathvec-avx512-skx.h` and hidden symbol macros; integration selects AVX512 kernel or AVX2 wrapper at runtime; risk arch-preference flags can force slower path unexpectedly; study note: inspect CPU-feature policy interactions when profiling.

