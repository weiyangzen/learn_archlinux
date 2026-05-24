# Research: sources/gaming/vkd3d-proton/tests/shaders/sm_advanced/headers/vs_instance_input_nonuniform_workarounds.h

Source group: `group-018400-b10e736eb6ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `helper_lane_only_wave_ops_sm67.h`
- **Purpose:** Embeds a precompiled DXIL shader blob for the `helper_lane_only_wave_ops_sm67` advanced shader test case (likely SM 6.7-focused from filename).
- **Important symbols/config:**  
  - `helper_lane_only_wave_ops_sm67_code_dxil[]` (raw DXIL bytes)  
  - `helper_lane_only_wave_ops_sm67_dxil` (`D3D12_SHADER_BYTECODE` wrapper)  
  - `UNUSED_ARRAY_ATTR` macro for GCC/non-GCC compatibility
- **Dependencies:** `BYTE`, `D3D12_SHADER_BYTECODE`, C preprocessor, compiler attribute support.
- **Integration role:** Provides stable binary input for shader test execution without runtime compilation.
- **Risks:** Opaque binary is hard to review/diff; accidental stale blob vs intended HLSL source; platform/compiler attribute mismatch risk is low but present.
- **Study notes:** DXIL container markers (`DXBC`, `DXIL`, `HASH`, `ISG1`, `OSG1`, `PSV0`) indicate full signed metadata is embedded.

## `ps_barycentrics.h`
- **Purpose:** Precompiled pixel shader for barycentrics-related behavior testing.
- **Important symbols/config:**  
  - `ps_barycentrics_code_dxil[]`  
  - `ps_barycentrics_dxil`  
  - Signature strings include `SV_Barycentrics`, `SV_Position`, `SV_Target`, and `ATTR`.
- **Dependencies:** D3D12 bytecode types and test harness loader.
- **Integration role:** Validates pixel-stage barycentric input handling in advanced shader paths.
- **Risks:** Binary-only maintenance; semantic expectations (`SV_Barycentrics`) may drift if upstream shader source changes.
- **Study notes:** Input signature section is richer than simple position/target tests, consistent with interpolation-attribute validation.

## `ps_discard_atomic_loop.h`
- **Purpose:** Embeds pixel shader bytecode for discard + atomic-loop test scenario (inferred from filename).
- **Important symbols/config:**  
  - `ps_discard_atomic_loop_code_dxil[]`  
  - `ps_discard_atomic_loop_dxil`
- **Dependencies:** D3D12 shader bytecode runtime consumption.
- **Integration role:** Stress case for control flow + side effects in PS execution.
- **Risks:** Behavior sensitivity across drivers/backends; binary obscures exact control-flow details.
- **Study notes:** Contains standard DXIL container metadata sections and `SV_Position`/`SV_Target` signatures.

## `ps_fp16_native.h`
- **Purpose:** Pixel shader test blob for native FP16 handling path.
- **Important symbols/config:**  
  - `ps_fp16_native_code_dxil[]`  
  - `ps_fp16_native_dxil`
- **Dependencies:** D3D12 bytecode and advanced shader-capability test setup.
- **Integration role:** Baseline for hardware-native half precision behavior.
- **Risks:** Easy to confuse with nonnative variant; precision-path regressions may be subtle.
- **Study notes:** Pair this file with `ps_fp16_nonnative.h` when diagnosing FP16 result discrepancies.

## `ps_fp16_nonnative.h`
- **Purpose:** Pixel shader test blob for nonnative/emulated FP16 path.
- **Important symbols/config:**  
  - `ps_fp16_nonnative_code_dxil[]`  
  - `ps_fp16_nonnative_dxil`
- **Dependencies:** Same as native variant.
- **Integration role:** Comparison target against native FP16 behavior.
- **Risks:** Variant mix-up in test wiring can invalidate conclusions.
- **Study notes:** Intended for A/B coverage with `ps_fp16_native.h`; keep pair versions aligned.

## `ps_helper_lane_wave_ops_disabled.h`
- **Purpose:** Pixel shader blob for helper-lane wave-op behavior with wave ops disabled (as named).
- **Important symbols/config:**  
  - `ps_helper_lane_wave_ops_disabled_code_dxil[]`  
  - `ps_helper_lane_wave_ops_disabled_dxil`
- **Dependencies:** DXIL execution environment honoring wave-op related controls.
- **Integration role:** Negative/guard-path coverage for helper lane interaction.
- **Risks:** Backend differences in helper-lane semantics can cause fragile expectations.
- **Study notes:** Compare directly with enabled variant to isolate mode effects.

## `ps_helper_lane_wave_ops_enabled.h`
- **Purpose:** Pixel shader blob for helper-lane wave-op behavior with wave ops enabled.
- **Important symbols/config:**  
  - `ps_helper_lane_wave_ops_enabled_code_dxil[]`  
  - `ps_helper_lane_wave_ops_enabled_dxil`
- **Dependencies:** Same as disabled variant.
- **Integration role:** Positive path for wave-op helper-lane behavior.
- **Risks:** Small binary changes can represent major semantic shifts; difficult manual review.
- **Study notes:** A/B against disabled file is the key diagnostic method.

## `ps_sample_cmp_grad_bias.h`
- **Purpose:** Pixel shader blob for sampling path involving comparison, gradients, and bias (inferred from filename).
- **Important symbols/config:**  
  - `ps_sample_cmp_grad_bias_code_dxil[]`  
  - `ps_sample_cmp_grad_bias_dxil`  
  - Signature includes `TEXCOORD`.
- **Dependencies:** Texture/sampler-capable test setup and D3D12 bytecode consumption.
- **Integration role:** Exercises advanced sampling instruction variants in PS stage.
- **Risks:** Sampler-state coupling and precision differences across implementations.
- **Study notes:** Input signature indicates explicit texture coordinate input in this test.

## `vs_barycentrics.h`
- **Purpose:** Vertex shader blob paired with barycentrics pipeline tests.
- **Important symbols/config:**  
  - `vs_barycentrics_code_dxil[]`  
  - `vs_barycentrics_dxil`  
  - Signature strings include `POSITION` and `ATTR`.
- **Dependencies:** Vertex-stage DXIL execution and PS-side barycentric consumers.
- **Integration role:** Provides VS outputs feeding barycentric PS tests.
- **Risks:** VS/PS semantic mismatch can break tests in non-obvious ways.
- **Study notes:** Rich OSG/PSV metadata suggests multiple outputs used to drive interpolation cases.

## `vs_draw_args.h`
- **Purpose:** Vertex shader blob for draw-argument related behavior (inferred from name and visible semantics).
- **Important symbols/config:**  
  - `vs_draw_args_code_dxil[]`  
  - `vs_draw_args_dxil`  
  - Input semantics include `SV_VertexID` and `SV_InstanceID`.
- **Dependencies:** Draw-call argument plumbing in test harness.
- **Integration role:** Verifies vertex/instance ID handling paths.
- **Risks:** Easy false positives if draw topology/instance count setup is wrong.
- **Study notes:** This is a key fixture when debugging ID-derived indexing issues.

## `vs_fp16_native.h`
- **Purpose:** Vertex shader blob for native FP16 behavior path.
- **Important symbols/config:**  
  - `vs_fp16_native_code_dxil[]`  
  - `vs_fp16_native_dxil`
- **Dependencies:** Hardware/software support for native half operations.
- **Integration role:** VS-side FP16 baseline for advanced precision tests.
- **Risks:** Precision regressions may only appear on specific hardware classes.
- **Study notes:** Evaluate together with nonnative counterpart.

## `vs_fp16_nonnative.h`
- **Purpose:** Vertex shader blob for nonnative/emulated FP16 path.
- **Important symbols/config:**  
  - `vs_fp16_nonnative_code_dxil[]`  
  - `vs_fp16_nonnative_dxil`
- **Dependencies:** Same DXIL/test harness path as native file.
- **Integration role:** Comparison control for FP16 implementation strategy.
- **Risks:** Misconfigured test selection between native/nonnative variants.
- **Study notes:** Keep expected outputs split by mode to avoid conflating precision models.

## `vs_helper_lane_wave_ops.h`
- **Purpose:** Vertex shader blob for helper-lane wave-ops test path.
- **Important symbols/config:**  
  - `vs_helper_lane_wave_ops_code_dxil[]`  
  - `vs_helper_lane_wave_ops_dxil`
- **Dependencies:** Wave operation support and stage-appropriate emulation/backend handling.
- **Integration role:** VS fixture for helper-lane wave-op behavior coverage.
- **Risks:** Stage-specific wave-op semantics can differ from PS expectations.
- **Study notes:** Use alongside `ps_helper_lane_wave_ops_*` for full pipeline investigations.

## `vs_instance_input_nonuniform_workarounds.h`
- **Purpose:** Vertex shader blob for nonuniform instance-input workaround testing.
- **Important symbols/config:**  
  - `vs_instance_input_nonuniform_workarounds_code_dxil[]`  
  - `vs_instance_input_nonuniform_workarounds_dxil`  
  - Semantics include `PERVERTEX` and `PERINSTANCE`.
- **Dependencies:** Instancing input layout behavior and nonuniform index handling.
- **Integration role:** Regression fixture for tricky per-instance/per-vertex indexing cases.
- **Risks:** High sensitivity to input layout and binding order; opaque bytecode hampers fast auditing.
- **Study notes:** Strong candidate when diagnosing backend-specific instancing bugs.

## `vs_sample_cmp_grad_bias.h`
- **Purpose:** Vertex shader blob supporting sample/cmp/grad/bias pipeline tests (likely feeding TEXCOORD data).
- **Important symbols/config:**  
  - `vs_sample_cmp_grad_bias_code_dxil[]`  
  - `vs_sample_cmp_grad_bias_dxil`  
  - Output semantic includes `TEXCOORD`.
- **Dependencies:** Paired PS sampling tests and vertex output interpolation path.
- **Integration role:** Supplies coordinates/state needed by sampling-heavy pixel shader tests.
- **Risks:** VS/PS linkage mistakes can appear as sampling bugs.
- **Study notes:** Treat with `ps_sample_cmp_grad_bias.h` as a coupled test pair.

---

### Cross-file pattern notes
- All files use the same embedding pattern: raw `BYTE` array + `D3D12_SHADER_BYTECODE` wrapper + temporary `UNUSED_ARRAY_ATTR`.
- These are binary fixtures, likely generated artifacts; primary maintenance risk is source-to-binary drift.
- Best verification method is regenerating from canonical shader sources and comparing hashes/size plus test outcomes.

