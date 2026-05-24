# Research: sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/cs_denorm_fp16_fp64_fp32_preserve.h

Source group: `group-018394-c580d24c15fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `cs_64bit_atomics.h`
- **Purpose:** Embedded DXIL blob for a compute-shader test variant named `cs_64bit_atomics` (inferred from symbol/file name).
- **Important symbols/config:** `cs_64bit_atomics_code_dxil[]`, wrapper `cs_64bit_atomics_dxil`; `UNUSED_ARRAY_ATTR` macro gated by `__GNUC__`.
- **Dependencies:** `BYTE`, `D3D12_SHADER_BYTECODE`, preprocessor/compiler support.
- **Integration role:** Lets tests load precompiled shader bytecode directly (no runtime HLSL compile step).
- **Risks/study notes:** Opaque binary; behavior must be validated via runtime tests/disassembly, not source review.

## `cs_64bit_atomics_shared.h`
- **Purpose:** Precompiled DXIL for a shared-memory 64-bit atomics test variant (inferred from `_shared`).
- **Important symbols/config:** `cs_64bit_atomics_shared_code_dxil[]`, `cs_64bit_atomics_shared_dxil`, GCC unused attribute shim.
- **Dependencies:** Same D3D12 type dependencies as other headers.
- **Integration role:** Separate fixture for the shared-memory path in atomics coverage.
- **Risks/study notes:** Variant proliferation can drift from expected semantics if regeneration/disassembly checks are not maintained.

## `cs_64bit_atomics_typed.h`
- **Purpose:** DXIL blob for typed-resource 64-bit atomics test variant (inferred from `_typed`).
- **Important symbols/config:** `cs_64bit_atomics_typed_code_dxil[]`, `cs_64bit_atomics_typed_dxil`.
- **Dependencies:** `BYTE`, `D3D12_SHADER_BYTECODE`, compiler macros.
- **Integration role:** Complements raw/shared variants to exercise typed atomic behavior.
- **Risks/study notes:** Compiled-only artifact; typed-format assumptions should be cross-checked in test expectations.

## `cs_ags_float8_conversion.h`
- **Purpose:** Precompiled DXIL for an AGS-related float8 conversion compute test (inferred from file name).
- **Important symbols/config:** `cs_ags_float8_conversion_code_dxil[]`, `cs_ags_float8_conversion_dxil`.
- **Dependencies:** D3D12 bytecode struct/types and compiler macros.
- **Integration role:** Provides a reproducible binary for vendor/extension conversion behavior testing.
- **Risks/study notes:** Vendor-specific paths can be brittle; keep binary/source provenance documented.

## `cs_cbv_layout_legacy_uint16.h`
- **Purpose:** DXIL for CBV layout test targeting legacy layout behavior with `uint16` payloads.
- **Important symbols/config:** `cs_cbv_layout_legacy_uint16_code_dxil[]`, `cs_cbv_layout_legacy_uint16_dxil`.
- **Dependencies:** Core D3D12 shader-bytecode declarations.
- **Integration role:** Legacy-layout fixture used to compare layout interpretation.
- **Risks/study notes:** Legacy/modern split implies ABI-sensitive checks; mismatch risks are high if test-side packing assumptions change.

## `cs_cbv_layout_legacy_uint64.h`
- **Purpose:** Legacy CBV layout variant using `uint64` data.
- **Important symbols/config:** `cs_cbv_layout_legacy_uint64_code_dxil[]`, `cs_cbv_layout_legacy_uint64_dxil`.
- **Dependencies:** Standard bytecode wrapper dependencies.
- **Integration role:** Extends legacy layout coverage to 64-bit element handling.
- **Risks/study notes:** 64-bit alignment/padding issues are common failure points; requires precise validation.

## `cs_cbv_layout_modern_uint16.h`
- **Purpose:** Modern CBV layout variant for `uint16`.
- **Important symbols/config:** `cs_cbv_layout_modern_uint16_code_dxil[]`, `cs_cbv_layout_modern_uint16_dxil`.
- **Dependencies:** `BYTE`, `D3D12_SHADER_BYTECODE`, preprocessor macros.
- **Integration role:** Baseline for “modern” layout path; likely compared against legacy outputs.
- **Risks/study notes:** If runtime chooses wrong layout mode, this fixture may silently validate the wrong path.

## `cs_cbv_layout_modern_uint32.h`
- **Purpose:** Modern CBV layout test shader with `uint32`-oriented data.
- **Important symbols/config:** `cs_cbv_layout_modern_uint32_code_dxil[]`, `cs_cbv_layout_modern_uint32_dxil`.
- **Dependencies:** Same shared D3D12/test infrastructure.
- **Integration role:** Mid-width scalar layout coverage in modern path.
- **Risks/study notes:** Binary is review-unfriendly; rely on deterministic golden-output tests.

## `cs_cbv_layout_modern_uint64.h`
- **Purpose:** Modern CBV layout variant for 64-bit values.
- **Important symbols/config:** `cs_cbv_layout_modern_uint64_code_dxil[]`, `cs_cbv_layout_modern_uint64_dxil`.
- **Dependencies:** D3D12 bytecode types/macros.
- **Integration role:** Completes modern layout matrix for larger scalar widths.
- **Risks/study notes:** 64-bit layout validation should include edge-case offsets/strides.

## `cs_denorm_fp16_fp32_any.h`
- **Purpose:** Denormal-handling test shader for FP16/FP32 with “any” mode (inferred from name).
- **Important symbols/config:** `cs_denorm_fp16_fp32_any_code_dxil[]`, `cs_denorm_fp16_fp32_any_dxil`.
- **Dependencies:** Standard bytecode embedding pattern.
- **Integration role:** One mode in denorm policy matrix (any/ftz/preserve).
- **Risks/study notes:** Mode semantics are encoded in binary; keep mode mapping documented in tests.

## `cs_denorm_fp16_fp32_ftz.h`
- **Purpose:** FP16/FP32 denorm test shader for FTZ (flush-to-zero) mode.
- **Important symbols/config:** `cs_denorm_fp16_fp32_ftz_code_dxil[]`, `cs_denorm_fp16_fp32_ftz_dxil`.
- **Dependencies:** Same header-level dependencies.
- **Integration role:** FTZ-specific fixture for denorm behavior assertions.
- **Risks/study notes:** Hardware/driver FTZ differences can cause platform-specific failures.

## `cs_denorm_fp16_fp32_preserve.h`
- **Purpose:** FP16/FP32 denorm test shader for preserve mode.
- **Important symbols/config:** `cs_denorm_fp16_fp32_preserve_code_dxil[]`, `cs_denorm_fp16_fp32_preserve_dxil`.
- **Dependencies:** D3D12 bytecode wrapper types.
- **Integration role:** Preserve counterpart to FTZ/any, enabling policy comparison.
- **Risks/study notes:** Precision-sensitive checks should account for deterministic tolerance rules.

## `cs_denorm_fp16_fp64_fp32_any.h`
- **Purpose:** Denorm test covering FP16/FP64/FP32 in “any” mode.
- **Important symbols/config:** `cs_denorm_fp16_fp64_fp32_any_code_dxil[]`, `cs_denorm_fp16_fp64_fp32_any_dxil`.
- **Dependencies:** Same common embedding infrastructure.
- **Integration role:** Multi-precision denorm policy coverage.
- **Risks/study notes:** FP64 introduces additional capability/driver variance concerns.

## `cs_denorm_fp16_fp64_fp32_ftz.h`
- **Purpose:** Multi-precision denorm FTZ variant.
- **Important symbols/config:** `cs_denorm_fp16_fp64_fp32_ftz_code_dxil[]`, `cs_denorm_fp16_fp64_fp32_ftz_dxil`.
- **Dependencies:** Standard.
- **Integration role:** FTZ path for combined FP16/32/64 policy testing.
- **Risks/study notes:** Platform differences in FP64 FTZ behavior can make failures non-uniform.

## `cs_denorm_fp16_fp64_fp32_preserve.h`
- **Purpose:** Multi-precision denorm preserve variant.
- **Important symbols/config:** `cs_denorm_fp16_fp64_fp32_preserve_code_dxil[]`, `cs_denorm_fp16_fp64_fp32_preserve_dxil`.
- **Dependencies:** Standard D3D12 bytecode types.
- **Integration role:** Preserve-mode anchor for three-precision denorm matrix.
- **Risks/study notes:** Hard to audit intent from blob alone; preserve-mode source artifacts should be traceable.

## `cs_denorm_fp64_fp32_any.h`
- **Purpose:** Denorm test for FP64+FP32 in “any” mode.
- **Important symbols/config:** `cs_denorm_fp64_fp32_any_code_dxil[]`, `cs_denorm_fp64_fp32_any_dxil`.
- **Dependencies:** Common D3D12 embedding primitives.
- **Integration role:** Narrower multi-precision subset variant.
- **Risks/study notes:** FP64 path availability should be asserted before result comparison.

## `cs_denorm_fp64_fp32_any_dxbc.h`
- **Purpose:** Legacy DXBC version of `fp64_fp32_any` denorm shader.
- **Important symbols/config:** Uses `DWORD` array `cs_denorm_fp64_fp32_any_dxbc_code_dxbc[]`; wrapper `cs_denorm_fp64_fp32_any_dxbc_dxbc`.
- **Dependencies:** `DWORD`, `D3D12_SHADER_BYTECODE`; DXBC consumer support.
- **Integration role:** Compatibility/legacy backend coverage alongside DXIL variant.
- **Risks/study notes:** DXBC and DXIL parity issues can hide backend regressions; maintain explicit cross-check tests.

## `cs_denorm_fp64_fp32_ftz.h`
- **Purpose:** FP64+FP32 denorm FTZ mode shader.
- **Important symbols/config:** `cs_denorm_fp64_fp32_ftz_code_dxil[]`, `cs_denorm_fp64_fp32_ftz_dxil`.
- **Dependencies:** Standard D3D12 bytecode wrappers.
- **Integration role:** FTZ branch in FP64/FP32 denorm matrix.
- **Risks/study notes:** FTZ expectations must be clearly encoded in numeric assertions to avoid false positives.

## `cs_denorm_fp64_fp32_preserve.h`
- **Purpose:** FP64+FP32 denorm preserve mode shader.
- **Important symbols/config:** `cs_denorm_fp64_fp32_preserve_code_dxil[]`, `cs_denorm_fp64_fp32_preserve_dxil`.
- **Dependencies:** Same shared type/macro dependencies.
- **Integration role:** Preserve branch for FP64/FP32 denorm validation.
- **Risks/study notes:** Precision edge-cases are likely near subnormal boundaries; add targeted boundary-value checks.

## `cs_denorm_ftz.h`
- **Purpose:** General denorm FTZ test variant (not explicitly precision-qualified in file name).
- **Important symbols/config:** `cs_denorm_ftz_code_dxil[]`, `cs_denorm_ftz_dxil`.
- **Dependencies:** D3D12 bytecode wrapper pattern.
- **Integration role:** Broader FTZ fixture likely used where precision-specific variants are unnecessary.
- **Risks/study notes:** Ambiguous naming vs specialized files; test harness should make selected precision scope explicit.

## `cs_denorm_preserve.h`
- **Purpose:** General denorm preserve test variant.
- **Important symbols/config:** `cs_denorm_preserve_code_dxil[]`, `cs_denorm_preserve_dxil`.
- **Dependencies:** Same as other DXIL headers.
- **Integration role:** Preserve-mode counterpart to `cs_denorm_ftz.h`.
- **Risks/study notes:** Naming overlap with specialized preserve files can confuse coverage mapping; keep matrix documentation close to harness logic.

