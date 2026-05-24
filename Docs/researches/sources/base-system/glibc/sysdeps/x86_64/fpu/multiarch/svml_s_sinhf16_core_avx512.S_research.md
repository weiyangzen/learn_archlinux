# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinhf16_core_avx512.S

Source group: `group-003251-919627cc0b37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinf4_core_sse4.S`
- **Purpose:** SSE4 implementation of 4-lane `sinf` (`_ZGVbN4v_sinf_sse4`) with fast vector path plus scalar fallback for exceptional lanes.
- **Important symbols/config:** Uses `__svml_s_trig_data` constants (`__sInvPI`, `__sPI1..4`, `__sA3..A9`, masks/range thresholds); sign handling via bit ops; lane mask from `cmpnleps`/`movmskps`.
- **Dependencies:** `sysdep.h`, `svml_s_trig_data.h`, `JUMPTARGET(sinf)` for fallback.
- **Integration role:** Concrete backend selected by higher-level dispatch for 4-float vector sin ABI symbol.
- **Risks:** Large/special lanes trigger per-lane scalar calls (performance cliff); dense hand-written assembly is hard to audit; correctness tightly coupled to table constants.
- **Study notes:** Flow is classic: argument reduction to small interval, minimax polynomial, sign reconstruction, then exceptional-lane repair loop.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinf8_core-sse.S`
- **Purpose:** Wrapper/alias layer mapping `_ZGVdN8v_sinf` to `_ZGVdN8v_sinf_sse_wrapper`.
- **Important symbols/config:** One `#define` then includes shared core (`../svml_s_sinf8_core.S`).
- **Dependencies:** Relies entirely on included generic core file.
- **Integration role:** Provides ISA-specific naming/glue without duplicating algorithm code.
- **Risks:** Indirection can obscure symbol provenance during debugging.
- **Study notes:** Pattern repeats across this directory for “wrapper + shared core”.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinf8_core.c`
- **Purpose:** IFUNC dispatcher for 8-lane vector `sinf` symbol `_ZGVdN8v_sinf`.
- **Important symbols/config:** `SYMBOL_NAME`, `libc_ifunc_redirected`, hidden alias under `SHARED`.
- **Dependencies:** `ifunc-mathvec-avx2.h` (selector logic and redirect macros).
- **Integration role:** CPU-feature-based runtime selection of best implementation.
- **Risks:** Wrong selector mapping would route to suboptimal or incompatible backend.
- **Study notes:** This is dispatch-only; math implementation lives in `.S` backends.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinf8_core_avx2.S`
- **Purpose:** AVX2/FMA 8-lane `sinf` kernel (`_ZGVdN8v_sinf_avx2`).
- **Important symbols/config:** Uses fused operations (`vfmadd*`/`vfnmadd*`) for reduction/polynomial; mask-based special-lane detection and scalar fallback.
- **Dependencies:** `sysdep.h`, `svml_s_trig_data.h`, `JUMPTARGET(sinf)`.
- **Integration role:** High-throughput AVX2 target selected by IFUNC for `_ZGVdN8v_sinf`.
- **Risks:** AVX-SSE transition hazards avoided via `vzeroupper` before scalar call; fallback path still costly.
- **Study notes:** Similar algorithm to SSE4 variant but with FMA and wider vectors.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinhf16_core-avx2.S`
- **Purpose:** Wrapper mapping `_ZGVeN16v_sinhf` to AVX2 wrapper symbol.
- **Important symbols/config:** `#define` + include of `../svml_s_sinhf16_core.S`.
- **Dependencies:** Shared core include.
- **Integration role:** Naming/compat layer for one backend flavor.
- **Risks:** Behavior depends entirely on included core and wrapper conventions.
- **Study notes:** Minimal file; useful mainly for symbol routing.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinhf16_core.c`
- **Purpose:** IFUNC dispatch for 16-lane vector `sinhf`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVeN16v_sinhf`, redirect/hidden-version macros.
- **Dependencies:** `ifunc-mathvec-avx512-skx.h`.
- **Integration role:** Chooses AVX-512 Skylake-X-capable implementation at runtime.
- **Risks:** Dispatch correctness is critical for ABI and ISA safety.
- **Study notes:** Mirrors `sinf/tanf` dispatcher structure.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinhf16_core_avx512.S`
- **Purpose:** AVX-512 16-lane `sinhf` kernel (`_ZGVeN16v_sinhf_skx`) using `exp`-style decomposition.
- **Important symbols/config:** Internal table `__svml_ssinh_data_internal` (`_sInvLn2`, `_sLn2hi/lo`, polynomial coeffs, domain threshold); mask register `k1` drives special handling.
- **Dependencies:** `sysdep.h`, local `.rodata` constants, scalar `sinhf@PLT`.
- **Integration role:** Primary high-end backend for AVX-512-capable CPUs.
- **Risks:** Precision/exceptions rely on carefully tuned constants and FMAs; scalar fallback loop can dominate for pathological inputs.
- **Study notes:** Good example of vector exp-range-reduction + reconstruction (`2^N` terms) with lane-by-lane exception repair.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinhf4_core-sse2.S`
- **Purpose:** Wrapper binding 4-lane `sinhf` symbol to SSE2 backend name.
- **Important symbols/config:** `_ZGVbN4v_sinhf` macro rename + include shared core.
- **Dependencies:** `../svml_s_sinhf4_core.S`.
- **Integration role:** Provides SSE2-named entrypoint for the 4-wide ABI.
- **Risks:** Wrapper-only; debugging requires following include chain.
- **Study notes:** Standard multiarch thin-wrapper pattern.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinhf4_core.c`
- **Purpose:** IFUNC dispatch entry for `_ZGVbN4v_sinhf`.
- **Important symbols/config:** Redirect macro and hidden alias for shared builds.
- **Dependencies:** `ifunc-mathvec-sse4_1.h`.
- **Integration role:** Chooses best 4-lane backend on x86_64 at runtime.
- **Risks:** Incorrect CPU feature gating could select unsupported instructions.
- **Study notes:** Dispatch-only; no numeric algorithm here.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinhf4_core_sse4.S`
- **Purpose:** SSE4 4-lane `sinhf` implementation.
- **Important symbols/config:** Uses `__svml_ssinh_data_internal` constants; computes via reduced-argument sinh polynomial and `2^N` synthesis; mask-based special-lane route to scalar `sinhf`.
- **Dependencies:** `sysdep.h`, embedded `.rodata`, `sinhf@PLT`.
- **Integration role:** 4-lane optimized backend behind IFUNC selection.
- **Risks:** Special-case correctness and overflow handling depend on threshold constants; scalar fallback hurts mixed-input performance.
- **Study notes:** Structure closely parallels AVX2/AVX-512 `sinhf` but narrower and non-FMA.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinhf8_core-sse.S`
- **Purpose:** Wrapper mapping `_ZGVdN8v_sinhf` to `_ZGVdN8v_sinhf_sse_wrapper`.
- **Important symbols/config:** Macro rename + include of shared 8-lane core.
- **Dependencies:** `../svml_s_sinhf8_core.S`.
- **Integration role:** Symbol-level glue for SSE-flavored build target.
- **Risks:** Indirect definition can complicate symbol tracing.
- **Study notes:** Same wrapper convention as other `*_core-sse.S` files.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinhf8_core.c`
- **Purpose:** IFUNC dispatch for 8-lane `sinhf`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVdN8v_sinhf`, `libc_ifunc_redirected`, `__hidden_ver1`.
- **Dependencies:** `ifunc-mathvec-avx2.h`.
- **Integration role:** Runtime dispatch point between compatible implementations.
- **Risks:** Dispatch mismatch affects both performance and legality of executed ISA.
- **Study notes:** Same small scaffold as sibling dispatcher files.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_sinhf8_core_avx2.S`
- **Purpose:** AVX2 8-lane `sinhf` kernel.
- **Important symbols/config:** FMA-based `x/log2` reduction, polynomial in reduced `r`, reconstruction with `2^(N-1) ± 2^(-N-1)` terms; special mask via `vpcmpgtd`.
- **Dependencies:** `sysdep.h`, embedded `__svml_ssinh_data_internal`, scalar `sinhf@PLT`.
- **Integration role:** Main AVX2 backend for `_ZGVdN8v_sinhf`.
- **Risks:** Lane exceptions trigger scalar loop; heavy reliance on low-level constants and exact instruction ordering.
- **Study notes:** Good midpoint between SSE4 and AVX-512 variants for readability/perf balance.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanf16_core-avx2.S`
- **Purpose:** Wrapper mapping `_ZGVeN16v_tanf` to AVX2 wrapper symbol.
- **Important symbols/config:** Single macro alias + include.
- **Dependencies:** `../svml_s_tanf16_core.S`.
- **Integration role:** Entrypoint glue for one multiarch path.
- **Risks:** Behavior hidden in included core.
- **Study notes:** Thin wrapper only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanf16_core.c`
- **Purpose:** IFUNC dispatch for 16-lane `tanf`.
- **Important symbols/config:** Standard symbol redirect + hidden versioning.
- **Dependencies:** `ifunc-mathvec-avx512-skx.h`.
- **Integration role:** Runtime chooser for AVX-512-capable tanf vector backend.
- **Risks:** Incorrect selector impacts correctness/perf across CPU families.
- **Study notes:** Same dispatcher template as `sinhf16`.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanf16_core_avx512.S`
- **Purpose:** AVX-512 16-lane `tanf` with dual path: fast main reduction and auxiliary large-argument reduction.
- **Important symbols/config:** `__svml_stan_data_internal` (PI split, tan table, polynomial coeffs, masks) plus huge `__svml_stan_reduction_data_internal` for high-precision reduction of very large inputs.
- **Dependencies:** `sysdep.h`, scalar `tanf@PLT` for exceptional lanes, extensive static tables.
- **Integration role:** High-accuracy/high-throughput `tanf` backend for AVX-512 SKX-class targets.
- **Risks:** Most complex kernel here; very high maintenance burden; subtle numeric bugs possible in large-argument path; table integrity is critical.
- **Study notes:** Key architecture: reduce to near `k*pi/32`, table lookup `tan(x0)`, compute `tan(x0+R)` with compensated numerator/denominator and NR refinement.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanf4_core-sse2.S`
- **Purpose:** Wrapper binding 4-lane `tanf` symbol to SSE2 core name.
- **Important symbols/config:** Macro alias + include of shared 4-lane core.
- **Dependencies:** `../svml_s_tanf4_core.S`.
- **Integration role:** Naming/compat shim for SSE2 route.
- **Risks:** Wrapper indirection only.
- **Study notes:** Matches the same multiarch wrapper convention.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanf4_core.c`
- **Purpose:** IFUNC dispatch for `_ZGVbN4v_tanf`.
- **Important symbols/config:** `libc_ifunc_redirected`, `__hidden_ver1`.
- **Dependencies:** `ifunc-mathvec-sse4_1.h`.
- **Integration role:** Runtime selection of 4-wide `tanf` implementation.
- **Risks:** Selector/header mismatch would be a central failure point.
- **Study notes:** Minimal dispatch scaffolding file.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanf4_core_sse4.S`
- **Purpose:** SSE4 4-lane `tanf` kernel with fast path and elaborate auxiliary large-argument path.
- **Important symbols/config:** Uses `__svml_stan_data_internal` and `__svml_stan_reduction_data_internal`; core steps are range reduction, rational `P/Q` approximation, optional cotangent-style transform, sign fixup, per-lane scalar fallback.
- **Dependencies:** `sysdep.h`, giant `.rodata` coefficient/tangent/reduction tables, `tanf@PLT`.
- **Integration role:** Primary 4-lane optimized backend when SSE4 path is selected.
- **Risks:** Extremely large handwritten routine is fragile; correctness depends on many magic constants and table alignment; fallback path adds branch/latency variability.
- **Study notes:** This is the most study-heavy SSE kernel; map control flow first (`main` -> `AUX_BRANCH` -> `SPECIAL_VALUES_BRANCH`) before coefficient-level analysis.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanf8_core-sse.S`
- **Purpose:** Wrapper mapping `_ZGVdN8v_tanf` to `_ZGVdN8v_tanf_sse_wrapper`.
- **Important symbols/config:** Macro rename and include.
- **Dependencies:** `../svml_s_tanf8_core.S`.
- **Integration role:** Symbol glue for SSE wrapper backend.
- **Risks:** None beyond include-chain indirection.
- **Study notes:** Same pattern as other `*-sse.S` wrapper files.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_s_tanf8_core.c`
- **Purpose:** IFUNC dispatcher for 8-lane vector `tanf`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVdN8v_tanf`, redirect macros, hidden alias in shared libc.
- **Dependencies:** `ifunc-mathvec-avx2.h`.
- **Integration role:** Chooses best backend at runtime for the ABI symbol.
- **Risks:** Dispatch layer is single choke point for backend routing.
- **Study notes:** Keep paired with backend `.S` files during tracing; this file only wires selection.

