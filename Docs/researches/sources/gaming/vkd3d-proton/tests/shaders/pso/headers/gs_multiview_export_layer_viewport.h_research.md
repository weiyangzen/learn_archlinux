# Research: sources/gaming/vkd3d-proton/tests/shaders/pso/headers/gs_multiview_export_layer_viewport.h

Source group: `group-018376-c84a2b399697`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/gs_mismatch_primid.h`
- **Purpose:** Geometry-shader mismatch test case focused on primitive-ID handling.
- **Important symbols/config:** `gs_mismatch_primid_code_dxbc`, `gs_mismatch_primid_code_dxil`, and wrapper bytecodes `gs_mismatch_primid_dxbc` / `gs_mismatch_primid_dxil`.
- **Notable semantics in blob text:** `SV_Position`, `SV_PrimitiveID`, `ARG`.
- **Dependencies:** D3D12 shader types (`DWORD`, `BYTE`, `D3D12_SHADER_BYTECODE`) and the local `UNUSED_ARRAY_ATTR` macro.
- **Integration role:** Static shader payload consumed by PSO validation tests; likely compared against reference shaders for signature/semantic compatibility.
- **Risks / study notes:** Binary blobs are opaque in review; DXBC and DXIL may drift semantically if regenerated inconsistently.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/gs_mismatch_ref.h`
- **Purpose:** Reference geometry shader for the GS mismatch family.
- **Important symbols/config:** `gs_mismatch_ref_code_dxbc`, `gs_mismatch_ref_code_dxil`, and `gs_mismatch_ref_dxbc` / `gs_mismatch_ref_dxil`.
- **Notable semantics:** `SV_Position` plus several `ARG`-like semantic spellings in the payload.
- **Dependencies:** Same D3D12/basic type and macro dependencies as other headers.
- **Integration role:** Baseline expected behavior/signature used to detect mismatch variants.
- **Risks / study notes:** Case/semantic-name differences can produce subtle signature-compatibility failures across toolchains.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/gs_mismatch_so_1.h`
- **Purpose:** Geometry-shader mismatch variant for stream-output path (SO case 1).
- **Important symbols/config:** `gs_mismatch_so_1_code_dxil`, `gs_mismatch_so_1_dxil` (DXIL-only).
- **Notable metadata chunks:** Includes `PSG1` and expanded output-signature metadata consistent with SO-oriented tests.
- **Dependencies:** `BYTE`, `D3D12_SHADER_BYTECODE`, `UNUSED_ARRAY_ATTR`.
- **Integration role:** Exercises PSO/shader-link validation where GS output/stream-output declarations are intentionally non-baseline.
- **Risks / study notes:** No DXBC companion here, so cross-backend parity relies on DXIL path only.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/gs_mismatch_so_2.h`
- **Purpose:** Second GS stream-output mismatch variant.
- **Important symbols/config:** `gs_mismatch_so_2_code_dxil`, `gs_mismatch_so_2_dxil` (DXIL-only).
- **Notable semantics/chunks:** Similar semantic set to SO_1, but different metadata layout/records (intended variant behavior).
- **Dependencies:** Same DXIL header dependencies.
- **Integration role:** Paired negative/edge case with SO_1 to broaden SO signature-validation coverage.
- **Risks / study notes:** Distinguishing this from SO_1 requires disassembly; raw bytes alone are hard to reason about.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/gs_multiview_export_layer_viewport.h`
- **Purpose:** Geometry shader for multiview export behavior.
- **Important symbols/config:** `gs_multiview_export_layer_viewport_code_dxil`, `gs_multiview_export_layer_viewport_dxil`.
- **Notable semantics:** `UV_VIEWID` input and GS exports for `SV_RenderTargetArrayIndex` + `SV_ViewportArrayIndex` + `SV_Position`.
- **Dependencies:** DXIL-only payload, standard D3D12 bytecode wrapper.
- **Integration role:** Validates PSO/shader interface for multiview layer/viewport routing.
- **Risks / study notes:** Hardware/driver handling of layered rendering semantics can differ; this is a high-value regression sentinel.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/gs_prim_id_read.h`
- **Purpose:** Geometry shader that reads primitive ID.
- **Important symbols/config:** `gs_prim_id_read_code_dxbc`, `gs_prim_id_read_dxbc` (DXBC-only).
- **Notable semantics:** Contains `SV_PrimitiveID` references and `PRIM` output-related strings in signature text.
- **Dependencies:** `DWORD` + `D3D12_SHADER_BYTECODE` wrapper path.
- **Integration role:** Tests primitive-ID propagation through GS stage and output linkage.
- **Risks / study notes:** DXBC-only coverage means DXIL-specific regressions are not exercised by this file.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/gs_topology_line.h`
- **Purpose:** GS topology-specific shader for line input.
- **Important symbols/config:** `gs_topology_line_code_dxbc`, `gs_topology_line_code_dxil`, wrapped as `gs_topology_line_dxbc` / `gs_topology_line_dxil`.
- **Notable configuration hint:** Input declaration pattern corresponds to line topology variant.
- **Dependencies:** Dual-format (DXBC+DXIL), standard wrapper macro.
- **Integration role:** Ensures PSO pipeline validates line-topology GS signatures consistently.
- **Risks / study notes:** Topology mismatches are often silent until draw time; these fixed blobs protect against accidental shader-regeneration changes.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/gs_topology_line_adj.h`
- **Purpose:** GS topology shader for line-with-adjacency input.
- **Important symbols/config:** `gs_topology_line_adj_code_dxbc`, `gs_topology_line_adj_code_dxil`, and wrappers.
- **Notable configuration hint:** Input declaration pattern indicates adjacency form (line adjacencies).
- **Dependencies:** DXBC+DXIL static payload.
- **Integration role:** Validates PSO/shader linkage when adjacency topology is used.
- **Risks / study notes:** Adjacency topologies are less common and easy to regress in translation layers.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/gs_topology_point.h`
- **Purpose:** GS topology shader for point input.
- **Important symbols/config:** `gs_topology_point_code_dxbc`, `gs_topology_point_code_dxil`, wrappers.
- **Notable configuration hint:** Minimal point-topology input declaration.
- **Dependencies:** Dual-format shader binaries.
- **Integration role:** Baseline topology case for point-list PSO validation.
- **Risks / study notes:** Useful as control case against line/triangle variants when debugging topology-related failures.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/gs_topology_triangle.h`
- **Purpose:** GS topology shader for triangle input.
- **Important symbols/config:** `gs_topology_triangle_code_dxbc`, `gs_topology_triangle_code_dxil`, wrappers.
- **Notable configuration hint:** Triangle input declaration path.
- **Dependencies:** DXBC+DXIL payloads.
- **Integration role:** Core triangle-topology validation path in PSO shader tests.
- **Risks / study notes:** Triangle is the common path; failures here often indicate broad signature/translation regressions.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/gs_topology_triangle_adj.h`
- **Purpose:** GS topology shader for triangle-with-adjacency input.
- **Important symbols/config:** `gs_topology_triangle_adj_code_dxbc`, `gs_topology_triangle_adj_code_dxil`, wrappers.
- **Notable configuration hint:** Adjacency-enabled triangle input form.
- **Dependencies:** Dual-format static binaries.
- **Integration role:** Completes topology matrix coverage including adjacency cases.
- **Risks / study notes:** Adjacency handling is edge-case heavy; keep this paired with non-adj triangle tests during regressions.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/hs_mismatch_1.h`
- **Purpose:** Hull-shader mismatch variant #1.
- **Important symbols/config:** `hs_mismatch_1_code_dxil`, `hs_mismatch_1_dxil` (DXIL-only).
- **Notable semantics/chunks:** Includes patch-constant signature metadata (`PSG1`) with tess-factor semantics (`SV_TessFactor`, `SV_InsideTessFactor`) and `ARG`.
- **Dependencies:** DXIL bytecode wrapper only.
- **Integration role:** Negative/edge PSO validation for HS stage signature compatibility.
- **Risks / study notes:** HS linkage depends on both control-point and patch-constant signatures; mismatch bugs can be non-obvious.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/hs_mismatch_2.h`
- **Purpose:** Hull-shader mismatch variant #2 (different signature/layout from #1).
- **Important symbols/config:** `hs_mismatch_2_code_dxil`, `hs_mismatch_2_dxil`.
- **Notable semantics/chunks:** Same tess-factor semantic family with altered signature records.
- **Dependencies:** DXIL-only static payload.
- **Integration role:** Expands mismatch coverage across HS signature permutations.
- **Risks / study notes:** Variant differences are byte-level; disassembly is needed to map exact semantic/register changes.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/hs_mismatch_3.h`
- **Purpose:** Hull-shader mismatch variant #3.
- **Important symbols/config:** `hs_mismatch_3_code_dxil`, `hs_mismatch_3_dxil`.
- **Notable semantics/chunks:** Continues tess-factor/patch-constant mismatch matrix with different IO declarations.
- **Dependencies:** DXIL + wrapper only.
- **Integration role:** Additional HS mismatch axis for PSO validation robustness.
- **Risks / study notes:** High similarity with other variants increases maintenance risk if one blob is regenerated incorrectly.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/hs_mismatch_4.h`
- **Purpose:** Hull-shader mismatch variant #4.
- **Important symbols/config:** `hs_mismatch_4_code_dxil`, `hs_mismatch_4_dxil`.
- **Notable semantics/chunks:** Patch/tess semantics present; variant likely targets another compatibility edge.
- **Dependencies:** DXIL-only static payload.
- **Integration role:** Part of the HS mismatch suite used by PSO tests.
- **Risks / study notes:** Without source HLSL beside blobs, intent can drift from filename semantics over time.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/hs_mismatch_5.h`
- **Purpose:** Hull-shader mismatch variant #5.
- **Important symbols/config:** `hs_mismatch_5_code_dxil`, `hs_mismatch_5_dxil`.
- **Notable semantics/chunks:** Same HS tess-factor signature family, further varied metadata/records.
- **Dependencies:** DXIL wrapper path.
- **Integration role:** Final mismatch variant to widen negative-coverage matrix.
- **Risks / study notes:** Suite depends on all variants staying intentionally distinct; accidental deduplication/regeneration can reduce coverage silently.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/hs_mismatch_ref.h`
- **Purpose:** Reference hull shader for HS mismatch family.
- **Important symbols/config:** `hs_mismatch_ref_code_dxil`, `hs_mismatch_ref_dxil`.
- **Notable semantics/chunks:** Contains expected tess-factor semantics and patch-constant signature layout used as baseline.
- **Dependencies:** DXIL-only payload.
- **Integration role:** Comparator/reference for HS mismatch variants in PSO tests.
- **Risks / study notes:** If this baseline changes, all mismatch expectations may need coordinated updates.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/headers/hs_prim_id_read.h`
- **Purpose:** Hull shader that reads/uses primitive ID.
- **Important symbols/config:** `hs_prim_id_read_code_dxbc`, `hs_prim_id_read_dxbc` (DXBC-only).
- **Notable semantics/chunks:** Includes primitive-ID-related semantic text and patch-constant sections.
- **Dependencies:** DXBC wrapper path with `DWORD`/`D3D12_SHADER_BYTECODE`.
- **Integration role:** Tests primitive-ID behavior and HS patch-constant wiring in PSO/link validation.
- **Risks / study notes:** DXBC-only file can leave DXIL-side primitive-ID regressions uncovered.



