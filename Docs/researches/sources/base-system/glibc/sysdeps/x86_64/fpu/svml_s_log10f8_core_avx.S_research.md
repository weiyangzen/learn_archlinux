# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_log10f8_core_avx.S

Source group: `group-003234-dfcd39897c45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_pow_data.S`
- **Purpose:** Read-only coefficient/table blob for vector `pow` implementations.
- **Important symbols/config:** Exports `__svml_dpow_data`; contains HSW-specific log/exp lookup tables, non-HSW reciprocal/log2/exp2 tables, polynomial coefficients (`_hsw_dc*`, `_clv_*`, `_cev_*`), and scalar bit-mask/range constants.
- **Dependencies:** `svml_d_pow_data.h` macros (`double_vector`, `float_vector`) and offset constants; many `.if .-__svml_dpow_data != offset` layout assertions.
- **Integration role:** Shared data backend used by multiple `pow` ISA variants to keep math constants centralized and ABI-stable.
- **Risks / study notes:** Extremely layout-sensitive; any insertion/reordering breaks offsets. Large precomputed tables imply precision/perf tuning history; safest changes are append-only with synchronized header offsets.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_pow_data.h`
- **Purpose:** Offset map and helper macros for the `__svml_dpow_data` table.
- **Important symbols/config:** Defines byte offsets for every block (`_hsw_log2_table`, `_exp2_tbl`, `_clv_*`, etc.); `double_vector` emits 8 identical quads, `float_vector` emits 16 identical longs.
- **Dependencies:** Included by `svml_d_pow_data.S` and consumers that index into the blob.
- **Integration role:** Enforces deterministic packing and vector-lane broadcast layout.
- **Risks / study notes:** Header and `.S` must stay in lockstep; macro repetition count encodes vector width assumptions in data layout.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_sin2_core.S`
- **Purpose:** SSE2 entrypoint for vector double `sin`.
- **Important symbols/config:** `_ZGVbN2v_sin`; `WRAPPER_IMPL_SSE2 sin`; optional `libmvec_hidden_def`.
- **Dependencies:** `svml_d_wrapper_impl.h`, `sysdep.h`.
- **Integration role:** Base 2-lane implementation that higher-width wrappers call.
- **Risks / study notes:** Wrapper calls scalar `sin` twice; correctness relies on ABI-preserving shuffle/stack logic in shared macro.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_sin4_core.S`
- **Purpose:** AVX2 4-lane `sin` wrapper.
- **Important symbols/config:** `_ZGVdN4v_sin`; `WRAPPER_IMPL_AVX _ZGVbN2v_sin`.
- **Dependencies:** `svml_d_wrapper_impl.h`.
- **Integration role:** Width-upscales SSE2 kernel by splitting lanes.
- **Risks / study notes:** Performance bounded by wrapper overhead and scalar/SSE2 backend behavior.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_sin4_core_avx.S`
- **Purpose:** AVX ISA variant symbol for 4-lane `sin`.
- **Important symbols/config:** `_ZGVcN4v_sin`; `WRAPPER_IMPL_AVX _ZGVbN2v_sin`.
- **Dependencies:** Same wrapper infra.
- **Integration role:** Provides alternate symbol for dispatcher/ABI compatibility on AVX targets.
- **Risks / study notes:** Duplicate behavior with AVX2 wrapper; symbol coverage matters more than algorithm here.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_sin8_core.S`
- **Purpose:** AVX-512 8-lane `sin` wrapper.
- **Important symbols/config:** `_ZGVeN8v_sin`; `WRAPPER_IMPL_AVX512 _ZGVdN4v_sin`.
- **Dependencies:** wrapper macros in included headers.
- **Integration role:** Top-width entrypoint chaining to AVX2 4-lane wrapper.
- **Risks / study notes:** Multi-hop wrapping (AVX-512→AVX2→SSE2/scalar) increases call overhead vs true native kernel.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_sincos2_core.S`
- **Purpose:** SSE2 vector `sincos` wrappers, including special notinbranch ABI form.
- **Important symbols/config:** `_ZGVbN2vl8l8_sincos` via `WRAPPER_IMPL_SSE2_fFF`; custom macro `WRAPPER_IMPL_SSE2_fFF_vvv`; exports `_ZGVbN2vvv_sincos`.
- **Dependencies:** `svml_d_wrapper_impl.h`, scalar `sincos`.
- **Integration role:** Handles both packed-output and pointer-vector forms for OpenMP `declare simd notinbranch`.
- **Risks / study notes:** Complex stack/pointer marshalling with separate LP64/ILP32 paths; high regression risk in calling-convention details.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_sincos4_core.S`
- **Purpose:** AVX2 wrappers for `sincos` including pointer-vector ABI.
- **Important symbols/config:** `_ZGVdN4vl8l8_sincos` (`WRAPPER_IMPL_AVX_fFF`), `_ZGVdN4vvv_sincos` via custom `WRAPPER_IMPL_AVX2_fFF_vvv`.
- **Dependencies:** Calls hidden target `_ZGVbN2vl8l8_sincos`; uses `vzeroupper`.
- **Integration role:** Bridges 4-lane inputs to 2-lane backend and scatters results.
- **Risks / study notes:** Large manual register/memory choreography; easy to break output pointer ordering.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_sincos4_core_avx.S`
- **Purpose:** AVX symbol variants for `sincos` wrappers.
- **Important symbols/config:** `_ZGVcN4vl8l8_sincos`, `_ZGVcN4vvv_sincos`; custom `WRAPPER_IMPL_AVX_fFF_vvv`.
- **Dependencies:** Hidden call to SSE2 `sincos` wrapper symbol.
- **Integration role:** ABI/symbol coverage for AVX path.
- **Risks / study notes:** Similar complexity and failure modes as AVX2 variant; keep LP64/ILP32 parity.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_sincos8_core.S`
- **Purpose:** AVX-512 wrappers for 8-lane `sincos`, including pointer-vector form.
- **Important symbols/config:** `_ZGVeN8vl8l8_sincos`; custom `WRAPPER_IMPL_AVX512_fFF_vvv`; `_ZGVeN8vvv_sincos`.
- **Dependencies:** Hidden-call chain to AVX2 `_ZGVdN4vl8l8_sincos`.
- **Integration role:** Max-width front-end for sincos APIs.
- **Risks / study notes:** Very heavy stack frame (alignment + large spill area); pointer scatter logic is the primary correctness hotspot.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_sinh2_core.S`
- **Purpose:** SSE2 vector double `sinh` wrapper.
- **Important symbols/config:** `_ZGVbN2v_sinh`; `WRAPPER_IMPL_SSE2 sinh`.
- **Dependencies:** `svml_d_wrapper_impl.h`.
- **Integration role:** Base symbol for wider wrappers.
- **Risks / study notes:** Scalar fallback semantics dominate behavior/perf.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_sinh4_core.S`
- **Purpose:** AVX2 `sinh` wrapper.
- **Important symbols/config:** `_ZGVdN4v_sinh`; `WRAPPER_IMPL_AVX _ZGVbN2v_sinh`.
- **Dependencies:** shared wrapper macros.
- **Integration role:** 4-lane ABI symbol.
- **Risks / study notes:** Thin wrapper; risks mostly dispatcher/symbol wiring.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_sinh4_core_avx.S`
- **Purpose:** AVX symbol variant for 4-lane `sinh`.
- **Important symbols/config:** `_ZGVcN4v_sinh`; `WRAPPER_IMPL_AVX _ZGVbN2v_sinh`.
- **Dependencies:** wrapper infra.
- **Integration role:** Alternate ISA symbol for runtime selection.
- **Risks / study notes:** Low algorithmic risk; high sensitivity to naming/ABI contracts.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_sinh8_core.S`
- **Purpose:** AVX-512 8-lane `sinh` wrapper.
- **Important symbols/config:** `_ZGVeN8v_sinh`; `WRAPPER_IMPL_AVX512 _ZGVdN4v_sinh`.
- **Dependencies:** wrapper chain.
- **Integration role:** Highest-width `sinh` export.
- **Risks / study notes:** Multi-layer wrapper stack may underperform native vector kernel.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_tan2_core.S`
- **Purpose:** SSE2 double `tan` wrapper.
- **Important symbols/config:** `_ZGVbN2v_tan`; `WRAPPER_IMPL_SSE2 tan`.
- **Dependencies:** wrapper header.
- **Integration role:** base implementation symbol.
- **Risks / study notes:** Same scalar-call wrapper caveats.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_tan4_core.S`
- **Purpose:** AVX2 4-lane `tan` wrapper.
- **Important symbols/config:** `_ZGVdN4v_tan`; `WRAPPER_IMPL_AVX _ZGVbN2v_tan`.
- **Dependencies:** wrapper macros.
- **Integration role:** AVX2 ABI endpoint.
- **Risks / study notes:** Mostly symbol plumbing.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_tan4_core_avx.S`
- **Purpose:** AVX symbol variant for `tan`.
- **Important symbols/config:** `_ZGVcN4v_tan`; `WRAPPER_IMPL_AVX _ZGVbN2v_tan`.
- **Dependencies:** wrapper macros.
- **Integration role:** AVX-compatible symbol coverage.
- **Risks / study notes:** low code risk, high naming/dispatch sensitivity.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_tan8_core.S`
- **Purpose:** AVX-512 8-lane `tan` wrapper.
- **Important symbols/config:** `_ZGVeN8v_tan`; `WRAPPER_IMPL_AVX512 _ZGVdN4v_tan`.
- **Dependencies:** wrapper chain.
- **Integration role:** max-width frontend.
- **Risks / study notes:** wrapper depth overhead.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_tanh2_core.S`
- **Purpose:** SSE2 double `tanh` wrapper.
- **Important symbols/config:** `_ZGVbN2v_tanh`; `WRAPPER_IMPL_SSE2 tanh`.
- **Dependencies:** wrapper header.
- **Integration role:** base symbol.
- **Risks / study notes:** scalar ABI path.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_tanh4_core.S`
- **Purpose:** AVX2 `tanh` wrapper.
- **Important symbols/config:** `_ZGVdN4v_tanh`; `WRAPPER_IMPL_AVX _ZGVbN2v_tanh`.
- **Dependencies:** wrapper infra.
- **Integration role:** AVX2 symbol.
- **Risks / study notes:** thin wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_tanh4_core_avx.S`
- **Purpose:** AVX `tanh` symbol variant.
- **Important symbols/config:** `_ZGVcN4v_tanh`; `WRAPPER_IMPL_AVX _ZGVbN2v_tanh`.
- **Dependencies:** wrapper macros.
- **Integration role:** AVX dispatch target.
- **Risks / study notes:** symbol consistency.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_tanh8_core.S`
- **Purpose:** AVX-512 `tanh` wrapper.
- **Important symbols/config:** `_ZGVeN8v_tanh`; `WRAPPER_IMPL_AVX512 _ZGVdN4v_tanh`.
- **Dependencies:** wrapper chain.
- **Integration role:** wide-lane export.
- **Risks / study notes:** call-chaining overhead.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_trig_data.S`
- **Purpose:** Shared constants/polynomials for vector `sin/cos/sincos`.
- **Important symbols/config:** `__svml_d_trig_data`; masks, range thresholds, PI-split constants (regular + FMA sets), polynomial coeffs (`__dC1..__dC7` plus `_sin` variants), low-accuracy shifters.
- **Dependencies:** `svml_d_trig_data.h` offset macros.
- **Integration role:** Central read-only table for trig kernels across ISAs.
- **Risks / study notes:** Accuracy-sensitive constants; comments document intended relative error and reduction strategy.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_trig_data.h`
- **Purpose:** Offset definitions/macros for `__svml_d_trig_data`.
- **Important symbols/config:** Offsets expressed as `64*n`; alias macros (`__dAbsMask_la`, `__dSignMask`); `double_vector` emits 8 quads with strict offset checks.
- **Dependencies:** Included by trig data `.S` and likely trig kernels.
- **Integration role:** Locks binary layout for constant table access.
- **Risks / study notes:** Offset arithmetic style makes reordering brittle but easy to audit.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_d_wrapper_impl.h`
- **Purpose:** Shared wrapper macro library for double-vector stubs.
- **Important symbols/config:** `WRAPPER_IMPL_SSE2`, `WRAPPER_IMPL_SSE2_ff`, `WRAPPER_IMPL_SSE2_fFF`; stack frames, CFI, scalar calls, lane unpacking; includes `svml_sd_wrapper_impl.h` for wider ISA macros.
- **Dependencies:** ABI macros from `sysdep.h`, symbol indirection via `JUMPTARGET`.
- **Integration role:** Core mechanism used by nearly all double wrapper files.
- **Risks / study notes:** Single point of failure for many symbols; CFI correctness and lane ordering are critical.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_acosf16_core.S`
- **Purpose:** AVX-512 float16-lane `acosf` wrapper.
- **Important symbols/config:** `_ZGVeN16v_acosf`; `WRAPPER_IMPL_AVX512 _ZGVdN8v_acosf`.
- **Dependencies:** `svml_s_wrapper_impl.h`.
- **Integration role:** top-width `acosf` vector export.
- **Risks / study notes:** wrapper-only; behavior inherited from narrower backend.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_acosf4_core.S`
- **Purpose:** SSE2 float4-lane `acosf` wrapper.
- **Important symbols/config:** `_ZGVbN4v_acosf`; `WRAPPER_IMPL_SSE2 acosf`; optional hidden def.
- **Dependencies:** float wrapper header.
- **Integration role:** base float backend symbol for wrapper chain.
- **Risks / study notes:** scalar call split path.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_acosf8_core.S`
- **Purpose:** AVX2 float8-lane `acosf` wrapper.
- **Important symbols/config:** `_ZGVdN8v_acosf`; `WRAPPER_IMPL_AVX _ZGVbN4v_acosf`.
- **Dependencies:** wrapper macros.
- **Integration role:** mid-width export.
- **Risks / study notes:** thin delegation layer.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_acosf8_core_avx.S`
- **Purpose:** AVX symbol variant for float8 `acosf`.
- **Important symbols/config:** `_ZGVcN8v_acosf`; `WRAPPER_IMPL_AVX _ZGVbN4v_acosf`.
- **Dependencies:** wrapper macros.
- **Integration role:** AVX dispatch/symbol completeness.
- **Risks / study notes:** mostly naming/ABI risk.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_acoshf16_core.S`
- **Purpose:** AVX-512 `acoshf` wrapper.
- **Important symbols/config:** `_ZGVeN16v_acoshf`; `WRAPPER_IMPL_AVX512 _ZGVdN8v_acoshf`.
- **Dependencies:** float wrapper infra.
- **Integration role:** top-width export.
- **Risks / study notes:** wrapper-chain overhead.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_acoshf4_core.S`
- **Purpose:** SSE2 `acoshf` wrapper.
- **Important symbols/config:** `_ZGVbN4v_acoshf`; `WRAPPER_IMPL_SSE2 acoshf`.
- **Dependencies:** wrapper header.
- **Integration role:** base symbol.
- **Risks / study notes:** scalar splitting behavior.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_acoshf8_core.S`
- **Purpose:** AVX2 `acoshf` wrapper.
- **Important symbols/config:** `_ZGVdN8v_acoshf`; `WRAPPER_IMPL_AVX _ZGVbN4v_acoshf`.
- **Dependencies:** wrapper infra.
- **Integration role:** mid-width export.
- **Risks / study notes:** delegation correctness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_acoshf8_core_avx.S`
- **Purpose:** AVX variant symbol for `acoshf`.
- **Important symbols/config:** `_ZGVcN8v_acoshf`; AVX wrapper to SSE2 symbol.
- **Dependencies:** wrapper macros.
- **Integration role:** dispatch coverage.
- **Risks / study notes:** ABI symbol consistency.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_asinf16_core.S`
- **Purpose:** AVX-512 `asinf` wrapper.
- **Important symbols/config:** `_ZGVeN16v_asinf`; `WRAPPER_IMPL_AVX512 _ZGVdN8v_asinf`.
- **Dependencies:** float wrapper header.
- **Integration role:** 16-lane symbol.
- **Risks / study notes:** inherited backend behavior.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_asinf4_core.S`
- **Purpose:** SSE2 `asinf` wrapper.
- **Important symbols/config:** `_ZGVbN4v_asinf`; `WRAPPER_IMPL_SSE2 asinf`.
- **Dependencies:** wrapper infra.
- **Integration role:** base backend.
- **Risks / study notes:** scalar fallback path.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_asinf8_core.S`
- **Purpose:** AVX2 `asinf` wrapper.
- **Important symbols/config:** `_ZGVdN8v_asinf`; `WRAPPER_IMPL_AVX _ZGVbN4v_asinf`.
- **Dependencies:** wrapper macros.
- **Integration role:** 8-lane endpoint.
- **Risks / study notes:** low local logic.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_asinf8_core_avx.S`
- **Purpose:** AVX symbol variant for `asinf`.
- **Important symbols/config:** `_ZGVcN8v_asinf`; AVX wrapper macro.
- **Dependencies:** wrapper infra.
- **Integration role:** ABI/dispatch variant.
- **Risks / study notes:** symbol mismatch risk if names drift.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_asinhf16_core.S`
- **Purpose:** AVX-512 `asinhf` wrapper.
- **Important symbols/config:** `_ZGVeN16v_asinhf`; `WRAPPER_IMPL_AVX512 _ZGVdN8v_asinhf`.
- **Dependencies:** float wrapper macros.
- **Integration role:** wide-lane export.
- **Risks / study notes:** wrapper-only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_asinhf4_core.S`
- **Purpose:** SSE2 `asinhf` wrapper.
- **Important symbols/config:** `_ZGVbN4v_asinhf`; `WRAPPER_IMPL_SSE2 asinhf`.
- **Dependencies:** wrapper header.
- **Integration role:** base export.
- **Risks / study notes:** scalar call sequencing.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_asinhf8_core.S`
- **Purpose:** AVX2 `asinhf` wrapper.
- **Important symbols/config:** `_ZGVdN8v_asinhf`; `WRAPPER_IMPL_AVX _ZGVbN4v_asinhf`.
- **Dependencies:** wrapper macros.
- **Integration role:** 8-lane symbol.
- **Risks / study notes:** thin pass-through.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_asinhf8_core_avx.S`
- **Purpose:** AVX variant symbol for `asinhf`.
- **Important symbols/config:** `_ZGVcN8v_asinhf`; AVX wrapper.
- **Dependencies:** wrapper infra.
- **Integration role:** ISA-specific aliasing.
- **Risks / study notes:** ABI naming.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_atan2f16_core.S`
- **Purpose:** AVX-512 `atan2f` (2-arg) wrapper.
- **Important symbols/config:** `_ZGVeN16vv_atan2f`; `WRAPPER_IMPL_AVX512_ff`.
- **Dependencies:** float wrapper macros for binary functions.
- **Integration role:** wide binary-function endpoint.
- **Risks / study notes:** two-argument lane pairing must remain exact.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_atan2f4_core.S`
- **Purpose:** SSE2 `atan2f` wrapper.
- **Important symbols/config:** `_ZGVbN4vv_atan2f`; `WRAPPER_IMPL_SSE2_ff atan2f`.
- **Dependencies:** wrapper header.
- **Integration role:** base binary-function symbol.
- **Risks / study notes:** argument lane unpack correctness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_atan2f8_core.S`
- **Purpose:** AVX2 `atan2f` wrapper.
- **Important symbols/config:** `_ZGVdN8vv_atan2f`; `WRAPPER_IMPL_AVX_ff _ZGVbN4vv_atan2f`.
- **Dependencies:** wrapper macros.
- **Integration role:** 8-lane binary endpoint.
- **Risks / study notes:** purely delegated behavior.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_atan2f8_core_avx.S`
- **Purpose:** AVX symbol variant for `atan2f`.
- **Important symbols/config:** `_ZGVcN8vv_atan2f`; AVX binary wrapper macro.
- **Dependencies:** wrapper infra.
- **Integration role:** runtime-symbol variant.
- **Risks / study notes:** formatting differs slightly (`ENTRY(...)` spacing) but semantics same.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_atanf16_core.S`
- **Purpose:** AVX-512 `atanf` wrapper.
- **Important symbols/config:** `_ZGVeN16v_atanf`; `WRAPPER_IMPL_AVX512 _ZGVdN8v_atanf`.
- **Dependencies:** float wrapper macros.
- **Integration role:** wide export.
- **Risks / study notes:** backend inheritance.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_atanf4_core.S`
- **Purpose:** SSE2 `atanf` wrapper.
- **Important symbols/config:** `_ZGVbN4v_atanf`; `WRAPPER_IMPL_SSE2 atanf`.
- **Dependencies:** wrapper infra.
- **Integration role:** base symbol.
- **Risks / study notes:** scalar-lane split.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_atanf8_core.S`
- **Purpose:** AVX2 `atanf` wrapper.
- **Important symbols/config:** `_ZGVdN8v_atanf`; AVX wrapper to SSE2 symbol.
- **Dependencies:** wrapper macros.
- **Integration role:** 8-lane endpoint.
- **Risks / study notes:** low local complexity.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_atanf8_core_avx.S`
- **Purpose:** AVX symbol variant for `atanf`.
- **Important symbols/config:** `_ZGVcN8v_atanf`; AVX wrapper macro.
- **Dependencies:** wrapper infra.
- **Integration role:** dispatch/symbol completeness.
- **Risks / study notes:** naming correctness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_atanhf16_core.S`
- **Purpose:** AVX-512 `atanhf` wrapper.
- **Important symbols/config:** `_ZGVeN16v_atanhf`; `WRAPPER_IMPL_AVX512 _ZGVdN8v_atanhf`.
- **Dependencies:** wrapper header.
- **Integration role:** wide export.
- **Risks / study notes:** delegated behavior.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_atanhf4_core.S`
- **Purpose:** SSE2 `atanhf` wrapper.
- **Important symbols/config:** `_ZGVbN4v_atanhf`; `WRAPPER_IMPL_SSE2 atanhf`.
- **Dependencies:** wrapper infra.
- **Integration role:** base symbol.
- **Risks / study notes:** scalar call semantics.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_atanhf8_core.S`
- **Purpose:** AVX2 `atanhf` wrapper.
- **Important symbols/config:** `_ZGVdN8v_atanhf`; AVX wrapper.
- **Dependencies:** wrapper macros.
- **Integration role:** 8-lane export.
- **Risks / study notes:** thin wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_atanhf8_core_avx.S`
- **Purpose:** AVX symbol variant for `atanhf`.
- **Important symbols/config:** `_ZGVcN8v_atanhf`; AVX wrapper macro.
- **Dependencies:** wrapper infra.
- **Integration role:** ISA alias.
- **Risks / study notes:** symbol stability.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_cbrtf16_core.S`
- **Purpose:** AVX-512 `cbrtf` wrapper.
- **Important symbols/config:** `_ZGVeN16v_cbrtf`; `WRAPPER_IMPL_AVX512 _ZGVdN8v_cbrtf`.
- **Dependencies:** float wrapper header.
- **Integration role:** 16-lane export.
- **Risks / study notes:** chain depth.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_cbrtf4_core.S`
- **Purpose:** SSE2 `cbrtf` wrapper.
- **Important symbols/config:** `_ZGVbN4v_cbrtf`; `WRAPPER_IMPL_SSE2 cbrtf`.
- **Dependencies:** wrapper macros.
- **Integration role:** base symbol.
- **Risks / study notes:** scalar fallback path.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_cbrtf8_core.S`
- **Purpose:** AVX2 `cbrtf` wrapper.
- **Important symbols/config:** `_ZGVdN8v_cbrtf`; AVX wrapper to SSE2 symbol.
- **Dependencies:** wrapper infra.
- **Integration role:** 8-lane export.
- **Risks / study notes:** low local risk.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_cbrtf8_core_avx.S`
- **Purpose:** AVX variant symbol for `cbrtf`.
- **Important symbols/config:** `_ZGVcN8v_cbrtf`; AVX wrapper macro.
- **Dependencies:** wrapper infra.
- **Integration role:** ISA-specific alias.
- **Risks / study notes:** naming consistency.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_cosf16_core.S`
- **Purpose:** AVX-512 `cosf` wrapper.
- **Important symbols/config:** `_ZGVeN16v_cosf`; `WRAPPER_IMPL_AVX512 _ZGVdN8v_cosf`.
- **Dependencies:** float wrapper macros.
- **Integration role:** wide-lane `cosf` export.
- **Risks / study notes:** inherited behavior/perf from lower level.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_cosf4_core.S`
- **Purpose:** SSE2 `cosf` wrapper.
- **Important symbols/config:** `_ZGVbN4v_cosf`; `WRAPPER_IMPL_SSE2 cosf`.
- **Dependencies:** wrapper header.
- **Integration role:** base backend symbol.
- **Risks / study notes:** scalar split path.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_cosf8_core.S`
- **Purpose:** AVX2 `cosf` wrapper.
- **Important symbols/config:** `_ZGVdN8v_cosf`; AVX wrapper macro.
- **Dependencies:** wrapper infra.
- **Integration role:** mid-width symbol.
- **Risks / study notes:** dispatch correctness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_cosf8_core_avx.S`
- **Purpose:** AVX variant for `cosf`.
- **Important symbols/config:** `_ZGVcN8v_cosf`; AVX wrapper.
- **Dependencies:** wrapper macros.
- **Integration role:** AVX symbol coverage.
- **Risks / study notes:** symbol/ABI drift.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_coshf16_core.S`
- **Purpose:** AVX-512 `coshf` wrapper.
- **Important symbols/config:** `_ZGVeN16v_coshf`; AVX512 wrapper to `_ZGVdN8v_coshf`.
- **Dependencies:** float wrapper header.
- **Integration role:** 16-lane export.
- **Risks / study notes:** wrapper overhead.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_coshf4_core.S`
- **Purpose:** SSE2 `coshf` wrapper.
- **Important symbols/config:** `_ZGVbN4v_coshf`; `WRAPPER_IMPL_SSE2 coshf`.
- **Dependencies:** wrapper infra.
- **Integration role:** base symbol.
- **Risks / study notes:** scalar-path behavior.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_coshf8_core.S`
- **Purpose:** AVX2 `coshf` wrapper.
- **Important symbols/config:** `_ZGVdN8v_coshf`; AVX wrapper macro.
- **Dependencies:** wrapper macros.
- **Integration role:** 8-lane export.
- **Risks / study notes:** low local complexity.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_coshf8_core_avx.S`
- **Purpose:** AVX symbol variant for `coshf`.
- **Important symbols/config:** `_ZGVcN8v_coshf`; AVX wrapper.
- **Dependencies:** wrapper infra.
- **Integration role:** ISA alias.
- **Risks / study notes:** naming consistency.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_erfcf16_core.S`
- **Purpose:** AVX-512 `erfcf` wrapper.
- **Important symbols/config:** `_ZGVeN16v_erfcf`; AVX512 wrapper to `_ZGVdN8v_erfcf`.
- **Dependencies:** float wrapper macros.
- **Integration role:** wide export.
- **Risks / study notes:** delegated semantics.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_erfcf4_core.S`
- **Purpose:** SSE2 `erfcf` wrapper.
- **Important symbols/config:** `_ZGVbN4v_erfcf`; `WRAPPER_IMPL_SSE2 erfcf`.
- **Dependencies:** wrapper header.
- **Integration role:** base symbol.
- **Risks / study notes:** scalar call path.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_erfcf8_core.S`
- **Purpose:** AVX2 `erfcf` wrapper.
- **Important symbols/config:** `_ZGVdN8v_erfcf`; AVX wrapper macro.
- **Dependencies:** wrapper infra.
- **Integration role:** 8-lane symbol.
- **Risks / study notes:** low algorithmic content.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_erfcf8_core_avx.S`
- **Purpose:** AVX variant symbol for `erfcf`.
- **Important symbols/config:** `_ZGVcN8v_erfcf`; AVX wrapper.
- **Dependencies:** wrapper macros.
- **Integration role:** dispatch variant.
- **Risks / study notes:** symbol linkage.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_erff16_core.S`
- **Purpose:** AVX-512 `erff` wrapper.
- **Important symbols/config:** `_ZGVeN16v_erff`; AVX512 wrapper to `_ZGVdN8v_erff`.
- **Dependencies:** float wrapper header.
- **Integration role:** wide-lane export.
- **Risks / study notes:** backend inherited.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_erff4_core.S`
- **Purpose:** SSE2 `erff` wrapper.
- **Important symbols/config:** `_ZGVbN4v_erff`; `WRAPPER_IMPL_SSE2 erff`.
- **Dependencies:** wrapper infra.
- **Integration role:** base symbol.
- **Risks / study notes:** scalar split behavior.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_erff8_core.S`
- **Purpose:** AVX2 `erff` wrapper.
- **Important symbols/config:** `_ZGVdN8v_erff`; AVX wrapper.
- **Dependencies:** wrapper macros.
- **Integration role:** 8-lane endpoint.
- **Risks / study notes:** thin wrapper only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_erff8_core_avx.S`
- **Purpose:** AVX variant symbol for `erff`.
- **Important symbols/config:** `_ZGVcN8v_erff`; AVX wrapper macro.
- **Dependencies:** wrapper infra.
- **Integration role:** ISA alias.
- **Risks / study notes:** naming correctness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_exp10f16_core.S`
- **Purpose:** AVX-512 `exp10f` wrapper.
- **Important symbols/config:** `_ZGVeN16v_exp10f`; AVX512 wrapper to `_ZGVdN8v_exp10f`.
- **Dependencies:** float wrapper header.
- **Integration role:** 16-lane export.
- **Risks / study notes:** wrapper-only behavior.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_exp10f4_core.S`
- **Purpose:** SSE2 `exp10f` wrapper.
- **Important symbols/config:** `_ZGVbN4v_exp10f`; `WRAPPER_IMPL_SSE2 exp10f`.
- **Dependencies:** wrapper infra.
- **Integration role:** base endpoint.
- **Risks / study notes:** scalar fallback path.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_exp10f8_core.S`
- **Purpose:** AVX2 `exp10f` wrapper.
- **Important symbols/config:** `_ZGVdN8v_exp10f`; AVX wrapper.
- **Dependencies:** wrapper macros.
- **Integration role:** 8-lane symbol.
- **Risks / study notes:** dispatch-level risk.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_exp10f8_core_avx.S`
- **Purpose:** AVX variant symbol for `exp10f`.
- **Important symbols/config:** `_ZGVcN8v_exp10f`; AVX wrapper.
- **Dependencies:** wrapper infra.
- **Integration role:** AVX symbol alias.
- **Risks / study notes:** ABI wiring.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_exp2f16_core.S`
- **Purpose:** AVX-512 `exp2f` wrapper.
- **Important symbols/config:** `_ZGVeN16v_exp2f`; AVX512 wrapper to `_ZGVdN8v_exp2f`.
- **Dependencies:** float wrapper macros.
- **Integration role:** wide-lane endpoint.
- **Risks / study notes:** delegated logic.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_exp2f4_core.S`
- **Purpose:** SSE2 `exp2f` wrapper.
- **Important symbols/config:** `_ZGVbN4v_exp2f`; `WRAPPER_IMPL_SSE2 exp2f`.
- **Dependencies:** wrapper header.
- **Integration role:** base symbol.
- **Risks / study notes:** scalar lane split.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_exp2f8_core.S`
- **Purpose:** AVX2 `exp2f` wrapper.
- **Important symbols/config:** `_ZGVdN8v_exp2f`; AVX wrapper macro.
- **Dependencies:** wrapper infra.
- **Integration role:** 8-lane export.
- **Risks / study notes:** thin wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_exp2f8_core_avx.S`
- **Purpose:** AVX variant for `exp2f`.
- **Important symbols/config:** `_ZGVcN8v_exp2f`; AVX wrapper.
- **Dependencies:** wrapper macros.
- **Integration role:** symbol coverage.
- **Risks / study notes:** low local risk.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_expf16_core.S`
- **Purpose:** AVX-512 `expf` wrapper.
- **Important symbols/config:** `_ZGVeN16v_expf`; AVX512 wrapper to `_ZGVdN8v_expf`.
- **Dependencies:** float wrapper header.
- **Integration role:** top-width export.
- **Risks / study notes:** behavior depends on lower-level `expf` vector path.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_expf4_core.S`
- **Purpose:** SSE2 `expf` wrapper.
- **Important symbols/config:** `_ZGVbN4v_expf`; `WRAPPER_IMPL_SSE2 expf`.
- **Dependencies:** wrapper infra.
- **Integration role:** base vector symbol.
- **Risks / study notes:** this is wrapper-only; real approximation constants live in separate data file.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_expf8_core.S`
- **Purpose:** AVX2 `expf` wrapper.
- **Important symbols/config:** `_ZGVdN8v_expf`; AVX wrapper to SSE2 symbol.
- **Dependencies:** wrapper macros.
- **Integration role:** mid-width export.
- **Risks / study notes:** minimal logic.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_expf8_core_avx.S`
- **Purpose:** AVX variant symbol for `expf`.
- **Important symbols/config:** `_ZGVcN8v_expf`; AVX wrapper.
- **Dependencies:** wrapper infra.
- **Integration role:** AVX symbol alias.
- **Risks / study notes:** only ABI/symbol concerns locally.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_expf_data.S`
- **Purpose:** Data/constants for vector `expf`.
- **Important symbols/config:** Exports `__svml_sexp_data`; range-reduction constants (`__sInvLn2`, `__sLn2hi/lo`, `__sShifter`), bias/masks, polynomial coeffs `__sPC0..__sPC5`, domain range.
- **Dependencies:** `svml_s_expf_data.h` macro/offset assertions.
- **Integration role:** Shared coefficient store for float `expf` kernels.
- **Risks / study notes:** Numerical sensitivity is high; constants imply approximation of `2^x` on `[-0.5,0.5]`.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_expf_data.h`
- **Purpose:** Offset map and macro helpers for `__svml_sexp_data`.
- **Important symbols/config:** Byte offsets at 64-byte stride; `float_vector` repeats value 16 times with strict offset checks.
- **Dependencies:** consumed by expf data/table users.
- **Integration role:** Guarantees ABI-stable packed layout.
- **Risks / study notes:** any offset drift breaks assembly readers; repetition count encodes vector-friendly broadcast layout.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_expm1f16_core.S`
- **Purpose:** AVX-512 `expm1f` wrapper.
- **Important symbols/config:** `_ZGVeN16v_expm1f`; AVX512 wrapper to `_ZGVdN8v_expm1f`.
- **Dependencies:** float wrapper header.
- **Integration role:** wide export.
- **Risks / study notes:** delegated semantics/perf.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_expm1f4_core.S`
- **Purpose:** SSE2 `expm1f` wrapper.
- **Important symbols/config:** `_ZGVbN4v_expm1f`; `WRAPPER_IMPL_SSE2 expm1f`.
- **Dependencies:** wrapper macros.
- **Integration role:** base symbol.
- **Risks / study notes:** scalar split path.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_expm1f8_core.S`
- **Purpose:** AVX2 `expm1f` wrapper.
- **Important symbols/config:** `_ZGVdN8v_expm1f`; AVX wrapper.
- **Dependencies:** wrapper infra.
- **Integration role:** 8-lane export.
- **Risks / study notes:** thin wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_expm1f8_core_avx.S`
- **Purpose:** AVX variant symbol for `expm1f`.
- **Important symbols/config:** `_ZGVcN8v_expm1f`; AVX wrapper.
- **Dependencies:** wrapper macros.
- **Integration role:** dispatch alias.
- **Risks / study notes:** symbol linkage correctness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_hypotf16_core.S`
- **Purpose:** AVX-512 binary `hypotf` wrapper.
- **Important symbols/config:** `_ZGVeN16vv_hypotf`; `WRAPPER_IMPL_AVX512_ff`.
- **Dependencies:** float wrapper macros for 2-arg functions.
- **Integration role:** wide binary-function entrypoint.
- **Risks / study notes:** argument pairing/order is key.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_hypotf4_core.S`
- **Purpose:** SSE2 binary `hypotf` wrapper.
- **Important symbols/config:** `_ZGVbN4vv_hypotf`; `WRAPPER_IMPL_SSE2_ff`.
- **Dependencies:** wrapper infra.
- **Integration role:** base symbol.
- **Risks / study notes:** lane unpack correctness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_hypotf8_core.S`
- **Purpose:** AVX2 binary `hypotf` wrapper.
- **Important symbols/config:** `_ZGVdN8vv_hypotf`; AVX binary wrapper to `_ZGVbN4vv_hypotf`.
- **Dependencies:** wrapper macros.
- **Integration role:** 8-lane binary export.
- **Risks / study notes:** thin delegation.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_hypotf8_core_avx.S`
- **Purpose:** AVX variant symbol for binary `hypotf`.
- **Important symbols/config:** `_ZGVcN8vv_hypotf`; AVX binary wrapper macro.
- **Dependencies:** wrapper infra.
- **Integration role:** ISA alias symbol.
- **Risks / study notes:** ABI naming/dispatch.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_log10f16_core.S`
- **Purpose:** AVX-512 `log10f` wrapper.
- **Important symbols/config:** `_ZGVeN16v_log10f`; AVX512 wrapper to `_ZGVdN8v_log10f`.
- **Dependencies:** float wrapper macros.
- **Integration role:** wide export.
- **Risks / study notes:** wrapper-only.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_log10f4_core.S`
- **Purpose:** SSE2 `log10f` wrapper.
- **Important symbols/config:** `_ZGVbN4v_log10f`; `WRAPPER_IMPL_SSE2 log10f`.
- **Dependencies:** wrapper infra.
- **Integration role:** base export.
- **Risks / study notes:** scalar call path.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_log10f8_core.S`
- **Purpose:** AVX2 `log10f` wrapper.
- **Important symbols/config:** `_ZGVdN8v_log10f`; AVX wrapper to `_ZGVbN4v_log10f`.
- **Dependencies:** wrapper macros.
- **Integration role:** 8-lane symbol.
- **Risks / study notes:** low local complexity.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_log10f8_core_avx.S`
- **Purpose:** AVX symbol variant for `log10f`.
- **Important symbols/config:** `_ZGVcN8v_log10f`; AVX wrapper macro.
- **Dependencies:** wrapper infra.
- **Integration role:** alternate ISA symbol.
- **Risks / study notes:** naming/dispatch integrity.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_log1pf16_core.S`
- **Purpose:** AVX-512 `log1pf` wrapper.
- **Important symbols/config:** `_ZGVeN16v_log1pf`; AVX512 wrapper to `_ZGVdN8v_log1pf`.
- **Dependencies:** float wrapper header.
- **Integration role:** wide export.
- **Risks / study notes:** wrapper chain overhead.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_log1pf4_core.S`
- **Purpose:** SSE2 `log1pf` wrapper.
- **Important symbols/config:** `_ZGVbN4v_log1pf`; `WRAPPER_IMPL_SSE2 log1pf`.
- **Dependencies:** wrapper macros.
- **Integration role:** base symbol.
- **Risks / study notes:** scalar path semantics.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_log1pf8_core.S`
- **Purpose:** AVX2 `log1pf` wrapper.
- **Important symbols/config:** `_ZGVdN8v_log1pf`; AVX wrapper.
- **Dependencies:** wrapper infra.
- **Integration role:** mid-width endpoint.
- **Risks / study notes:** thin delegation.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_log1pf8_core_avx.S`
- **Purpose:** AVX variant symbol for `log1pf`.
- **Important symbols/config:** `_ZGVcN8v_log1pf`; AVX wrapper.
- **Dependencies:** wrapper macros.
- **Integration role:** AVX dispatch symbol.
- **Risks / study notes:** local risk is ABI wiring.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_log2f16_core.S`
- **Purpose:** AVX-512 `log2f` wrapper.
- **Important symbols/config:** `_ZGVeN16v_log2f`; AVX512 wrapper to `_ZGVdN8v_log2f`.
- **Dependencies:** float wrapper infra.
- **Integration role:** wide export.
- **Risks / study notes:** inherited backend behavior.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_log2f4_core.S`
- **Purpose:** SSE2 `log2f` wrapper.
- **Important symbols/config:** `_ZGVbN4v_log2f`; `WRAPPER_IMPL_SSE2 log2f`.
- **Dependencies:** wrapper macros.
- **Integration role:** base symbol.
- **Risks / study notes:** scalar split call sequence.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_log2f8_core.S`
- **Purpose:** AVX2 `log2f` wrapper.
- **Important symbols/config:** `_ZGVdN8v_log2f`; AVX wrapper.
- **Dependencies:** wrapper infra.
- **Integration role:** 8-lane endpoint.
- **Risks / study notes:** low local complexity.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_log2f8_core_avx.S`
- **Purpose:** AVX symbol variant for `log2f`.
- **Important symbols/config:** `_ZGVcN8v_log2f`; AVX wrapper macro.
- **Dependencies:** wrapper header.
- **Integration role:** dispatch alias.
- **Risks / study notes:** symbol naming integrity.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_logf16_core.S`
- **Purpose:** AVX-512 `logf` wrapper.
- **Important symbols/config:** `_ZGVeN16v_logf`; `WRAPPER_IMPL_AVX512 _ZGVdN8v_logf`.
- **Dependencies:** `svml_s_wrapper_impl.h`, `sysdep.h`.
- **Integration role:** 16-lane float-log entrypoint in wrapper hierarchy.
- **Risks / study notes:** as with other wrappers, algorithm/accuracy lives in narrower/base implementation; this file is ABI glue.

