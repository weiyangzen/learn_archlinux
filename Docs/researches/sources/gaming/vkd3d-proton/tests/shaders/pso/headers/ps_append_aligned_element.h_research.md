# Research: sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_append_aligned_element.h

Source group: `group-018377-224542b4679c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/hs_topology_line.h`
- **Purpose:** Precompiled hull-shader blob for a line-topology tessellation PSO test path.
- **Important symbols/config:** `hs_topology_line_code_dxbc[]`, `hs_topology_line_code_dxil[]`, and wrapped bytecodes `hs_topology_line_dxbc` / `hs_topology_line_dxil`; embedded semantics include `SV_Position` and `SV_TessFactor`.
- **Dependencies/integration:** Uses `DWORD`, `BYTE`, `D3D12_SHADER_BYTECODE`; consumed by PSO tests that switch DXBC vs DXIL.
- **Risks/study notes:** Opaque blob; easy to desync from intended HLSL behavior. Disassemble when debugging topology/tessfactor linkage.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/hs_topology_point.h`
- **Purpose:** Hull-shader fixture for point-topology tessellation-related PSO validation.
- **Important symbols/config:** `hs_topology_point_code_dxbc[]`, `hs_topology_point_code_dxil[]`, `hs_topology_point_dxbc`, `hs_topology_point_dxil`; includes `SV_TessFactor` and `SV_InsideTessFactor` metadata.
- **Dependencies/integration:** Same D3D12 bytecode wrapper pattern, compiled-in for deterministic shader inputs in tests.
- **Risks/study notes:** Signature expectations are embedded, not readable source; mismatches surface late at PSO creation/runtime.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/hs_topology_triangle.h`
- **Purpose:** Hull-shader fixture for triangle-topology tessellation PSO coverage.
- **Important symbols/config:** `hs_topology_triangle_code_dxbc[]`, `hs_topology_triangle_code_dxil[]`, and wrapper structs; semantics show tessfactor/inside-tessfactor outputs.
- **Dependencies/integration:** Included by shader/PSO tests to probe topology-dependent behavior without runtime compilation.
- **Risks/study notes:** Very similar shape to point variant; accidental blob swap is hard to detect without disassembly.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ms_mismatch.h`
- **Purpose:** Mesh-shader mismatch test fixture (DXIL-only) for PSO validation failures/edge cases.
- **Important symbols/config:** `ms_mismatch_code_dxil[]`, `ms_mismatch_dxil`; embedded semantics include `SV_Position` and `ARG`-style custom linkage.
- **Dependencies/integration:** Relies on DXIL mesh-shader support; used in negative/compatibility test cases.
- **Risks/study notes:** Mesh-shader validation rules are strict and evolving; keep test intent documented externally.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ms_mismatch_min16float.h`
- **Purpose:** Mesh-shader mismatch variant focused on `min16float`/precision-class signature behavior.
- **Important symbols/config:** `ms_mismatch_min16float_code_dxil[]`, `ms_mismatch_min16float_dxil`; same semantic layout family as `ms_mismatch` with precision-sensitive metadata.
- **Dependencies/integration:** DXIL + D3D12 shader model features for min-precision handling.
- **Risks/study notes:** Precision-class mismatches can be driver-sensitive; good candidate for cross-vendor regression checks.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ms_mismatch_primid.h`
- **Purpose:** Mesh-shader mismatch case involving primitive ID propagation.
- **Important symbols/config:** `ms_mismatch_primid_code_dxil[]`, `ms_mismatch_primid_dxil`; includes `SV_PrimitiveID` in signature metadata.
- **Dependencies/integration:** Used to validate PSO/linkage behavior when primitive-id expectations differ.
- **Risks/study notes:** Primitive-id semantics are stage/feature dependent; failures can look like generic linkage errors.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ms_view_id_passthrough.h`
- **Purpose:** Mesh-shader fixture for view-id passthrough/multiview-related linkage.
- **Important symbols/config:** `ms_view_id_passthrough_code_dxil[]`, `ms_view_id_passthrough_dxil`; semantic string includes `UV_VIEWID`.
- **Dependencies/integration:** DXIL-only path; likely exercised in multiview PSO validation.
- **Risks/study notes:** View-id handling is easy to regress when changing signature packing or system-value handling.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_append_aligned_element.h`
- **Purpose:** Pixel-shader fixture for input/signature packing cases tied to “append aligned element” style vertex layout usage.
- **Important symbols/config:** `ps_append_aligned_element_code_dxbc[]`, `ps_append_aligned_element_dxbc`; semantics include `SV_Position`, `COLOR`, output `SV_Target`.
- **Dependencies/integration:** DXBC-only fixture; used by PSO tests stressing interstage element alignment.
- **Risks/study notes:** No DXIL companion here; test coverage differs by backend path.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_atoc.h`
- **Purpose:** Pixel-shader fixture for alpha-to-coverage (ATOC) behavior.
- **Important symbols/config:** `ps_atoc_code_dxbc[]`, `ps_atoc_code_dxil[]`, wrappers `ps_atoc_dxbc` / `ps_atoc_dxil`; outputs `SV_Target`.
- **Dependencies/integration:** Used in PSO blend/raster state tests where alpha output affects sample coverage.
- **Risks/study notes:** ATOC interactions can vary with MSAA/sample state; shader-only inspection may be insufficient.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_count_samples.h`
- **Purpose:** Pixel-shader fixture likely used to validate MSAA/sample-count-dependent shader behavior.
- **Important symbols/config:** `ps_count_samples_code_dxbc[]`, `ps_count_samples_dxbc`; complex DXBC instruction stream suggests per-sample/control-flow logic.
- **Dependencies/integration:** DXBC-only test asset for PSO/sample-state scenarios.
- **Risks/study notes:** Without source HLSL, intended math/loop semantics are hard to audit; disassembly recommended.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_create_pso.h`
- **Purpose:** Minimal pixel shader for basic PSO creation sanity checks.
- **Important symbols/config:** `ps_create_pso_code_dxbc[]`, `ps_create_pso_dxbc`; tiny shader returning constant target color.
- **Dependencies/integration:** Simple known-good fixture to isolate non-shader PSO setup issues.
- **Risks/study notes:** Very low complexity; useful as baseline control in failing PSO suites.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_dual_source.h`
- **Purpose:** Pixel shader for dual-source blending validation (multiple outputs to target slots).
- **Important symbols/config:** `ps_dual_source_code_dxbc[]`, `ps_dual_source_code_dxil[]`, `ps_dual_source_dxbc` / `ps_dual_source_dxil`; output signature includes multiple `SV_Target` entries.
- **Dependencies/integration:** Exercises blend-state constraints specific to dual-source modes.
- **Risks/study notes:** Dual-source rules are strict (RT count/format/blend-mode combos); easy source of PSO creation failures.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_dual_source_3rt.h`
- **Purpose:** Dual-source-related pixel shader variant with 3 render-target outputs for boundary-condition testing.
- **Important symbols/config:** `ps_dual_source_3rt_code_dxbc[]`, `ps_dual_source_3rt_code_dxil[]`, wrapper bytecodes; three `SV_Target` outputs appear in signatures.
- **Dependencies/integration:** Used to test legality/behavior when dual-source-style outputs coexist with extra RT outputs.
- **Risks/study notes:** High chance of API-rule mismatches; keep expected pass/fail semantics explicit in test harness.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_export_coverage.h`
- **Purpose:** Pixel shader that exports explicit sample coverage.
- **Important symbols/config:** `ps_export_coverage_code_dxbc[]`, `ps_export_coverage_code_dxil[]`, wrappers; output semantics include `SV_Target` and `SV_Coverage`.
- **Dependencies/integration:** Couples shader output signature with raster/sample pipeline state tests.
- **Risks/study notes:** Coverage export interacts with MSAA/sample mask rules; backend differences can be subtle.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_integer_blending.h`
- **Purpose:** Pixel shader fixture for integer render-target blending/validation.
- **Important symbols/config:** `ps_integer_blending_code_dxbc[]`, `ps_integer_blending_dxbc`; outputs integer-like constant to `SV_Target`.
- **Dependencies/integration:** Used with integer RT formats and blend-state compatibility checks.
- **Risks/study notes:** Integer blend support/constraints differ from float blend paths; format mismatch errors are common.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_integer_blending_no_rt.h`
- **Purpose:** Minimal pixel shader/no-RT-output edge case for integer blending or null-RT PSO setup.
- **Important symbols/config:** `ps_integer_blending_no_rt_code_dxbc[]`, `ps_integer_blending_no_rt_dxbc`; effectively empty output signature.
- **Dependencies/integration:** Negative/edge fixture for PSO validation when no render target is bound.
- **Risks/study notes:** Can trigger API-path-specific validation branches; good for coverage but brittle across implementations.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_interstage.h`
- **Purpose:** Pixel shader for interstage linkage/packing tests (multiple TEXCOORD-style inputs).
- **Important symbols/config:** `ps_interstage_code_dxbc[]`, `ps_interstage_dxbc`; many input semantics/masks and combined output computation.
- **Dependencies/integration:** Validates VS->PS signature mapping, component masks, and interpolation packing.
- **Risks/study notes:** High coupling to preceding stage signatures; failures often surface as opaque “signature mismatch.”

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_line_raster.h`
- **Purpose:** Pixel shader fixture for line rasterization test paths.
- **Important symbols/config:** `ps_line_raster_code_dxbc[]`, `ps_line_raster_dxbc`; constant `SV_Target` output with simple channel values.
- **Dependencies/integration:** Paired with line topology/raster state PSO configs.
- **Risks/study notes:** Simple shader; most failures likely from raster state/topology rather than shader logic.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_1.h`
- **Purpose:** Deliberate PS signature mismatch fixture (variant 1), DXIL-only.
- **Important symbols/config:** `ps_mismatch_1_code_dxil[]`, `ps_mismatch_1_dxil`; input signature includes `SV_Position` and `ARG`-style semantics.
- **Dependencies/integration:** Used in negative PSO/linkage tests expecting validation errors.
- **Risks/study notes:** Intent is in binary metadata, not source comments; easy to lose rationale without external mapping.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_10.h`
- **Purpose:** Mismatch variant including front-face/system-value participation.
- **Important symbols/config:** `ps_mismatch_10_code_dxil[]`, `ps_mismatch_10_dxil`; contains `SV_IsFrontFace` in signature metadata.
- **Dependencies/integration:** Tests system-value linkage validation in PSO creation.
- **Risks/study notes:** System-value semantic mismatches can masquerade as generic signature/type errors.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_2.h`
- **Purpose:** Mismatch variant with custom semantic naming differences.
- **Important symbols/config:** `ps_mismatch_2_code_dxil[]`, `ps_mismatch_2_dxil`; includes custom semantic string (`FROG`) in input metadata.
- **Dependencies/integration:** Negative-case fixture for semantic-name/location compatibility checks.
- **Risks/study notes:** Custom semantic mismatches are hard to diagnose if test harness doesn’t print reflected signatures.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_3.h`
- **Purpose:** Another DXIL PS mismatch profile targeting different mask/type/linkage combinations.
- **Important symbols/config:** `ps_mismatch_3_code_dxil[]`, `ps_mismatch_3_dxil`; multiple `ARG` entries with distinct component masks.
- **Dependencies/integration:** Contributes breadth to mismatch matrix in PSO validation tests.
- **Risks/study notes:** Variant distinctions are subtle; maintain a table mapping file -> expected failure reason.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_4.h`
- **Purpose:** DXIL mismatch case (variant 4) with altered semantic/component encoding.
- **Important symbols/config:** `ps_mismatch_4_code_dxil[]`, `ps_mismatch_4_dxil`; `ARG`-family signatures with different channel masks/types.
- **Dependencies/integration:** Used for negative linkage checks across stage signatures.
- **Risks/study notes:** Highly opaque without reflection dump; keep disassembly artifacts for maintainers.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_5.h`
- **Purpose:** Expanded mismatch variant with more inputs/signature complexity.
- **Important symbols/config:** `ps_mismatch_5_code_dxil[]`, `ps_mismatch_5_dxil`; larger input signature count (multiple `ARG` slots/masks).
- **Dependencies/integration:** Stress-tests PSO validator for multi-element signature mismatches.
- **Risks/study notes:** More entries increase risk of accidental “fix” by unrelated signature reorderings in tests.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/ps_mismatch_6.h`
- **Purpose:** Mismatch variant 6, DXIL-only, likely type/location mismatch flavor.
- **Important symbols/config:** `ps_mismatch_6_code_dxil[]`, `ps_mismatch_6_dxil`; signature metadata differs from neighboring variants in mask/type encodings.
- **Dependencies/integration:** Part of the negative-case mismatch suite for PSO creation.
- **Risks/study notes:** Because these are generated blobs, regeneration tooling/version drift can silently alter expected error behavior.

