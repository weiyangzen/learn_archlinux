# Research: sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/ps_depth_stencil_layout.h

Source group: `group-018367-f526785b78c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/cs_load_depth.h`
- **Purpose:** Embedded compute shader bytecode for depth-plane load tests.
- **Important symbols/config:** `cs_load_depth_code_dxbc[]`, `cs_load_depth_dxbc`; DXBC blob only.
- **Dependencies:** `DWORD`, `D3D12_SHADER_BYTECODE`, GCC-only `__attribute__((unused))` guard macro.
- **Integration role:** Included by depth/stencil test code to create a CS pipeline without runtime compilation.
- **Risks:** Opaque binary; hard to review/regenerate; behavior tied to compiler/runtime compatibility.
- **Study notes:** Very close to `cs_load_stencil`; key differences are resource/component selection fields.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/cs_load_stencil.h`
- **Purpose:** Embedded compute shader bytecode for stencil-plane load tests.
- **Important symbols/config:** `cs_load_stencil_code_dxbc[]`, `cs_load_stencil_dxbc`.
- **Dependencies:** Same type/macro dependencies as other headers in this folder.
- **Integration role:** Paired with depth variant to validate aspect-specific loads in CS path.
- **Risks:** Binary-only maintenance; stencil format/aspect handling can be backend-sensitive.
- **Study notes:** Compare side-by-side with `cs_load_depth` to isolate depth vs stencil access encoding.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/ps_depth_bias_behaviour.h`
- **Purpose:** Pixel shader used by depth-bias behavior tests.
- **Important symbols/config:** `ps_depth_bias_behaviour_code_dxbc[]`, `ps_depth_bias_behaviour_dxbc`; visible `SV_Position` input and `SV_Target` output signatures.
- **Dependencies:** D3D12 shader bytecode wrapper, compiler-specific unused-attribute shim.
- **Integration role:** Works with depth-bias VS/tests to observe raster/depth bias effects at PS output.
- **Risks:** Precision-sensitive expectations across drivers/hardware.
- **Study notes:** Small shader footprint suggests minimal logic intended to expose bias effects clearly.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/ps_depth_clip.h`
- **Purpose:** Pixel shader for depth clipping/depth export behavior.
- **Important symbols/config:** `ps_depth_clip_code_dxbc[]`, `ps_depth_clip_dxbc`; output signature includes `SV_Target` and `SV_Depth`.
- **Dependencies:** Standard DXBC-in-header pattern.
- **Integration role:** Used to verify clipping and explicit depth write interactions.
- **Risks:** Depth clip conventions and precision can differ between implementations.
- **Study notes:** Presence of explicit `SV_Depth` is the key test lever.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/ps_depth_compare.h`
- **Purpose:** Pixel shader for depth-compare sampling scenarios.
- **Important symbols/config:** `ps_depth_compare_code_dxbc[]`, `ps_depth_compare_dxbc`; contains texture/sampler declarations and comparison-style arithmetic.
- **Dependencies:** D3D12 bytecode container types.
- **Integration role:** Exercises depth sampling/comparison path in PS stage.
- **Risks:** Compare op semantics and filtering precision may vary subtly by backend.
- **Study notes:** Name + resource declarations indicate this is a compare-focused variant, not simple load.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/ps_depth_stencil_layout.h`
- **Purpose:** Minimal pixel shader for layout-focused depth/stencil tests.
- **Important symbols/config:** `ps_depth_stencil_layout_code_dxbc[]`, `ps_depth_stencil_layout_dxbc`; tiny DXBC body.
- **Dependencies:** Common wrapper/macro pattern.
- **Integration role:** Keeps PS behavior near-noop so tests can focus on attachment/layout handling.
- **Risks:** Extremely minimal shader can hide bugs that only appear under richer shader behavior.
- **Study notes:** Good baseline shader for isolating pipeline/state transitions.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/ps_early_depth_stencil.h`
- **Purpose:** Pixel shader targeting early depth/stencil execution behavior.
- **Important symbols/config:** `ps_early_depth_stencil_code_dxbc[]`, `ps_early_depth_stencil_dxbc`; DXBC flags indicate early-depth-stencil intent.
- **Dependencies:** Standard bytecode wrapper.
- **Integration role:** Used where tests need to confirm early DS interaction with PS.
- **Risks:** Early/late depth execution can be implementation-dependent under some states.
- **Study notes:** Keep paired state setup in mind; shader alone does not define full early-z behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/ps_front_back.h`
- **Purpose:** Pixel shader for front/back-face semantic validation.
- **Important symbols/config:** `ps_front_back_code_dxbc[]`, `ps_front_back_dxbc`; input signature includes `SV_IsFrontFace`.
- **Dependencies:** D3D12 shader bytecode structs/macros.
- **Integration role:** Verifies face orientation propagation to PS and conditional color/output logic.
- **Risks:** Winding/cull-state mismatches can make failures look like shader bugs.
- **Study notes:** This is a semantic plumbing test more than a math test.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/ps_load_depth.h`
- **Purpose:** Pixel shader variant that loads depth data and outputs test-visible value.
- **Important symbols/config:** `ps_load_depth_code_dxbc[]`, `ps_load_depth_dxbc`; `SV_Position` in, `SV_Target` out.
- **Dependencies:** Common D3D12 bytecode types.
- **Integration role:** PS-stage depth read validation (complements CS load shader).
- **Risks:** Coordinate conversion and format swizzle issues are common failure points.
- **Study notes:** Compare with `ps_load_stencil` for aspect-specific differences.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/ps_load_stencil.h`
- **Purpose:** Pixel shader for stencil-plane load/readback behavior.
- **Important symbols/config:** `ps_load_stencil_code_dxbc[]`, `ps_load_stencil_dxbc`.
- **Dependencies:** Same as other shader headers.
- **Integration role:** Tests stencil aspect reads through PS path.
- **Risks:** Stencil-as-texture access rules are easy to mishandle across APIs.
- **Study notes:** Similar structure to depth load shader with stencil-specific resource selection.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/ps_read_only_depth.h`
- **Purpose:** Pixel shader used in read-only depth scenarios.
- **Important symbols/config:** `ps_read_only_depth_code_dxbc[]`, `ps_read_only_depth_dxbc`; simple input/output signature.
- **Dependencies:** D3D12 bytecode wrapper types.
- **Integration role:** Validates read path when depth attachment is read-only.
- **Risks:** Driver/backend may optimize differently in read-only DS modes.
- **Study notes:** Compact shader helps attribute failures to state handling, not shader complexity.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/ps_sample_depth.h`
- **Purpose:** Pixel shader for sampled depth texture reads.
- **Important symbols/config:** `ps_sample_depth_code_dxbc[]`, `ps_sample_depth_dxbc`; contains sampler + depth resource usage.
- **Dependencies:** Standard shader header dependencies.
- **Integration role:** Exercises depth sampling pipeline (not raw load).
- **Risks:** Sampling precision, LOD, and normalization behavior can vary.
- **Study notes:** Distinct from `ps_load_depth`: this path is sample-based.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/ps_sample_depth_stencil.h`
- **Purpose:** Pixel shader combining depth and stencil sampling/reads.
- **Important symbols/config:** `ps_sample_depth_stencil_code_dxbc[]`, `ps_sample_depth_stencil_dxbc`; larger blob with two resource declarations (depth + stencil aspects).
- **Dependencies:** D3D12 bytecode wrappers.
- **Integration role:** Joint depth/stencil read validation in one PS program.
- **Risks:** Aspect coordination bugs (binding order, swizzle, conversion) are likely here.
- **Study notes:** Best candidate when debugging mixed-aspect regressions.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/ps_sample_stencil.h`
- **Purpose:** Pixel shader for stencil sampling/read path.
- **Important symbols/config:** `ps_sample_stencil_code_dxbc[]`, `ps_sample_stencil_dxbc`.
- **Dependencies:** Common shader header types/macros.
- **Integration role:** Complements depth-sampling tests with stencil-specific checks.
- **Risks:** Stencil normalization/bit interpretation issues can cause subtle mismatches.
- **Study notes:** Compare against `ps_sample_depth` to isolate stencil-only behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/ps_stencil_export.h`
- **Purpose:** Shader(s) for exporting `SV_StencilRef` from PS.
- **Important symbols/config:** Contains both `ps_stencil_export_dxbc` and `ps_stencil_export_dxil`; output signature explicitly includes `SV_StencilRef`.
- **Dependencies:** `DWORD` and `BYTE` arrays, `D3D12_SHADER_BYTECODE`, unused-attr macro.
- **Integration role:** Critical coverage for stencil-reference export in both legacy DXBC and DXIL pipelines.
- **Risks:** Dual blobs can drift semantically if regenerated independently.
- **Study notes:** This file is unique in this group because it carries both IR formats.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/ps_stencil_export_load.h`
- **Purpose:** Pixel shader that reads/loads stencil-related data for export/load test flow.
- **Important symbols/config:** `ps_stencil_export_load_code_dxbc[]`, `ps_stencil_export_load_dxbc`.
- **Dependencies:** Standard bytecode wrapper pattern.
- **Integration role:** Likely companion to stencil export tests, validating readback/consumption path.
- **Risks:** Distinguishing exported stencil ref vs sampled stencil value can be error-prone.
- **Study notes:** Naming suggests “export then load” scenario coupling.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/vs_constant_depth.h`
- **Purpose:** Vertex shader that procedurally emits geometry with fixed/controlled depth behavior.
- **Important symbols/config:** `vs_constant_depth_code_dxbc[]`, `vs_constant_depth_dxbc`; uses `SV_VertexID` input and writes `SV_Position`.
- **Dependencies:** Same D3D12 shader bytecode wrapping.
- **Integration role:** Feeds PS depth tests with deterministic clip-space coordinates/depth.
- **Risks:** Small changes in VS-generated positions can invalidate many downstream expectations.
- **Study notes:** Procedural generation avoids vertex buffers, reducing test harness variance.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/vs_depth_bias_behaviour.h`
- **Purpose:** Vertex shader tailored for depth-bias behavior coverage.
- **Important symbols/config:** `vs_depth_bias_behaviour_code_dxbc[]`, `vs_depth_bias_behaviour_dxbc`; `SV_VertexID`-driven math with bias-related constants.
- **Dependencies:** D3D12 bytecode wrapper types.
- **Integration role:** Provides geometry/depth gradients that make bias effects observable in PS.
- **Risks:** Bias sensitivity amplifies precision and rasterization rule differences.
- **Study notes:** Must be interpreted together with `ps_depth_bias_behaviour`.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/vs_depth_stencil_layout.h`
- **Purpose:** Vertex shader for depth/stencil layout and fullscreen primitive setup tests.
- **Important symbols/config:** `vs_depth_stencil_layout_code_dxbc[]`, `vs_depth_stencil_layout_dxbc`; `SV_VertexID` logic emits clip-space positions (includes `-1`/`3` style fullscreen-triangle coordinates).
- **Dependencies:** Standard wrapper/macro dependencies.
- **Integration role:** Generates predictable raster coverage while layout/state behavior is under test.
- **Risks:** Control-flow-heavy DXBC is harder to audit manually; procedural topology assumptions matter.
- **Study notes:** This is one of the more complex VS blobs in the set.

### `sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/headers/vs_passthrough.h`
- **Purpose:** Basic passthrough vertex shader.
- **Important symbols/config:** `vs_passthrough_code_dxbc[]`, `vs_passthrough_dxbc`; input `POSITION` forwarded to `SV_Position`.
- **Dependencies:** Standard D3D12 bytecode header pattern.
- **Integration role:** Baseline VS for tests that should not depend on VS-side transforms.
- **Risks:** Low; mainly sensitive to input layout/semantic binding mismatches.
- **Study notes:** Useful control shader when isolating PS/depth-stencil behavior.

