# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cosh8_core_avx512.S

Source group: `group-003239-dbfabbbd8991`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cosh4_core_avx2.S`
- **Purpose:** AVX2 4-lane double-precision `cosh` kernel (`_ZGVdN4v_cosh_avx2`) using SVML-style range reduction and polynomial reconstruction.
- **Important symbols/config:** Entry symbol, `SPECIAL_VALUES_BRANCH`, scalar fallback `cosh@PLT`; data table `__svml_dcosh_data_internal` with `_dbT`, `_dbInvLn2`, `_dbLn2hi/lo`, `_dbShifter`, `_dPC2/3/4`, masks, `_iDomainRange`.
- **Dependencies:** `sysdep.h`, x86-64 SysV ABI, AVX2/FMA instructions, external scalar `cosh`.
- **Integration role:** Vector fast path for normal lanes; lane-wise scalar slow path for exceptional/overflow-domain inputs.
- **Risks:** Per-lane scalar fallback can create large perf cliffs for mixed vectors; heavy dependence on exact table offsets/constants; manual lane index extraction is fragile to maintenance mistakes.
- **Study notes:** Algorithm is `cosh(x)=(exp(x)+exp(-x))/2` with exp decomposition and table-assisted exponent synthesis; sign is removed early and restored only where needed.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cosh8_core-avx2.S`
- **Purpose:** AVX2 wrapper for 8-lane `cosh`.
- **Important symbols/config:** Defines `_ZGVeN8v_cosh` as `_ZGVeN8v_cosh_avx2_wrapper`, then includes shared core source.
- **Dependencies:** `../svml_d_cosh8_core.S` shared implementation.
- **Integration role:** Binds ISA-specific wrapper symbol to common 8-lane core logic.
- **Risks:** Symbol/macro mismatch would silently break dispatch/linkage.
- **Study notes:** This file is glue, not algorithm code.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cosh8_core.c`
- **Purpose:** IFUNC resolver glue for 8-lane `cosh`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVeN8v_cosh`, `libc_ifunc_redirected(...)`, optional hidden alias `__GI__ZGVeN8v_cosh`.
- **Dependencies:** `ifunc-mathvec-avx512-skx.h`, glibc IFUNC/hide-version macros.
- **Integration role:** Runtime CPU dispatch to best implementation variant.
- **Risks:** Incorrect selector/header coupling causes wrong ISA selection.
- **Study notes:** Shared builds additionally export hidden internal alias.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_cosh8_core_avx512.S`
- **Purpose:** AVX-512 8-lane double `cosh` kernel (`_ZGVeN8v_cosh_skx`).
- **Important symbols/config:** Uses `_dTp_h/_dTn_h` short tables, UISA polynomial coeff sets (`_dPC2_UISA`…`_dPC7_UISA`), domain mask `_iDomainRange`, scalar fallback loop calling `cosh@PLT`.
- **Dependencies:** `sysdep.h`, AVX-512 EVEX/FMA, scalar `cosh`.
- **Integration role:** High-throughput SKX-target path with per-lane fallback for exceptional range.
- **Risks:** Complex mixed table layout (UISA + non-UISA constants) raises maintenance risk; fallback branch still serializes exceptional lanes.
- **Study notes:** Compared to AVX2 cosh4, table lookup is vectorized (`vpermt2pd`) instead of scalar extraction-heavy assembly.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erf2_core-sse2.S`
- **Purpose:** SSE2 wrapper for 2-lane `erf`.
- **Important symbols/config:** Macro remap `_ZGVbN2v_erf -> _ZGVbN2v_erf_sse2`; includes shared core.
- **Dependencies:** `../svml_d_erf2_core.S`.
- **Integration role:** ISA-specific symbol binding.
- **Risks:** Wrapper correctness fully depends on included core contracts.
- **Study notes:** No local numeric logic.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erf2_core.c`
- **Purpose:** IFUNC dispatch unit for 2-lane `erf`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVbN2v_erf`, `ifunc-mathvec-sse4_1.h`, hidden alias in shared builds.
- **Dependencies:** glibc IFUNC infrastructure.
- **Integration role:** Chooses optimal backend at runtime (SSE4.1-capable path expected).
- **Risks:** Dispatch header must stay aligned with available asm variants.
- **Study notes:** Small but critical for CPU feature routing.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erf2_core_sse4.S`
- **Purpose:** SSE4 implementation of 2-lane double `erf` (`_ZGVbN2v_erf_sse4`) using table+polynomial approximation.
- **Important symbols/config:** Massive `_erf_tbl`; constants `_MaxThreshold`, `_SRound`, `_U2Threshold`, `_poly1_*`, `_poly3_*`, `_poly5_*`, `_AbsMask`.
- **Dependencies:** `sysdep.h`, SSE2/SSE4 ops, packed table format described in comments.
- **Integration role:** Main numerical kernel for 2-wide `erf`; branch-free final assembly of result/sign.
- **Risks:** Dense packed table format is hard to audit; subtle sign/NaN handling relies on bitwise ops (`xor/or`) and min-based fixups.
- **Study notes:** Approximates around rounded `x0` with correction term `exp(-x0*x0)*D*(...)`; clamps large |x| to threshold path without explicit branch.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erf4_core-sse.S`
- **Purpose:** SSE wrapper for 4-lane `erf`.
- **Important symbols/config:** `_ZGVdN4v_erf -> _ZGVdN4v_erf_sse_wrapper`, include shared core.
- **Dependencies:** `../svml_d_erf4_core.S`.
- **Integration role:** Symbol-level ISA wrapper.
- **Risks:** Pure indirection; breakage is usually naming/include drift.
- **Study notes:** No standalone algorithm here.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erf4_core.c`
- **Purpose:** IFUNC resolver for 4-lane `erf`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVdN4v_erf`, `ifunc-mathvec-avx2.h`, hidden alias for shared libc.
- **Dependencies:** glibc IFUNC macros and AVX2 selector header.
- **Integration role:** Runtime chooses AVX2-capable implementation when available.
- **Risks:** Wrong selector policy can route to slower/incompatible variant.
- **Study notes:** Dispatcher only, no math logic.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erf4_core_avx2.S`
- **Purpose:** AVX2/FMA 4-lane double `erf` kernel (`_ZGVdN4v_erf_avx2`).
- **Important symbols/config:** Same approximation family/table as SSE4 version; adds `_Mask32` and AVX2 register-width constants; manual per-lane table loads via extracted indices.
- **Dependencies:** `sysdep.h`, AVX2/FMA, shared table layout.
- **Integration role:** Throughput-oriented 4-wide erf backend selected via IFUNC.
- **Risks:** Manual scalar index extraction/load sequence is verbose and error-prone; table offset drift would corrupt both erf and exp terms.
- **Study notes:** Keeps branch-free structure, explicit NaN fixup, and `erf(-0)=-0` preservation (`vorpd` with sign bits).

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erf8_core-avx2.S`
- **Purpose:** AVX2 wrapper for 8-lane `erf`.
- **Important symbols/config:** `_ZGVeN8v_erf -> _ZGVeN8v_erf_avx2_wrapper`; includes shared core.
- **Dependencies:** `../svml_d_erf8_core.S`.
- **Integration role:** Symbol plumbing for AVX2 build target.
- **Risks:** Wrapper symbol mismatch would break IFUNC target mapping.
- **Study notes:** Thin shim only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erf8_core.c`
- **Purpose:** IFUNC dispatcher for 8-lane `erf`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVeN8v_erf`, `ifunc-mathvec-avx512-skx.h`, hidden `__GI__` alias.
- **Dependencies:** glibc IFUNC framework.
- **Integration role:** Selects AVX-512 SKX vs wrappers at runtime.
- **Risks:** Dispatch policy determines both performance and ISA safety.
- **Study notes:** Standard multiarch pattern reused across SVML functions.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erf8_core_avx512.S`
- **Purpose:** AVX-512 8-lane `erf` kernel (`_ZGVeN8v_erf_skx`) using table gather plus polynomial correction.
- **Important symbols/config:** `vgatherdpd` from `_erf_tbl` using masked indices (`_Mask32`), thresholds (`_MaxThreshold`, `_U2Threshold`), polynomial groups `_poly1/_poly3/_poly5`.
- **Dependencies:** `sysdep.h`, AVX-512 masks/predication/gather/FMA.
- **Integration role:** Highest-width erf backend for SKX-capable CPUs.
- **Risks:** Gather-index correctness is critical; mask/predicate logic for tiny-input handling is subtle and easy to regress.
- **Study notes:** Same approximation model as SSE4/AVX2 variants, but vectorized gathers replace scalar lane extraction.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erfc2_core-sse2.S`
- **Purpose:** SSE2 wrapper for 2-lane `erfc`.
- **Important symbols/config:** `_ZGVbN2v_erfc -> _ZGVbN2v_erfc_sse2`; include shared core file.
- **Dependencies:** `../svml_d_erfc2_core.S`.
- **Integration role:** Binds SSE2 variant symbol into multiarch set.
- **Risks:** Indirection-only; correctness depends on included core.
- **Study notes:** No local algorithm data in this wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/multiarch/svml_d_erfc2_core.c`
- **Purpose:** IFUNC dispatch unit for 2-lane `erfc`.
- **Important symbols/config:** `SYMBOL_NAME _ZGVbN2v_erfc`, `ifunc-mathvec-sse4_1.h`, hidden alias in shared builds.
- **Dependencies:** glibc IFUNC/hide-version macros.
- **Integration role:** Runtime selection for vector erfc backend.
- **Risks:** If selector/header and assembled implementations diverge, dispatch failures surface at runtime/link time.
- **Study notes:** Mirrors the same dispatcher pattern as `erf2` with different symbol name.

