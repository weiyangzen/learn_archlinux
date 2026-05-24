# Research: sources/base-system/glibc/sysdeps/aarch64/fpu/bits/math-vector.h

Source group: `group-002628-d7700cc48646`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/sysdeps/aarch64/fpu/bits/math-vector.h`

**Purpose**
- AArch64-specific `<math.h>` companion header that wires scalar libm APIs to vectorized entry points and SIMD function attributes.
- Declares AdvSIMD (NEON) and SVE vector math symbols so compilers/libmvec can emit or link vector math calls on supported toolchains.

**Important symbols / configuration**
- Include guard policy: hard-errors unless included via `<math.h>` (`_MATH_H` must be defined).
- Baseline import: `<bits/libm-simd-decl-stubs.h>` provides default empty `__DECL_SIMD_*` macros.
- Fast-math SIMD declaration enablement:
  - Requires `__aarch64__`, `__FAST_MATH__`, and `__GNUC_PREREQ(6,0)`.
  - Defines `__DECL_SIMD_aarch64` as `__attribute__((__simd__("notinbranch"), const))`.
  - Rebinds many `__DECL_SIMD_<func>` macros (`sin`, `cos`, `log`, `pow`, `atan2`, etc., float/double variants and extensions like `sinpi`, `exp10m1`).
- Vector type availability gates:
  - `__ADVSIMD_VEC_MATH_SUPPORTED` when GCC >= 9 or Clang >= 8 (glibc clang check).
  - `__SVE_VEC_MATH_SUPPORTED` when GCC >= 10 or Clang >= 11.
- ABI/calling convention:
  - AdvSIMD declarations use `__attribute__((__aarch64_vector_pcs__))` (`__vpcs`) to force vector PCS ABI.
- Symbol families declared:
  - AdvSIMD fixed-width: `_ZGVnN4*` (float32x4) and `_ZGVnN2*` (float64x2).
  - SVE scalable-width: `_ZGVsMx*` functions with explicit predicate/mask arg (`__sv_bool_t`).

**Dependencies**
- Compiler feature macros: `__GNUC_PREREQ`, `__glibc_clang_prereq`.
- Architecture/compiler vector types: `__Float32x4_t`, `__Float64x2_t`, `__SVFloat32_t`, `__SVFloat64_t`, `__SVBool_t`, or Clang NEON vector-type attributes.
- GNU libm vector ABI naming convention (`_ZGV...`) and matching implementations in vector math libraries.

**Integration role**
- Serves as the declaration bridge between public math interfaces and backend vector math implementations on AArch64.
- Lets frontends/autovectorizers legally target known vector libm symbols with correct ABI and signatures.
- Keeps behavior conditional: if compiler/vector PCS support is missing, declarations are omitted rather than partially exposed.

**Risks / caveats**
- Toolchain-version gating is strict; borderline compilers may silently lose vector declarations/perf path.
- `__FAST_MATH__` dependency means SIMD declaration macros are absent under strict IEEE modes.
- ABI mismatch risk if declarations and linked vector library disagree on `_ZGV*` signatures or vector PCS.
- SVE entry points require mask argument discipline; incorrect predicate handling in callers would be correctness-critical.

**Study notes**
- `_ZGV` prefix indicates vector-function ABI naming; `nN4/nN2` map to fixed lane counts, `sMx` to scalable SVE.
- Header separates two concerns:
  - Macro-level SIMD eligibility for scalar prototypes (`__DECL_SIMD_*`).
  - Explicit external vector symbol prototypes for libmvec-style calls.
- `#undef __ADVSIMD_VEC_MATH_SUPPORTED` / `#undef __SVE_VEC_MATH_SUPPORTED` at block end prevents macro leakage past declaration blocks.

