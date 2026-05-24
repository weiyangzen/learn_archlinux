# Research: sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/vertex_input_patch_constant_phase_ds.h

Source group: `group-018407-0b839191ca0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/primitive_id_ds.h`
- **Purpose:** Domain-shader test blob for primitive-ID behavior in tessellation; likely validates `SV_PrimitiveID` visibility/propagation into DS logic.
- **Important symbols/config:** `primitive_id_ds_code_dxbc[]`, `primitive_id_ds_dxbc`; signatures include `SV_TessFactor`, `SV_InsideTessFactor`, `SV_Position`, and a color-like output channel.
- **Dependencies:** `DWORD`, `D3D12_SHADER_BYTECODE`, compiler-specific `UNUSED_ARRAY_ATTR`.
- **Integration role:** Consumed by tessellation test pipelines as DS stage paired with `primitive_id_*` VS/HS/PS.
- **Risks/study notes:** Logic is opaque in raw DXBC; disassembly is needed to confirm exact primitive-ID branching and expected color mapping.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/primitive_id_hs.h`
- **Purpose:** Hull-shader test blob for primitive-ID pipeline behavior.
- **Important symbols/config:** `primitive_id_hs_code_dxbc[]`, `primitive_id_hs_dxbc`; patch-constant signature exposes `SV_TessFactor` and `SV_InsideTessFactor`.
- **Dependencies:** D3D12 shader bytecode types/macros.
- **Integration role:** Provides HS + patch-constant phase for the `primitive_id_*` shader set.
- **Risks/study notes:** Primitive-ID routing and control-point details are encoded, not source-visible.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/primitive_id_ps.h`
- **Purpose:** Pixel-shader endpoint for primitive-ID tessellation test.
- **Important symbols/config:** `primitive_id_ps_code_dxbc[]`, `primitive_id_ps_dxbc`; input contains position + color-like varying, output `SV_Target`.
- **Dependencies:** Standard D3D12 bytecode wrapper types.
- **Integration role:** Final validation stage, likely checking DS-produced classification colors.
- **Risks/study notes:** Minimal shader, but correctness depends on upstream HS/DS semantics alignment.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/primitive_id_vs.h`
- **Purpose:** Vertex-shader frontend for primitive-ID tessellation tests.
- **Important symbols/config:** `primitive_id_vs_code_dxbc[]`, `primitive_id_vs_dxbc`; forwards position plus an auxiliary attribute used later in tessellation.
- **Dependencies:** Standard DXBC embedding pattern.
- **Integration role:** Feeds control-point data into HS/DS for primitive-ID checks.
- **Risks/study notes:** Input semantic meaning is inferred from blob naming/signatures, not explicit HLSL.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/quad_tess_ds.h`
- **Purpose:** Quad-domain tessellation DS baseline.
- **Important symbols/config:** Both `quad_tess_ds_code_dxbc[]` and `quad_tess_ds_code_dxil[]`; wrappers `quad_tess_ds_dxbc` and `quad_tess_ds_dxil`; signatures include tess factors and inside tess factors.
- **Dependencies:** `DWORD`, `BYTE`, `D3D12_SHADER_BYTECODE`.
- **Integration role:** DS used by quad tessellation HS variants (CW/CCW and count-mismatch cases).
- **Risks/study notes:** Dual-format blobs require keeping DXBC/DXIL behavior equivalent across drivers/backends.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/quad_tess_hs_ccw.h`
- **Purpose:** Hull shader for quad tessellation with CCW winding configuration.
- **Important symbols/config:** DXBC + DXIL blobs (`quad_tess_hs_ccw_*`), patch constants expose 4 edge tess factors + 2 inside factors.
- **Dependencies:** D3D12 bytecode container types/macros.
- **Integration role:** Canonical CCW HS in quad tess test matrix.
- **Risks/study notes:** Winding behavior is declared in bytecode metadata; hard to audit without disassembly tooling.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/quad_tess_hs_ccw_overcount_input.h`
- **Purpose:** Negative/edge-case HS variant for CCW tessellation with intentionally overcounted input control points.
- **Important symbols/config:** DXBC + DXIL blobs; naming and larger blob indicate modified input control-point declaration.
- **Dependencies:** Standard D3D12 shader blob wrappers.
- **Integration role:** Validates robustness when declared/consumed input CP count is atypical.
- **Risks/study notes:** High chance of backend divergence/validation differences; exact mismatch pattern should be confirmed by disassembly.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/quad_tess_hs_cw.h`
- **Purpose:** Hull shader for quad tessellation with CW winding.
- **Important symbols/config:** DXBC + DXIL (`quad_tess_hs_cw_*`), same general patch-constant interface as CCW variant.
- **Dependencies:** D3D12 shader container types/macros.
- **Integration role:** CW counterpart in winding-orientation conformance tests.
- **Risks/study notes:** Subtle metadata differences vs CCW can trigger backend-specific behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/quad_tess_hs_cw_undercount_input.h`
- **Purpose:** Negative/edge-case HS variant for CW tessellation with intentionally undercounted input control points.
- **Important symbols/config:** DXBC + DXIL blobs; naming implies reduced declared input CP count.
- **Dependencies:** Standard D3D12 shader blob machinery.
- **Integration role:** Stress-tests HS input-count handling and patch-constant stability.
- **Risks/study notes:** Likely to expose validation/runtime differences across drivers.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/quad_tess_vs.h`
- **Purpose:** Vertex shader feeder for quad tessellation tests.
- **Important symbols/config:** DXBC + DXIL (`quad_tess_vs_*`); simple position path to tessellation stages.
- **Dependencies:** `DWORD`/`BYTE` + `D3D12_SHADER_BYTECODE`.
- **Integration role:** Shared VS for quad tess HS/DS combinations.
- **Risks/study notes:** Low complexity; main risk is DXBC/DXIL drift in generated IO signatures.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/read_tesslevel_ds.h`
- **Purpose:** DS that reads tessellation levels and exposes them to raster output.
- **Important symbols/config:** `read_tesslevel_ds_code_dxbc[]`, `read_tesslevel_ds_dxbc`; signatures include `SV_TessFactor`/`SV_InsideTessFactor` inputs and position + color-like outputs.
- **Dependencies:** Standard D3D12 blob wrapper.
- **Integration role:** Pairs with `read_tesslevel_hs` to verify tess-level values are readable in DS.
- **Risks/study notes:** Exact channel packing of tess levels into output requires disassembly/test expectations.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/read_tesslevel_hs.h`
- **Purpose:** HS that writes known tess levels for downstream readback verification.
- **Important symbols/config:** `read_tesslevel_hs_code_dxbc[]`, `read_tesslevel_hs_dxbc`; contains inline float constants and patch-constant writes for tess factors.
- **Dependencies:** D3D12 bytecode embedding types.
- **Integration role:** Producer side of tess-level readback test (`read_tesslevel_*` pipeline).
- **Risks/study notes:** Constants are binary-only; value intent is inferable but should be confirmed with DXBC disassembly.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/read_tesslevel_vs.h`
- **Purpose:** VS setup for tess-level readback test.
- **Important symbols/config:** `read_tesslevel_vs_code_dxbc[]`, `read_tesslevel_vs_dxbc`; no meaningful vertex input, emits fixed position constants.
- **Dependencies:** Standard `D3D12_SHADER_BYTECODE` wrapper path.
- **Integration role:** Minimal frontend to drive HS/DS read-tesslevel validation.
- **Risks/study notes:** Test is highly synthetic; relies on fixed-function tess pipeline correctness.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/vertex_input_patch_constant_phase_ds.h`
- **Purpose:** DS for validating vertex-input usage through patch-constant-phase workflows.
- **Important symbols/config:** `vertex_input_patch_constant_phase_ds_code_dxbc[]`, wrapper object; IO includes position and multiple `TEXCOORD` channels plus tess factors.
- **Dependencies:** D3D12 DXBC embedding pattern.
- **Integration role:** DS stage in the `vertex_input_patch_constant_phase_*` test chain, forwarding/interpolating per-control-point attributes.
- **Risks/study notes:** Multi-varying mapping makes signature mismatches more likely if edited manually.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/vertex_input_patch_constant_phase_hs.h`
- **Purpose:** HS that exercises patch-constant phase while carrying vertex-derived attributes.
- **Important symbols/config:** `vertex_input_patch_constant_phase_hs_code_dxbc[]`; signatures expose 4 control-point attribute sets and tess-factor outputs.
- **Dependencies:** Standard D3D12 bytecode wrappers/macros.
- **Integration role:** Core stage for verifying vertex input availability/consistency during HS patch constant operations.
- **Risks/study notes:** Complex IO contract (multiple TEXCOORD sets) increases chance of backend linkage issues.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/vertex_input_patch_constant_phase_ps.h`
- **Purpose:** PS sink that materializes DS-provided TEXCOORD data to render target.
- **Important symbols/config:** `vertex_input_patch_constant_phase_ps_code_dxbc[]`; reads several `TEXCOORD` inputs and writes `SV_Target`.
- **Dependencies:** DXBC bytecode + D3D12 wrapper.
- **Integration role:** Observable output stage for validating attribute propagation from VS/HS/DS.
- **Risks/study notes:** Component swizzle/packing expectations must match test assertions exactly.

### `sources/gaming/vkd3d-proton/tests/shaders/tessellation/headers/vertex_input_patch_constant_phase_vs.h`
- **Purpose:** VS source stage generating control-point position and attribute payloads from `SV_VertexID`.
- **Important symbols/config:** `vertex_input_patch_constant_phase_vs_code_dxbc[]`; output includes `SV_Position` + multiple `TEXCOORD` vectors; contains hardcoded float constants.
- **Dependencies:** D3D12 DXBC embedding types/macros.
- **Integration role:** Deterministic data generator for patch-constant-phase attribute tests.
- **Risks/study notes:** Encoded constants are not self-documenting; any regeneration must preserve exact semantic/order to avoid false regressions.

