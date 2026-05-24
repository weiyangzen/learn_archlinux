# Research: sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-sincos-avx512f.c

Source group: `group-003235-952fcd2b49c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_logf4_core.S`
- Purpose/Key/Deps/Role/Risks: Defines `_ZGVbN4v_logf` (SSE2 4-lane `logf`) via `WRAPPER_IMPL_SSE2 logf`; depends on `sysdep.h` and `svml_s_wrapper_impl.h`; integrates as baseline float-vector entrypoint and may be hidden when not multiarch; risk is wrapper fallback cost/precision behavior inherited from scalar `logf`.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_logf8_core.S`
- Purpose/Key/Deps/Role/Risks: Defines `_ZGVdN8v_logf` in `.text.avx2` as AVX2-width wrapper (`WRAPPER_IMPL_AVX _ZGVbN4v_logf`); depends on SSE wrapper symbol; role is widening dispatch layer; risk is performance bounded by two 4-lane calls.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_logf8_core_avx.S`
- Purpose/Key/Deps/Role/Risks: Defines AVX ABI symbol `_ZGVcN8v_logf` wrapping SSE path; depends on same wrapper macros; role is AVX ABI compatibility variant; risk is same split-call overhead.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_logf_data.S`
- Purpose: Constant table `__svml_slog_data` for vector `logf`.
- Important symbols/config: polynomial `_sPoly_1.._sPoly_7`, range masks (`_iHiDelta`, `_iLoRange`, `_iOffExpoMask`), constants (`_sOne`, `_sLn2`), special-value packs (`_sInfs`, `_sOnes`, `_sZeros`), 64-byte alignment.
- Dependencies: offset/macro contract from `svml_s_logf_data.h`.
- Integration role: consumed by logf kernels/wrappers for reduction and special-case handling.
- Risks/study: strict offset assertions mean any reorder breaks ABI; review polynomial provenance and exceptional-path correctness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_logf_data.h`
- Purpose/Key/Deps/Role/Risks: Defines byte offsets into `__svml_slog_data` and `float_vector` emitter macro with `.err` alignment checks; dependency of data and compute asm; role is layout contract; risk is silent breakage if constants change without offset updates.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_powf16_core.S`
- Purpose/Key/Deps/Role/Risks: Defines `_ZGVeN16vv_powf` (AVX-512 16-lane) as wrapper to `_ZGVdN8vv_powf` via `WRAPPER_IMPL_AVX512_ff`; depends on shared wrapper macros; role is EVEX ABI entrypoint; risk is two-stage wrapper overhead.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_powf4_core.S`
- Purpose/Key/Deps/Role/Risks: Baseline `_ZGVbN4vv_powf` via `WRAPPER_IMPL_SSE2_ff powf`; depends on scalar `powf`; role is root float pow vector ABI; risk is scalar-call throughput and scalar edge-case semantics.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_powf8_core.S`
- Purpose/Key/Deps/Role/Risks: `_ZGVdN8vv_powf` AVX2 wrapper to SSE symbol; role is AVX2 ABI layer; risk is splitting work into two 4-lane chunks.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_powf8_core_avx.S`
- Purpose/Key/Deps/Role/Risks: `_ZGVcN8vv_powf` AVX ABI wrapper to SSE symbol; compatibility layer; same dependency/overhead profile as AVX2 wrapper.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_powf_data.S`
- Purpose: Large `__svml_spow_data` table for vector `powf` log/exp decomposition.
- Important symbols/config: float masks/range constants, `_Log_HA_table`, `_Log_LA_table`, log polynomial coeffs, normalization masks, thresholds/biases, special vectors (`_dInfs/_dOnes/_dZeros`), big exp reconstruction table `__dbT`, helper constants (`__dbInvLn2`, `__dbShifter`, `__dbC1`, `__lbLOWKBITS`).
- Dependencies: strict offset contract/macros from `svml_s_powf_data.h`.
- Integration role: shared by powf kernels across ISA wrappers for reduction, approximation, and exceptional cases.
- Risks/study: extremely brittle layout; verify table-generation origin and consistency with kernel index math; special-value behavior is high-risk area.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_powf_data.h`
- Purpose/Key/Deps/Role/Risks: Declares all byte offsets for `__svml_spow_data`, including negative `_Log2Rcp_lookup`, and `double_vector/float_vector` layout-check macros; central ABI/data contract; risk is any off-by-64 break causing wrong constants at runtime.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_sincosf16_core.S`
- Purpose: AVX-512 `sincosf` wrappers for packed and pointer-output ABIs.
- Important symbols/config: `_ZGVeN16vl4l4_sincosf` uses `WRAPPER_IMPL_AVX512_fFF`; custom macro `WRAPPER_IMPL_AVX512_fFF_vvv` defines `_ZGVeN16vvv_sincosf` and manually marshals/stores pointer outputs for LP64/ILP32.
- Dependencies: `svml_s_wrapper_impl.h`, hidden-jump target `_ZGVdN8vl4l4_sincosf`.
- Integration role: bridges OMP-declare-simd `notinbranch` ABI forms to lower ISA implementation.
- Risks/study: complex stack/register choreography; high ABI fragility (alignment, pointer lane mapping, ILP32 path).

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_sincosf4_core.S`
- Purpose: SSE2 baseline `sincosf` wrappers for vector-return and pointer-output ABI forms.
- Important symbols/config: `_ZGVbN4vl4l4_sincosf` via `WRAPPER_IMPL_SSE2_fFF`; custom `WRAPPER_IMPL_SSE2_fFF_vvv` for `_ZGVbN4vvv_sincosf`.
- Dependencies: scalar `sincosf`, wrapper macros.
- Integration role: root implementation that AVX/AVX2/AVX-512 wrappers call into.
- Risks/study: manual lane-by-lane stores are error-prone; test ILP32/LP64 divergence carefully.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_sincosf8_core.S`
- Purpose/Key/Deps/Role/Risks: AVX2 8-lane sincos wrappers (`_ZGVdN8vl4l4_sincosf`, `_ZGVdN8vvv_sincosf`), with custom macro splitting into SSE calls and storing output pointers; depends on SSE symbol and hidden jump targets; role is AVX2 ABI bridge; risk is stack layout/output-lane wiring bugs.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_sincosf8_core_avx.S`
- Purpose/Key/Deps/Role/Risks: AVX ABI 8-lane sincos wrappers (`_ZGVc...`) including custom pointer-output marshalling macro; depends on SSE core symbol; role is AVX ABI compatibility path; risk is very high manual pointer extraction complexity.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_sinf16_core.S`
- Purpose/Key/Deps/Role/Risks: Defines `_ZGVeN16v_sinf` as AVX-512 wrapper to AVX2 symbol; depends on shared AVX512 wrapper macro; role is top ISA entry; risk is wrapper-only throughput ceiling.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_sinf4_core.S`
- Purpose/Key/Deps/Role/Risks: Baseline SSE2 `_ZGVbN4v_sinf` wrapper to scalar `sinf`; hidden-def for non-multiarch; role is root float-sin vector symbol; risk is scalar-call dominated performance.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_sinf8_core.S`
- Purpose/Key/Deps/Role/Risks: AVX2 `_ZGVdN8v_sinf` wrapper to SSE symbol; role is width expansion ABI symbol; risk is split-call overhead.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_sinf8_core_avx.S`
- Purpose/Key/Deps/Role/Risks: AVX `_ZGVcN8v_sinf` wrapper to SSE symbol; compatibility path; same dependency and overhead profile.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_sinhf16_core.S`
- Purpose/Key/Deps/Role/Risks: AVX-512 `_ZGVeN16v_sinhf` wrapper to AVX2 symbol; depends on wrapper macros; role is widest ABI entry; risk is wrapper fallback and edge-case behavior inherited from lower layer.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_sinhf4_core.S`
- Purpose/Key/Deps/Role/Risks: SSE2 `_ZGVbN4v_sinhf` wrapper to scalar `sinhf`; hidden when non-multiarch; root float hyperbolic-sin vector entrypoint.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_sinhf8_core.S`
- Purpose/Key/Deps/Role/Risks: AVX2 `_ZGVdN8v_sinhf` wrapper to SSE symbol; integration as AVX2 ABI symbol; risk is two-half execution.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_sinhf8_core_avx.S`
- Purpose/Key/Deps/Role/Risks: AVX `_ZGVcN8v_sinhf` wrapper to SSE symbol; compatibility layer; same split-wrapper risks.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_tanf16_core.S`
- Purpose/Key/Deps/Role/Risks: AVX-512 `_ZGVeN16v_tanf` wrapper to AVX2; role is 16-lane entry; risk is no ISA-specific math kernel here.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_tanf4_core.S`
- Purpose/Key/Deps/Role/Risks: SSE2 `_ZGVbN4v_tanf` wrapper to scalar `tanf`; root vector tanf symbol; hidden-def guarded by multiarch.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_tanf8_core.S`
- Purpose/Key/Deps/Role/Risks: AVX2 `_ZGVdN8v_tanf` wrapper to SSE symbol; role is AVX2 ABI bridge; risk is wrapper throughput.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_tanf8_core_avx.S`
- Purpose/Key/Deps/Role/Risks: AVX `_ZGVcN8v_tanf` wrapper to SSE symbol; compatibility function; same integration/risk profile.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_tanhf16_core.S`
- Purpose/Key/Deps/Role/Risks: AVX-512 `_ZGVeN16v_tanhf` wrapper to AVX2; role is widest tanhf ABI entry; risk is lower-layer dependence.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_tanhf4_core.S`
- Purpose/Key/Deps/Role/Risks: SSE2 `_ZGVbN4v_tanhf` wrapper to scalar `tanhf`; root symbol for float tanh vector ABI.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_tanhf8_core.S`
- Purpose/Key/Deps/Role/Risks: AVX2 `_ZGVdN8v_tanhf` wrapper to SSE symbol; role as AVX2 layer; risk same split-call overhead.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_tanhf8_core_avx.S`
- Purpose/Key/Deps/Role/Risks: AVX `_ZGVcN8v_tanhf` wrapper to SSE symbol; compatibility layer; same dependencies.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_trig_data.S`
- Purpose: Shared trig constant block `__svml_s_trig_data` for float `sinf/cosf/sincosf`.
- Important symbols/config: masks/range thresholds, sin/cos polynomial coeffs (`__sS1/__sS2/__sC1/__sC2`), PI split constants for non-FMA/FMA paths, approximation coeffs (`__sA*`), inverse PI, shifter, sign/index masks.
- Dependencies: offsets/macros in `svml_s_trig_data.h`.
- Integration role: used by trig kernels for range reduction and polynomial eval.
- Risks/study: FMA vs non-FMA constant sets must match kernel selection; offset integrity critical.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_trig_data.h`
- Purpose/Key/Deps/Role/Risks: Provides 64-byte-spaced offsets and `float_vector` layout-check macro for `__svml_s_trig_data`; includes extra table offsets `__dT_cosf/__dT`; role is shared contract for trig asm; risk is mismatch between declared and actual table extents.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_s_wrapper_impl.h`
- Purpose: Core SSE2 wrapper macro library for 1/2/3-arg float SVML entrypoints.
- Important symbols/config: `WRAPPER_IMPL_SSE2`, `WRAPPER_IMPL_SSE2_ff`, `WRAPPER_IMPL_SSE2_fFF`; explicit stack saves, scalar calls, lane merge.
- Dependencies: `JUMPTARGET`, CFI macros from `sysdep.h`; includes `svml_sd_wrapper_impl.h`.
- Integration role: foundational wrapper behavior reused by many `svml_s_*_core.S`.
- Risks/study: wrappers define ABI/call overhead and exception behavior; any change affects many functions.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/svml_sd_wrapper_impl.h`
- Purpose: Common AVX/AVX2/AVX-512 wrapper macros for float/double vector entrypoints.
- Important symbols/config: `WRAPPER_IMPL_AVX*` families for 1/2/3 args; lane splitting, `vzeroupper`, combine instructions (`vinsertf128`, `vinserti64x4`), pointer-arg forwarding.
- Dependencies: hidden jump target macros and ABI/CFI environment.
- Integration role: critical bridge from wider vectors to narrower implementations.
- Risks/study: stack alignment and upper-lane merge correctness are key; ILP32 differences are elsewhere and must stay consistent.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-acos-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX test TU including shared `test-double-libmvec-acos.c`; depends on test harness macros; role is ISA-specific build target; risk is include-only indirection obscuring compile flags.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-acos-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 variant include-stub for double `acos` ABI test; same integration/risk pattern as above.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-acos-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F variant include-stub for double `acos` ABI test; same dependency and risk profile.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-acos.c`
- Purpose/Key/Deps/Role/Risks: Sets `LIBMVEC_TYPE=double`, `LIBMVEC_FUNC=acos`, includes `test-vector-abi-arg1.h`; role is shared body for ISA stubs; risk is macro misuse affecting symbol under test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-acosh-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `acosh` ABI test; same pattern as other `-avx` stubs.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-acosh-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `acosh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-acosh-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `acosh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-acosh.c`
- Purpose/Key/Deps/Role/Risks: Macro body for double `acosh` using `test-vector-abi-arg1.h`; role is common logic; risk is only ABI-shape validation, not numeric validation.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-asin-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `asin` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-asin-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `asin` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-asin-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `asin` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-asin.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double asin` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-asinh-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `asinh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-asinh-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `asinh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-asinh-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `asinh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-asinh.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double asinh` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-atan-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `atan` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-atan-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `atan` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-atan-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `atan` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-atan.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double atan` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-atan2-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `atan2` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-atan2-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `atan2` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-atan2-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `atan2` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-atan2.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double atan2` with `test-vector-abi-arg2.h`; role is 2-arg ABI coverage.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-atanh-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `atanh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-atanh-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `atanh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-atanh-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `atanh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-atanh.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double atanh` with arg1 harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-cbrt-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `cbrt` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-cbrt-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `cbrt` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-cbrt-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `cbrt` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-cbrt.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double cbrt` with arg1 harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-cos-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `cos` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-cos-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `cos` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-cos-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `cos` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-cos.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double cos` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-cosh-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `cosh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-cosh-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `cosh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-cosh-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `cosh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-cosh.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double cosh` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-erf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `erf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-erf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `erf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-erf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `erf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-erf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double erf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-erfc-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `erfc` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-erfc-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `erfc` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-erfc-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `erfc` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-erfc.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double erfc` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-exp-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `exp` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-exp-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `exp` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-exp-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `exp` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-exp.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double exp` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-exp10-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `exp10` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-exp10-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `exp10` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-exp10-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `exp10` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-exp10.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double exp10` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-exp2-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `exp2` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-exp2-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `exp2` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-exp2-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `exp2` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-exp2.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double exp2` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-expm1-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `expm1` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-expm1-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `expm1` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-expm1-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `expm1` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-expm1.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double expm1` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-hypot-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `hypot` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-hypot-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `hypot` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-hypot-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `hypot` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-hypot.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double hypot` with arg2 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `log` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `log` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `log` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double log` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log10-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `log10` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log10-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `log10` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log10-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `log10` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log10.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double log10` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log1p-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `log1p` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log1p-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `log1p` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log1p-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `log1p` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log1p.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double log1p` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log2-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `log2` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log2-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `log2` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log2-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `log2` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-log2.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double log2` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-pow-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `pow` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-pow-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `pow` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-pow-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `pow` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-pow.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double pow` with arg2 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-sin-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `sin` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-sin-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `sin` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-sin-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `sin` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-sin.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double sin` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-sincos-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `sincos` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-sincos-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `sincos` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-sincos-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `sincos` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-sincos.c`
- Purpose/Key/Deps/Role/Risks: Sets `LIBMVEC_SINCOS=sincos` and includes sincos ABI harness; validates pointer-output vector call shape.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-sinh-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `sinh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-sinh-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `sinh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-sinh-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `sinh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-sinh.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double sinh` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-tan-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `tan` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-tan-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `tan` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-tan-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `tan` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-tan.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double tan` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-tanh-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for double `tanh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-tanh-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for double `tanh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-tanh-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for double `tanh` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-libmvec-tanh.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `double tanh` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-vlen2-wrappers.c`
- Purpose: Declares test-call wrappers for SSE (`__m128d`) vector libm symbols.
- Important symbols/config: `VECTOR_WRAPPER*` bindings to `_ZGVbN2*`; special `VECTOR_WRAPPER_fFF_2` for `sincos`.
- Dependencies: `test-double-vlen2.h`, `test-math-vector-sincos.h`, `<immintrin.h>`.
- Integration role: adapter layer used by generic vector test framework.
- Risks/study: symbol list drift against exported libmvec names can silently reduce coverage.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-vlen4-avx2-wrappers.c`
- Purpose/Key/Deps/Role/Risks: AVX2 double (`__m256d`) wrapper bindings to `_ZGVdN4*`; sets `VEC_SUFF _vlen4_avx2`, handles ILP32 `VEC_INT_TYPE`; role is AVX2 test adapter; risk is ABI mismatch for `sincos` integer-vector type.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-vlen4-avx2.h`
- Purpose/Key/Deps/Role/Risks: AVX2 test config header overriding `VEC_SUFF` and requiring AVX2 (`REQUIRE_AVX2`); depends on base `test-double-vlen4.h`; role is feature gate; risk is incorrect gate causing false skips/failures.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-vlen4-wrappers.c`
- Purpose/Key/Deps/Role/Risks: AVX double (`__m256d`) wrapper bindings to `_ZGVcN4*`; ILP32 branch changes `sincos` wrapper macro form; role is AVX test adapter; risk around ILP32-specific wrapper arity.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-vlen4.h`
- Purpose/Key/Deps/Role/Risks: AVX test config enabling `REQUIRE_AVX` over base `test-double-vlen4.h`; role is runtime feature filter.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-vlen8-wrappers.c`
- Purpose/Key/Deps/Role/Risks: AVX-512 double (`__m512d`) wrapper bindings to `_ZGVeN8*`; sets ILP32-specific `VEC_INT_TYPE`; role is AVX-512 adapter; risk is ABI drift in wide-vector symbols.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-double-vlen8.h`
- Purpose/Key/Deps/Role/Risks: AVX-512 test config requiring `AVX512F`; integration as feature gate for vlen8 tests.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-acosf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `acosf` ABI test; shared-body include model.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-acosf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `acosf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-acosf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `acosf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-acosf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float acosf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-acoshf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `acoshf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-acoshf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `acoshf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-acoshf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `acoshf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-acoshf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float acoshf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-asinf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `asinf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-asinf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `asinf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-asinf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `asinf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-asinf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float asinf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-asinhf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `asinhf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-asinhf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `asinhf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-asinhf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `asinhf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-asinhf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float asinhf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-atan2f-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `atan2f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-atan2f-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `atan2f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-atan2f-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `atan2f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-atan2f.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float atan2f` with arg2 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-atanf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `atanf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-atanf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `atanf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-atanf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `atanf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-atanf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float atanf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-atanhf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `atanhf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-atanhf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `atanhf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-atanhf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `atanhf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-atanhf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float atanhf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-cbrtf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `cbrtf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-cbrtf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `cbrtf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-cbrtf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `cbrtf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-cbrtf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float cbrtf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-cosf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `cosf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-cosf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `cosf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-cosf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `cosf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-cosf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float cosf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-coshf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `coshf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-coshf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `coshf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-coshf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `coshf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-coshf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float coshf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-erfcf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `erfcf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-erfcf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `erfcf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-erfcf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `erfcf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-erfcf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float erfcf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-erff-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `erff` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-erff-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `erff` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-erff-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `erff` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-erff.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float erff` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-exp10f-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `exp10f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-exp10f-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `exp10f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-exp10f-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `exp10f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-exp10f.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float exp10f` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-exp2f-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `exp2f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-exp2f-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `exp2f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-exp2f-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `exp2f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-exp2f.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float exp2f` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-expf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `expf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-expf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `expf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-expf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `expf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-expf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float expf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-expm1f-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `expm1f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-expm1f-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `expm1f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-expm1f-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `expm1f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-expm1f.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float expm1f` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-hypotf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `hypotf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-hypotf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `hypotf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-hypotf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `hypotf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-hypotf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float hypotf` with arg2 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-log10f-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `log10f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-log10f-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `log10f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-log10f-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `log10f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-log10f.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float log10f` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-log1pf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `log1pf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-log1pf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `log1pf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-log1pf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `log1pf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-log1pf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float log1pf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-log2f-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `log2f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-log2f-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `log2f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-log2f-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `log2f` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-log2f.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float log2f` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-logf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `logf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-logf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `logf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-logf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `logf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-logf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float logf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-powf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `powf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-powf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `powf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-powf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `powf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-powf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float powf` with arg2 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-sincosf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `sincosf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-sincosf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `sincosf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-sincosf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `sincosf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-sincosf.c`
- Purpose/Key/Deps/Role/Risks: Sets `LIBMVEC_SINCOS=sincosf` and includes sincos ABI harness; role is pointer-output ABI validation.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-sinf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `sinf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-sinf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `sinf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-sinf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `sinf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-sinf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float sinf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-sinhf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `sinhf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-sinhf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `sinhf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-sinhf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `sinhf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-sinhf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float sinhf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-tanf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `tanf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-tanf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `tanf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-tanf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `tanf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-tanf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float tanf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-tanhf-avx.c`
- Purpose/Key/Deps/Role/Risks: AVX include-stub for float `tanhf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-tanhf-avx2.c`
- Purpose/Key/Deps/Role/Risks: AVX2 include-stub for float `tanhf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-tanhf-avx512f.c`
- Purpose/Key/Deps/Role/Risks: AVX512F include-stub for float `tanhf` ABI test.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-libmvec-tanhf.c`
- Purpose/Key/Deps/Role/Risks: Macro body selecting `float tanhf` with arg1 ABI harness.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-vlen16-wrappers.c`
- Purpose: AVX-512 float (`__m512`) wrapper bindings for libmvec functions.
- Important symbols/config: `VECTOR_WRAPPER*` to `_ZGVeN16*`; ILP32 branch changes sincos wrapper form.
- Dependencies: `test-float-vlen16.h`, `test-math-vector-sincos.h`, intrinsics.
- Integration role: adapter mapping generic tests to concrete wide symbols.
- Risks/study: verify `sincosf` wrapper arity and pointer ABI under ILP32.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-vlen16.h`
- Purpose/Key/Deps/Role/Risks: AVX-512 float test config (`REQUIRE_AVX512F`) over base header; role is runtime gating.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-vlen4-wrappers.c`
- Purpose/Key/Deps/Role/Risks: SSE float (`__m128`) wrapper bindings to `_ZGVbN4*`; includes many 1/2-arg symbols and sincos wrappers; role is baseline float vector test adapter; risk is wrapper macro/symbol drift.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-vlen8-avx2-wrappers.c`
- Purpose/Key/Deps/Role/Risks: AVX2 float (`__m256`) bindings to `_ZGVdN8*`, with local `VECTOR_WRAPPER_fFF` handling note for `sincosf`; role is AVX2 adapter; risk is custom macro expectations for 3-pointer ABI.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-vlen8-avx2.h`
- Purpose/Key/Deps/Role/Risks: AVX2 float test config, sets `VEC_SUFF _vlen8_avx2` and `REQUIRE_AVX2`; role is feature and naming config.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-vlen8-wrappers.c`
- Purpose/Key/Deps/Role/Risks: AVX float (`__m256`) bindings to `_ZGVcN8*`; ILP32/LP64 choose different sincos wrapper macros; role as AVX adapter; risk is ABI-dependent wrapper selection.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-float-vlen8.h`
- Purpose/Key/Deps/Role/Risks: AVX float test config requiring AVX over base header; runtime gating role.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-libmvec-avx.c`
- Purpose/Key/Deps/Role/Risks: Defines `REQUIRE_AVX` then includes `test-vector-abi.h`; role is global AVX gate wrapper for ABI tests; risk minimal.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-libmvec-avx2.c`
- Purpose/Key/Deps/Role/Risks: Defines `REQUIRE_AVX2` then includes `test-vector-abi.h`; AVX2-gated entry.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-libmvec-avx512f.c`
- Purpose/Key/Deps/Role/Risks: Defines `REQUIRE_AVX512F` then includes `test-vector-abi.h`; AVX512F-gated entry.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-libmvec.c`
- Purpose/Key/Deps/Role/Risks: Ungated include of `test-vector-abi.h`; baseline ABI test runner.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-vector-abi-arg1.h`
- Purpose: Generic ABI test template for single-argument vectorizable math calls.
- Important symbols/config: `N=1000`, arrays `x/c`, OpenMP `#pragma omp simd`, function macro `LIBMVEC_FUNC`, explicit pointer to `support_test_main`.
- Dependencies: `<math.h>`, `support/test-driver.h`, macro definitions from including file.
- Integration role: instantiated by many per-function test TUs.
- Risks/study: validates call ABI/vectorization path, not numerical accuracy.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-vector-abi-arg2.h`
- Purpose/Key/Deps/Role/Risks: Two-argument variant of ABI template (`x/s/c`, `LIBMVEC_FUNC(s[i], c[i])`); same support-test-main linkage workaround; role is arg2 coverage; risk same “ABI-only” scope.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-vector-abi-sincos.h`
- Purpose/Key/Deps/Role/Risks: ABI template for `sincos/sincosf` pointer-output calls using pointer arrays and `#pragma omp simd`; role is validating special ABI form; risk is still no value verification.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/test-vector-abi.h`
- Purpose: Common test runner wrapper with CPU feature gating.
- Important symbols/config: `do_test()` checks `CPU_FEATURE_ACTIVE(AVX/AVX2/AVX512F)` based on `REQUIRE_*`; returns `EXIT_UNSUPPORTED` otherwise; includes `support/test-driver.c`.
- Dependencies: `<sys/platform/x86.h>`, `support/test-driver.h`.
- Integration role: shared harness for all ABI test instantiations.
- Risks/study: feature macro mismatches can incorrectly skip tests.

### `sources/base-system/glibc/sysdeps/x86_64/fpu/x86_64-math-asm.h`
- Purpose: Shared asm helper macros for x86_64 libm long-double underflow handling.
- Important symbols/config: `DEFINE_LDBL_MIN` and `LDBL_CHECK_FORCE_UFLOW_*` variants using x87 instructions and label `6464`.
- Dependencies: expected `MO` memory macro and PIC setup where needed.
- Integration role: reusable low-level exception/underflow forcing primitives.
- Risks/study: x87-state-sensitive code; verify assumptions when used in mixed SSE/x87 paths.

