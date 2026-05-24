# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp108_core_avx512.S

Source group: `group-003242-33f0b32fd674`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erfc8_core_avx512.S`
- **Purpose:** AVX-512/SKX 8-lane vector core for `erfc` (`_ZGVeN8v_erfc_skx`), using table-assisted approximation plus polynomial correction.
- **Key symbols/config:** Large `__svml_derfc_data_internal` table; masks/thresholds (`_AbsMask`, `_MaxThreshold`, `_UF_Threshold`, `_Mask32`); polynomial blocks `_poly1_*`, `_poly3_*`, `_poly5_*`.
- **Dependencies:** `sysdep.h`, AVX-512 ops (including gathers/masks/FMA), scalar fallback `erfc@PLT` for flagged lanes.
- **Integration role:** Provides high-throughput vector `erfc` path in glibc SVML multiarch; scalar loop only for exceptional lanes.
- **Risks:** Tight coupling to table layout/offsets and bit-level index math; numerical behavior and exception flags depend on SAE/RN usage and special-branch mask correctness.
- **Study notes:** Trace mapping from comment formula (`x0`, `D`, tabulated terms) to register flow (`zmm1/4/8/9/...`) and gather addresses.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp102_core-sse2.S`
- **Purpose:** Thin SSE2 wrapper exposing `_ZGVbN2v_exp10_sse2`.
- **Key symbols/config:** `#define _ZGVbN2v_exp10 _ZGVbN2v_exp10_sse2`, then includes shared core.
- **Dependencies:** `../svml_d_exp102_core.S` (actual implementation).
- **Integration role:** Symbol binding layer for ISA-specific variant.
- **Risks:** Minimal logic; errors are mainly naming/include-path drift.
- **Study notes:** Verify included core and this alias match IFUNC symbol expectations.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp102_core.c`
- **Purpose:** IFUNC dispatcher entry for 2-lane vector `exp10` (`_ZGVbN2v_exp10`).
- **Key symbols/config:** `SYMBOL_NAME`, `ifunc-mathvec-sse4_1.h`, `libc_ifunc_redirected`, hidden alias in shared builds.
- **Dependencies:** glibc IFUNC machinery and selected SSE4.1-capable implementations.
- **Integration role:** Runtime CPU-feature selection and canonical symbol export wiring.
- **Risks:** Dispatch/header mismatch can route to wrong ABI/ISA symbol.
- **Study notes:** Check `IFUNC_SELECTOR()` candidates and fallback ordering in included header.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp102_core_sse4.S`
- **Purpose:** SSE4 2-lane vector `exp10` implementation (`_ZGVbN2v_exp10_sse4`).
- **Key symbols/config:** Range reduction with `K=128` (`_dbT` size `1<<7`), shifter trick, split constants (`_dbInvLg2_10hi/lo`), polynomial `_dPC1.._dPC5`, masks for index/domain.
- **Dependencies:** `sysdep.h`, constant table `__svml_dexp10_data_internal`, scalar fallback `exp10@PLT`.
- **Integration role:** Baseline performant SIMD path for SSE4-capable x86_64.
- **Risks:** Integer/bit packing (`pshufd`, masks, shifts) is brittle; domain mask controls correctness for overflow/underflow/NaN/Inf handling.
- **Study notes:** Validate reconstruction path (`Tj`, `2^N`, polynomial) against scalar `exp10` error and exception behavior.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp104_core-sse.S`
- **Purpose:** Thin SSE wrapper for 4-lane vector `exp10`.
- **Key symbols/config:** Renames `_ZGVdN4v_exp10` to `_ZGVdN4v_exp10_sse_wrapper`, includes shared core.
- **Dependencies:** `../svml_d_exp104_core.S`.
- **Integration role:** ABI/ISA symbol shim.
- **Risks:** Mostly symbol aliasing mistakes.
- **Study notes:** Confirm wrapper name is the IFUNC-visible non-AVX entry.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp104_core.c`
- **Purpose:** IFUNC dispatcher for 4-lane `exp10` (`_ZGVdN4v_exp10`).
- **Key symbols/config:** Uses `ifunc-mathvec-avx2.h`, redirected symbol and hidden versioning.
- **Dependencies:** glibc multiarch IFUNC infrastructure.
- **Integration role:** Selects AVX2 or fallback implementation at load/runtime.
- **Risks:** Wrong selector logic can degrade perf or violate ABI assumptions.
- **Study notes:** Inspect header-provided selector to see exact AVX2/SSE dispatch graph.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp104_core_avx2.S`
- **Purpose:** AVX2 4-lane vector `exp10` core (`_ZGVdN4v_exp10_avx2`).
- **Key symbols/config:** Same math structure as SSE4 variant (K=128 table, polynomial `_dPC1.._dPC5`, exponent packing with `_lExpMask`, domain mask checks).
- **Dependencies:** AVX2/FMA instructions, `__svml_dexp10_data_internal`, `exp10@PLT` scalar fallback.
- **Integration role:** Higher-throughput 4-lane path chosen by IFUNC on AVX2 systems.
- **Risks:** Manual index extraction to GPRs and scalar loads for lookup can be fragile and costly on mispredict-heavy exceptional paths.
- **Study notes:** Compare generated latency/throughput vs SSE4 path, especially table-load sequence and branch-to-scalar frequency.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp108_core-avx2.S`
- **Purpose:** Thin AVX2 wrapper for 8-lane `exp10`.
- **Key symbols/config:** `_ZGVeN8v_exp10` aliased to `_ZGVeN8v_exp10_avx2_wrapper`, includes shared core.
- **Dependencies:** `../svml_d_exp108_core.S`.
- **Integration role:** Symbol-level ISA wrapper for vector-length-8 ABI.
- **Risks:** Primarily alias/include mismatch risk.
- **Study notes:** Confirm wrapper is intended fallback when AVX-512 path is unavailable.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp108_core.c`
- **Purpose:** IFUNC dispatcher for 8-lane `exp10` (`_ZGVeN8v_exp10`).
- **Key symbols/config:** Includes `ifunc-mathvec-avx512-skx.h`, redirects and hidden aliases.
- **Dependencies:** AVX-512 SKX feature detection and multiarch hooks.
- **Integration role:** Chooses best 8-lane implementation per CPU.
- **Risks:** Incorrect feature gating can call unsupported EVEX code.
- **Study notes:** Verify selector behavior on non-SKX AVX-512-capable CPUs.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp108_core_avx512.S`
- **Purpose:** AVX-512 8-lane `exp10` implementation (`_ZGVeN8v_exp10_skx`) with branch-light design.
- **Key symbols/config:** Small 16-entry `Exp_tbl_H`, constants (`L2E`, `Shifter`, `L2H/L2L`), polynomial coeffs 1..6, `vscalefpd` reconstruction, masks (`AbsMask`, `Threshold`).
- **Dependencies:** `sysdep.h`, AVX-512F/EVEX features (SAE/RZ rounding controls), scalar fallback `exp10@PLT` for masked lanes.
- **Integration role:** Fast-path exp10 for SKX-class vector width; minimizes heavy-table traffic.
- **Risks:** Behavior relies on subtle rounding-mode/SAE choices and mask logic; mismatch vs scalar edge-case semantics is the main correctness risk.
- **Study notes:** Validate claim of “all args in main path” against actual special-branch mask and verify exception-flag behavior.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp22_core-sse2.S`
- **Purpose:** Thin SSE2 wrapper exposing `_ZGVbN2v_exp2_sse2`.
- **Key symbols/config:** Macro alias + include of shared core.
- **Dependencies:** `../svml_d_exp22_core.S`.
- **Integration role:** ISA-specific symbol front-end.
- **Risks:** Low; mostly symbol naming correctness.
- **Study notes:** Ensure wrapper name aligns with IFUNC-dispatched symbol table.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp22_core.c`
- **Purpose:** IFUNC dispatcher for 2-lane vector `exp2`.
- **Key symbols/config:** `SYMBOL_NAME _ZGVbN2v_exp2`, `ifunc-mathvec-sse4_1.h`, hidden symbol mapping in shared builds.
- **Dependencies:** glibc IFUNC framework.
- **Integration role:** Runtime routing among SSE-family exp2 implementations.
- **Risks:** Dispatch misconfiguration can break ABI/perf expectations.
- **Study notes:** Check selected implementations and fallback chain in the included IFUNC header.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp22_core_sse4.S`
- **Purpose:** SSE4 2-lane vector `exp2` core (`_ZGVbN2v_exp2_sse4`).
- **Key symbols/config:** K=128 table `_dbT`, shifter-based decomposition (`_dbShifter`), polynomial `_dPC1.._dPC4`, index/domain masks.
- **Dependencies:** `sysdep.h`, `__svml_dexp2_data_internal`, scalar fallback `exp2@PLT`.
- **Integration role:** Main SSE4 implementation for vector exp2.
- **Risks:** Bit tricks for index/exponent assembly are sensitive; domain-mask gate governs special-case correctness.
- **Study notes:** Cross-check threshold constants and underflow/overflow boundaries against documented `>=1024` / `<-1076`.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp24_core-sse.S`
- **Purpose:** Thin SSE wrapper for 4-lane vector `exp2`.
- **Key symbols/config:** `_ZGVdN4v_exp2` remapped to `_ZGVdN4v_exp2_sse_wrapper`, includes shared core.
- **Dependencies:** `../svml_d_exp24_core.S`.
- **Integration role:** Non-AVX symbol wrapper in multiarch stack.
- **Risks:** Alias drift only.
- **Study notes:** Confirm wrapper resolves to correct compatibility implementation.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp24_core.c`
- **Purpose:** IFUNC dispatcher for 4-lane `exp2`.
- **Key symbols/config:** Uses `ifunc-mathvec-avx2.h` and redirected/hidden symbol setup.
- **Dependencies:** glibc IFUNC + AVX2 capability selector.
- **Integration role:** Chooses best 4-lane backend for current CPU.
- **Risks:** Same dispatcher coupling risks as other `.c` IFUNC stubs.
- **Study notes:** Verify selection hierarchy and that wrappers/real symbols are all present.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp24_core_avx2.S`
- **Purpose:** AVX2 4-lane vector `exp2` implementation (`_ZGVdN4v_exp2_avx2`).
- **Key symbols/config:** Same structural approach as SSE4 exp2: table lookup (`_dbT`), shifter decomposition, polynomial `_dPC1.._dPC4`, exponent packing, per-lane special fallback.
- **Dependencies:** AVX2/FMA ops, `__svml_dexp2_data_internal`, scalar `exp2@PLT`.
- **Integration role:** Faster AVX2 backend for 4-lane ABI.
- **Risks:** Mixed SIMD/GPR indexing path and scalar fallback loop can hurt worst-case throughput; correctness tied to mask/shift constants.
- **Study notes:** Benchmark lane-exception density impact and compare numeric parity with SSE4 path.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp28_core-avx2.S`
- **Purpose:** Thin AVX2 wrapper for 8-lane vector `exp2`.
- **Key symbols/config:** Defines `_ZGVeN8v_exp2` as `_ZGVeN8v_exp2_avx2_wrapper`, includes shared core.
- **Dependencies:** `../svml_d_exp28_core.S`.
- **Integration role:** Symbol adapter for vector-length-8 ABI under AVX2 wrapper naming.
- **Risks:** Minimal, mostly symbol plumbing.
- **Study notes:** Verify this wrapper is consistent with IFUNC-selected 8-lane exp2 variants.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_exp28_core.c`
- **Purpose:** IFUNC dispatcher for 8-lane vector `exp2` (`_ZGVeN8v_exp2`).
- **Key symbols/config:** `ifunc-mathvec-avx512-skx.h`, redirected symbol, hidden version in shared builds.
- **Dependencies:** CPU feature dispatch for AVX-512 SKX and fallback implementations.
- **Integration role:** Top-level runtime chooser for widest exp2 vector ABI.
- **Risks:** Incorrect AVX-512 gating can select unsupported code path.
- **Study notes:** Inspect selector policy and ensure wrapper/core symbol names are all exported as expected.

