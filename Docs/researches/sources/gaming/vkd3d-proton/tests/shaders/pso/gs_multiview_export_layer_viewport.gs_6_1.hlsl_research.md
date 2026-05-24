# Research: sources/gaming/vkd3d-proton/tests/shaders/pso/gs_multiview_export_layer_viewport.gs_6_1.hlsl

Source group: `group-018374-5afb5d869fc4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/cs_create_pso.cs_5_0.hlsl`
- **Purpose & role:** Minimal compute shader used to validate compute PSO creation succeeds even with empty kernel logic.
- **Important symbols/config:** `[numthreads(1,1,1)]`, empty `main()`.
- **Dependencies:** Only CS stage compilation/runtime.
- **Risks & study notes:** Confirms pipeline object validity independent of resource binding or side effects.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/cs_null_root_signature.cs_5_0.hlsl`
- **Purpose & role:** Tests explicit root-signature binding for CS with UAV + root constants.
- **Important symbols/config:** `rs_text`, `RWStructuredBuffer<uint> buffer:u0`, `cbuffer b0 value`, `[RootSignature(rs_text)]`.
- **Dependencies:** Correct root-parameter layout and UAV write support.
- **Risks & study notes:** Mismatch between shader-declared RS and runtime RS should fail; useful null/default RS coverage.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/descriptor_range_validation.cs_6_0.hlsl`
- **Purpose & role:** Validates descriptor range indexing across sized and unsized UAV arrays/spaces.
- **Important symbols/config:** `R[2]:u1,space0`, `UnsizedR[]:u1,space1`, `InterlockedAdd`, `SV_GroupID`.
- **Dependencies:** Descriptor heap/range mapping, SM6 atomics.
- **Risks & study notes:** Out-of-range `gid` would be UB; likely harness dispatch limits `gid` to valid range.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ds_mismatch_1.ds_6_0.hlsl`
- **Purpose & role:** DS mismatch case where patch-constant payload includes extra varyings forwarded to DS output.
- **Important symbols/config:** `HsPatch` carries `ARG0/1/2`; DS returns matching `DsOut`.
- **Dependencies:** HS patch-constant function signature/layout compatibility.
- **Risks & study notes:** Useful baseline for legal patch-constant-to-DS transfer before negative variants.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ds_mismatch_2.ds_6_0.hlsl`
- **Purpose & role:** DS consumes `OutputPatch<VsOut,3>` and expands `uint2 ARG2` into `uint4`.
- **Important symbols/config:** `arg2.xyxy` swizzle expansion.
- **Dependencies:** Tessellation dataflow from HS control points.
- **Risks & study notes:** Type-width adaptation is explicit in shader, so interface mismatch is about upstream/downstream declarations.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ds_mismatch_3.ds_6_0.hlsl`
- **Purpose & role:** DS reads patch constants where `ARG2` is `uint2`, then widens to `uint4`.
- **Important symbols/config:** `HsPatch.arg2:uint2`, output `uint4` via `.xyxy`.
- **Dependencies:** Patch-constant packing rules.
- **Risks & study notes:** Catches bugs in patch-constant semantic/component count handling.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ds_mismatch_4.ds_6_0.hlsl`
- **Purpose & role:** DS outputs extra semantic `ARG2` not sourced from input patch data.
- **Important symbols/config:** `VsOut` lacks `ARG2`; DS sets `result.arg2 = 0`.
- **Dependencies:** DS output signature validation vs later stages.
- **Risks & study notes:** Distinguishes missing-input tolerance from output signature mismatch behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ds_mismatch_5.ds_6_0.hlsl`
- **Purpose & role:** DS adds `ARG2` while patch constants only provide `ARG0/1`.
- **Important symbols/config:** `HsPatch` lacks `ARG2`; DS zero-fills output.
- **Dependencies:** HS patch-constant struct contract.
- **Risks & study notes:** Exercises optional/absent semantic propagation logic.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ds_mismatch_6.ds_6_0.hlsl`
- **Purpose & role:** DS uses patch constants missing `SV_INSIDETESSFACTOR` for tri domain.
- **Important symbols/config:** `HsPatch` only `tf_outer[3]`.
- **Dependencies:** Tess factor semantic requirements for tri domain.
- **Risks & study notes:** Likely negative validation case for incomplete tess factors.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ds_mismatch_ref.ds_6_0.hlsl`
- **Purpose & role:** Reference DS with fully matching control-point IO.
- **Important symbols/config:** `VsOut` passthrough-style aggregation.
- **Dependencies:** Standard HS->DS control-point interface.
- **Risks & study notes:** Golden baseline against `ds_mismatch_*` variants.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ds_prim_id_read.ds_5_0.hlsl`
- **Purpose & role:** Validates `SV_PrimitiveID` visibility in DS and HS-provided custom primitive data.
- **Important symbols/config:** DS input `prim:SV_PrimitiveID`, control-point fields `PRIM/IID`.
- **Dependencies:** HS must write matching control-point semantics.
- **Risks & study notes:** Good for checking primitive-ID continuity across tessellation stages.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ds_topology_line.ds_5_0.ds_6_0.hlsl`
- **Purpose & role:** DS for isoline domain interpolation test.
- **Important symbols/config:** `[domain("isoline")]`, `tf_outer[2]`, lerp over 4 control points.
- **Dependencies:** HS isoline tess factors and 4-point patch.
- **Risks & study notes:** Confirms domain/topology-specific barycentric interpretation.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ds_topology_triangle.ds_5_0.ds_6_0.hlsl`
- **Purpose & role:** DS for triangle domain interpolation baseline.
- **Important symbols/config:** `[domain("tri")]`, barycentric blend of 3 control points.
- **Dependencies:** Tri-domain HS tess factors (`outer[3]+inner`).
- **Risks & study notes:** Useful control for topology compatibility tests.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_mismatch_1.gs_6_0.hlsl`
- **Purpose & role:** GS converts scalar `ARG1` input to vector output and adds `ARG2`.
- **Important symbols/config:** input `float ARG1`, output `float2 ARG1`, `uint4 ARG2=0`.
- **Dependencies:** VS/GS signature mapping.
- **Risks & study notes:** Tests component-count adaptation and additional outputs.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_mismatch_2.gs_6_0.hlsl`
- **Purpose & role:** GS casts signed `int4 ARG2` to unsigned `uint4`.
- **Important symbols/config:** `result.arg2 = uint4(vertices[i].arg2)`.
- **Dependencies:** Numeric conversion semantics in interstage IO.
- **Risks & study notes:** Detects signedness handling issues in linkage/reflection.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_mismatch_3.gs_6_0.hlsl`
- **Purpose & role:** GS input uses `POSITION` (not `SV_POSITION`) then outputs `SV_POSITION`.
- **Important symbols/config:** semantic mismatch on position system-value usage.
- **Dependencies:** VS output semantic compatibility.
- **Risks & study notes:** Likely negative case for strict system-value matching rules.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_mismatch_4.gs_6_0.hlsl`
- **Purpose & role:** GS input `ARG2` as array (`uint[4]`) mapped to `uint4` output.
- **Important symbols/config:** `vertices[i].arg2[0].xxxx`.
- **Dependencies:** Array semantic packing behavior.
- **Risks & study notes:** Probes whether array-vs-vector interface is treated as compatible/incompatible.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_mismatch_5.gs_6_0.hlsl`
- **Purpose & role:** GS widens scalar `uint ARG2` to `uint4`.
- **Important symbols/config:** `.xxxx` replication.
- **Dependencies:** Upstream semantic component count.
- **Risks & study notes:** Similar to other widening tests; isolates scalar-origin case.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_mismatch_primid.gs_5_0.gs_6_0.hlsl`
- **Purpose & role:** Verifies GS reads `SV_PRIMITIVEID` and re-exports per-vertex.
- **Important symbols/config:** input param `primid:SV_PRIMITIVEID`, output field `primid`.
- **Dependencies:** Primitive ID availability in GS across shader models.
- **Risks & study notes:** Checks primitive ID interpolation rules in triangle stream output.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_mismatch_ref.gs_5_0.gs_6_0.hlsl`
- **Purpose & role:** Reference GS passthrough baseline (including mixed-case custom semantics).
- **Important symbols/config:** `ArG0/arG1/ARg2` casing variation.
- **Dependencies:** Case-insensitive semantic matching.
- **Risks & study notes:** Good control for semantic-case normalization logic.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_mismatch_so_1.gs_6_0.hlsl`
- **Purpose & role:** GS with **multiple output streams** and different structs.
- **Important symbols/config:** `PointStream<GsOut0>` and `PointStream<GsOut1>`.
- **Dependencies:** Stream-output routing/mapping.
- **Risks & study notes:** Validates multi-stream declaration and partial semantic partitioning.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_mismatch_so_2.gs_6_0.hlsl`
- **Purpose & role:** Similar multi-stream GS but second stream omits position.
- **Important symbols/config:** `GsOut1` has only `ARG1`.
- **Dependencies:** Stream-output declaration independent of rasterization position rules.
- **Risks & study notes:** Can expose assumptions that every stream carries `SV_POSITION`.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_multiview_export_layer_viewport.gs_6_1.hlsl`
- **Purpose & role:** Multiview GS combines `SV_VIEWID`, layer, and viewport into payload.
- **Important symbols/config:** `SV_VIEWID`, `SV_RENDERTARGETARRAYINDEX`, `SV_VIEWPORTARRAYINDEX`, packed `rt_data`.
- **Dependencies:** SM6.1 system values and multiview pipeline support.
- **Risks & study notes:** Bit packing (`view | layer<<8 | viewport<<16`) assumes bounded ranges.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_prim_id_read.gs_5_0.hlsl`
- **Purpose & role:** Reads DS/HS-propagated IDs and GS primitive ID, emits packed debug vector.
- **Important symbols/config:** outputs `uint4 prim`.
- **Dependencies:** VS/HS/DS companion primitive-ID tests.
- **Risks & study notes:** Strong end-to-end primitive-ID lineage check.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_topology_line.gs_5_0.gs_6_0.hlsl`
- **Purpose & role:** GS input-topology test for `line`.
- **Important symbols/config:** `line GsIo gsIn[2]`.
- **Dependencies:** IA/PSO primitive topology mapping.
- **Risks & study notes:** Ensures correct vertex count expectations for line topology.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_topology_line_adj.gs_5_0.gs_6_0.hlsl`
- **Purpose & role:** GS topology test for `lineadj`.
- **Important symbols/config:** `lineadj ...[4]`.
- **Dependencies:** Adjacency topology handling.
- **Risks & study notes:** Catches adjacency index interpretation issues.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_topology_point.gs_5_0.gs_6_0.hlsl`
- **Purpose & role:** GS topology test for `point`.
- **Important symbols/config:** `point ...[1]`.
- **Dependencies:** Point primitive pipeline setup.
- **Risks & study notes:** Minimal topology sanity case.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_topology_triangle.gs_5_0.gs_6_0.hlsl`
- **Purpose & role:** GS topology test for `triangle`.
- **Important symbols/config:** `triangle ...[3]`.
- **Dependencies:** Triangle assembly and GS invocation.
- **Risks & study notes:** Baseline for non-adjacency triangle path.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/gs_topology_triangle_adj.gs_5_0.gs_6_0.hlsl`
- **Purpose & role:** GS topology test for `triangleadj`.
- **Important symbols/config:** `triangleadj ...[6]`.
- **Dependencies:** Adjacency-enabled triangle topology support.
- **Risks & study notes:** Verifies 6-vertex adjacency payload handling.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/hs_mismatch_1.hs_6_0.hlsl`
- **Purpose & role:** HS emits reduced control-point output + rich patch constants.
- **Important symbols/config:** `HsOut` only position; `HsPatch` has `ARG0/1/2` + tess factors.
- **Dependencies:** DS consuming patch constants.
- **Risks & study notes:** Differentiates per-control-point vs patch-constant signature matching.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/hs_mismatch_2.hs_6_0.hlsl`
- **Purpose & role:** HS output adds `ARG2` absent in VS input (zero-filled).
- **Important symbols/config:** `HsOut` richer than `VsOut`.
- **Dependencies:** HS output signature to DS input linkage.
- **Risks & study notes:** Tests permissibility of synthesized semantics in HS.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/hs_mismatch_3.hs_6_0.hlsl`
- **Purpose & role:** HS widens `uint2 ARG2` input to `uint4` output.
- **Important symbols/config:** `arg2.xyxy` expansion.
- **Dependencies:** Component expansion correctness.
- **Risks & study notes:** Similar to DS/GS widening patterns for consistency checks.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/hs_mismatch_4.hs_6_0.hlsl`
- **Purpose & role:** HS input reorders custom semantics (`ARG2` before `ARG1`) but outputs canonical order.
- **Important symbols/config:** semantic-order permutation.
- **Dependencies:** Semantic-name/index matching (not struct field order).
- **Risks & study notes:** Detects buggy linkage that depends on declaration order.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/hs_mismatch_5.hs_6_0.hlsl`
- **Purpose & role:** HS narrows `float3 ARG1` to `float2` and adds zero `ARG2`.
- **Important symbols/config:** `result.arg1 = ...xy`.
- **Dependencies:** Type conversion and DS expectations.
- **Risks & study notes:** Useful mismatch of both width reduction and added semantic.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/hs_mismatch_ref.hs_6_0.hlsl`
- **Purpose & role:** Reference HS returning input control points unchanged.
- **Important symbols/config:** standard tess attributes + passthrough `VsOut`.
- **Dependencies:** Standard HS/DS tri pipeline.
- **Risks & study notes:** Golden control for HS mismatch suite.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/hs_prim_id_read.hs_5_0.hlsl`
- **Purpose & role:** Verifies HS can read `SV_PrimitiveID` and write it into control points.
- **Important symbols/config:** `main(... prim:SV_PrimitiveID)`, outputcontrolpoints(1).
- **Dependencies:** Companion DS/GS primitive-ID tests.
- **Risks & study notes:** Single-control-point tessellation simplifies attribution.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/hs_topology_line.hs_5_0.hs_6_0.hlsl`
- **Purpose & role:** HS topology config for isoline domain.
- **Important symbols/config:** `[domain("isoline")]`, `[outputtopology("line")]`, `tf_outer[2]`.
- **Dependencies:** DS isoline consumer.
- **Risks & study notes:** Topology/domain consistency validator.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/hs_topology_point.hs_5_0.hs_6_0.hlsl`
- **Purpose & role:** HS with tri domain but point output topology.
- **Important symbols/config:** `[outputtopology("point")]`.
- **Dependencies:** DS tri domain compatibility.
- **Risks & study notes:** Ensures unusual tess topology modes are handled.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/hs_topology_triangle.hs_5_0.hs_6_0.hlsl`
- **Purpose & role:** Standard triangle-cw HS topology path.
- **Important symbols/config:** tri tess factors + `triangle_cw`.
- **Dependencies:** DS triangle pipeline.
- **Risks & study notes:** Baseline for HS topology tests.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ms_mismatch.ms_6_5.hlsl`
- **Purpose & role:** Mesh shader generating one triangle with separate vertex and primitive payloads.
- **Important symbols/config:** `SetMeshOutputCounts(3,1)`, `out vertices`, `out primitives`.
- **Dependencies:** SM6.5 mesh pipeline.
- **Risks & study notes:** Tests vertex/primitive attribute linkage into PS.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ms_mismatch_min16float.ms_6_5.hlsl`
- **Purpose & role:** Mesh variant using `min16float2` primitive attribute.
- **Important symbols/config:** `PrimOut.arg1:min16float2`.
- **Dependencies:** Min-precision support in mesh output signatures.
- **Risks & study notes:** Can expose precision-type lowering/packing issues.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ms_mismatch_primid.ms_6_5.hlsl`
- **Purpose & role:** Mesh shader emits `SV_PRIMITIVEID` explicitly for 3 primitives.
- **Important symbols/config:** `SetMeshOutputCounts(3,3)`, `PrimOut.primid`.
- **Dependencies:** Primitive output array semantics.
- **Risks & study notes:** Stresses per-primitive indexing and ID propagation.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ms_view_id_passthrough.ms_6_5.hlsl`
- **Purpose & role:** Passes `SV_VIEWID` through mesh stage into custom semantic `UV_VIEWID`.
- **Important symbols/config:** input `view_id:SV_VIEWID`, output `rt_data`.
- **Dependencies:** Multiview with mesh shaders.
- **Risks & study notes:** Confirms per-view dispatch visibility in mesh stage.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_append_aligned_element.ps_5_0.hlsl`
- **Purpose & role:** PS reconstructs a `float4` color from two `float2` varyings.
- **Important symbols/config:** `COLOR0/COLOR1` split and recombine.
- **Dependencies:** VS partner `vs_append_aligned_element`.
- **Risks & study notes:** Targets input-layout/aligned-element append correctness.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_atoc.ps_5_0.ps_6_0.hlsl`
- **Purpose & role:** Alpha-to-coverage oriented test conditioned on `SV_COVERAGE` input.
- **Important symbols/config:** cbuffer `alpha`, `sample_mask` check.
- **Dependencies:** MSAA coverage semantics.
- **Risks & study notes:** Coverage interpretation limited to low 8 bits by shader logic.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_count_samples.ps_5_0.hlsl`
- **Purpose & role:** Counts non-zero values across 4 MSAA samples in `Texture2DMS`.
- **Important symbols/config:** `Load(coord,i)` loop.
- **Dependencies:** Multisampled texture fetch behavior.
- **Risks & study notes:** Hardcodes 4 samples; harness must match sample count.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_create_pso.ps_5_0.hlsl`
- **Purpose & role:** Minimal PS for graphics PSO creation tests.
- **Important symbols/config:** constant white output.
- **Dependencies:** None beyond PS stage setup.
- **Risks & study notes:** Pure compile/link sanity.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_dual_source.ps_5_0.ps_6_0.hlsl`
- **Purpose & role:** Tests dual-source color outputs.
- **Important symbols/config:** `SV_Target0` and `SV_Target1`.
- **Dependencies:** Blend state support for dual-source blending scenarios.
- **Risks & study notes:** Globals `c0/c1` rely on host constant setup.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_dual_source_3rt.ps_5_0.ps_6_0.hlsl`
- **Purpose & role:** Extends dual-source case with third RT output.
- **Important symbols/config:** outputs `Target0/1/2`.
- **Dependencies:** MRT configuration correctness.
- **Risks & study notes:** Helps verify validation rules around dual-source plus extra RTVs.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_export_coverage.ps_5_0.ps_6_0.hlsl`
- **Purpose & role:** Explicitly writes `SV_COVERAGE` from cbuffer value.
- **Important symbols/config:** out param `sample_mask:SV_COVERAGE`.
- **Dependencies:** PS coverage export support.
- **Risks & study notes:** Alpha fixed to 0; isolates mask behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_integer_blending.ps_5_0.hlsl`
- **Purpose & role:** Integer RT output path for blend capability/validation testing.
- **Important symbols/config:** returns `uint` to `SV_Target`.
- **Dependencies:** Integer render target format and blend-state rules.
- **Risks & study notes:** Useful negative/edge case when blending is unsupported on integer formats.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_integer_blending_no_rt.ps_5_0.hlsl`
- **Purpose & role:** Empty PS likely used to test pipeline behavior without active RT writes.
- **Important symbols/config:** `void main()` no outputs.
- **Dependencies:** PSO rules for null/no RTV configuration.
- **Risks & study notes:** Distinguishes shader validity from framebuffer requirements.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_interstage.ps_5_0.hlsl`
- **Purpose & role:** Validates mixed interpolation qualifiers and scalar/vector handoff.
- **Important symbols/config:** `nointerpolation`, `TEXCOORD0..4`, manual channel packing.
- **Dependencies:** VS partner `vs_interstage`.
- **Risks & study notes:** Good for checking precise interstage register mapping.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_line_raster.ps_5_0.hlsl`
- **Purpose & role:** Constant blue-ish output for line raster tests.
- **Important symbols/config:** returns `float4(0,0,0,1)`.
- **Dependencies:** VS line generator.
- **Risks & study notes:** Isolates rasterization from shading complexity.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_1.ps_6_0.hlsl`
- **Purpose & role:** PS consumes scalar `ARG2` and expands to `uint4`; multi-RT output.
- **Important symbols/config:** custom `VsOut`/`PsOut` structs.
- **Dependencies:** VS/PS signature consistency checks.
- **Risks & study notes:** Tests width mismatch adaptation at PS input boundary.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_10.ps_6_0.hlsl`
- **Purpose & role:** Includes `SV_ISFRONTFACE` + `nointerpolation ARG1` in mismatch matrix.
- **Important symbols/config:** front-face toggles alpha in `color0`.
- **Dependencies:** Rasterizer front-face state.
- **Risks & study notes:** Validates system-value + interpolation modifier preservation.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_2.ps_6_0.hlsl`
- **Purpose & role:** Deliberate semantic rename mismatch (`ARG2` vs `FROG`).
- **Important symbols/config:** `uint4 arg2 : FROG`.
- **Dependencies:** Upstream stage must provide same semantic name to link.
- **Risks & study notes:** Strong negative case for semantic-name compatibility.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_3.ps_6_0.hlsl`
- **Purpose & role:** PS input lacks `ARG1`; shader synthesizes constant output color1.
- **Important symbols/config:** omitted input field, constant `float2(0,0)`.
- **Dependencies:** Interface validation rules for missing semantics.
- **Risks & study notes:** Distinguishes optional-use from required linkage.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_4.ps_6_0.hlsl`
- **Purpose & role:** Narrows `float3 ARG1` to `float2`.
- **Important symbols/config:** `.xy` extraction.
- **Dependencies:** Type/component conversion behavior.
- **Risks & study notes:** Tracks component truncation handling.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_5.ps_6_0.hlsl`
- **Purpose & role:** Re-distributes color payload (`ARG0` as float2 + separate `ARG3` scalar).
- **Important symbols/config:** non-contiguous semantic usage (`ARG3`).
- **Dependencies:** Semantic index handling across sparse custom semantics.
- **Risks & study notes:** Detects assumptions of contiguous ARG numbering.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_6.ps_6_0.hlsl`
- **Purpose & role:** Widen/narrow combo: scalar `ARG1`->`float2`, `uint2 ARG2`->`uint4`.
- **Important symbols/config:** `.xx` and `.xyxy`.
- **Dependencies:** Cross-type packing and vector replication.
- **Risks & study notes:** Good compound conversion case.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_7.ps_6_0.hlsl`
- **Purpose & role:** Uses only `SV_ISFRONTFACE` besides `ARG0`; no ARG1/ARG2 input.
- **Important symbols/config:** casts bool to uint in target2.
- **Dependencies:** front-face system-value availability in PS.
- **Risks & study notes:** Checks behavior when most custom varyings are absent.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_8.ps_6_0.hlsl`
- **Purpose & role:** Converts `int2` and `float4` inputs into `float2`/`uint4` outputs.
- **Important symbols/config:** explicit casts `float2(data.arg1)`, `uint4(data.arg2)`.
- **Dependencies:** Numeric conversion codegen.
- **Risks & study notes:** Exposes signed/float-to-uint conversion edge behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_9.ps_6_0.hlsl`
- **Purpose & role:** `nointerpolation float ARG1` replicated to `float2`.
- **Important symbols/config:** modifier-sensitive input declaration.
- **Dependencies:** Interpolation qualifier matching with producer stage.
- **Risks & study notes:** Ensures flat interpolation survives interface mapping.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_min16float.ps_5_0.ps_6_0.hlsl`
- **Purpose & role:** PS mismatch/reference variant with min-precision input.
- **Important symbols/config:** `min16float2 ARG1`.
- **Dependencies:** Min-precision linkage with VS output type.
- **Risks & study notes:** Useful for precision-relaxation compatibility checks.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_ref.ps_5_0.ps_6_0.hlsl`
- **Purpose & role:** Reference PS fully matching expected `VsOut`.
- **Important symbols/config:** direct mapping of `ARG0/1/2`.
- **Dependencies:** VS mismatch reference producer.
- **Risks & study notes:** Golden output for mismatch comparisons.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_so_1.ps_6_0.hlsl`
- **Purpose & role:** PS consuming limited VS payload (only `ARG1` besides position).
- **Important symbols/config:** constant `color0`/`color2`, pass `arg1`.
- **Dependencies:** SO-driven upstream layout where only subset is preserved.
- **Risks & study notes:** Validates post-stream-output signature handling.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_so_2.ps_6_0.hlsl`
- **Purpose & role:** PS for richer SO-fed payload (`ARG0/1/2` with nonstandard order).
- **Important symbols/config:** struct field order differs from semantic order.
- **Dependencies:** Stream output declaration and semantic matching.
- **Risks & study notes:** Detects order-dependent linkage bugs.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_sv_1.ps_6_1.hlsl`
- **Purpose & role:** PS system-value mix test (`SV_BARYCENTRICS`, `SV_SAMPLEINDEX`, `SV_ISFRONTFACE`).
- **Important symbols/config:** SM6.1-only barycentrics usage.
- **Dependencies:** Rasterizer/MSAA + SM6.1 feature support.
- **Risks & study notes:** Strong coverage of advanced PS system-value inputs.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_sv_2.ps_6_1.hlsl`
- **Purpose & role:** Same SV set as `_sv_1` but reordered struct fields.
- **Important symbols/config:** position placed last.
- **Dependencies:** Semantic-driven, not declaration-order-driven linkage.
- **Risks & study notes:** Verifies robust semantic binding with reordered fields.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_sv_3.ps_5_0.ps_6_0.hlsl`
- **Purpose & role:** PS reads `SV_PRIMITIVEID` plus custom arg.
- **Important symbols/config:** output stores primitive ID in `color2.x`.
- **Dependencies:** GS/DS path must provide primitive ID.
- **Risks & study notes:** Checks primitive ID accessibility in PS for this pipeline path.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_sv_4.ps_5_0.ps_6_0.hlsl`
- **Purpose & role:** Minimal PS using only `SV_PRIMITIVEID`.
- **Important symbols/config:** `VsOut` contains only `primid`.
- **Dependencies:** System-value-only interstage interface.
- **Risks & study notes:** Isolates primitive-ID wiring from custom varyings.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_sv_5.ps_5_0.ps_6_0.hlsl`
- **Purpose & role:** Uses `SV_PRIMITIVEID` plus custom data with `nointerpolation`.
- **Important symbols/config:** `color2 = arg2 + primid`.
- **Dependencies:** Flat interpolation + primitive ID.
- **Risks & study notes:** Tests arithmetic use of system value with vector semantic.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_mismatch_sv_6.ps_5_0.ps_6_0.hlsl`
- **Purpose & role:** Same as `_sv_5` but reordered fields placing `primid` last.
- **Important symbols/config:** semantic order permutation.
- **Dependencies:** Semantic binding independent of struct order.
- **Risks & study notes:** Companion order-robustness case.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_null_root_signature.ps_5_0.hlsl`
- **Purpose & role:** PS root-signature test with root constants only.
- **Important symbols/config:** `rs_text` root constants `b0`, cbuffer `color`.
- **Dependencies:** Runtime root constants binding.
- **Risks & study notes:** Ensures null/default RS replacement obeys shader-declared RS.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_sample_mask.ps_6_0.hlsl`
- **Purpose & role:** Captures coverage/sample/helper-lane info into UAV for verification.
- **Important symbols/config:** `SV_SampleIndex`, `SV_Coverage`, `IsHelperLane`, `QuadReadLaneAt`.
- **Dependencies:** Wave/quad intrinsics and UAV writes.
- **Risks & study notes:** Index math assumes small render target footprint and known sample count.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_sample_mask66.ps_6_6.hlsl`
- **Purpose & role:** Same logic as `ps_sample_mask` but compiled for SM6.6.
- **Important symbols/config:** identical shader body, different model target.
- **Dependencies:** SM6.6 compiler/runtime path.
- **Risks & study notes:** Regression guard for shader-model-version differences.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_shader_io_1.ps_5_0.hlsl`
- **Purpose & role:** IO packing test with mixed float/uint inputs and MRT outputs.
- **Important symbols/config:** custom semantics `UINT`, `FLOAT`; outputs `SV_TARGET0/1`.
- **Dependencies:** VS partner `vs_shader_io_1`.
- **Risks & study notes:** Confirms numeric type reinterpretation and channel routing.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_shader_io_2.ps_5_0.hlsl`
- **Purpose & role:** Tests swizzled TEXCOORD usage and uint target writeback.
- **Important symbols/config:** varied semantic case (`Sv_Position`, `Sv_Target0`).
- **Dependencies:** VS partner `vs_shader_io_2`.
- **Risks & study notes:** Adds case-insensitive semantic parsing coverage.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_shader_io_3.ps_5_0.hlsl`
- **Purpose & role:** Alternate IO mapping pattern to validate per-channel correctness.
- **Important symbols/config:** selective component picks and zeroed uint channels.
- **Dependencies:** Same VS-style coordinate payload.
- **Risks & study notes:** Differential case vs `ps_shader_io_2` helps isolate mapping bugs.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_shader_io_4.ps_5_0.hlsl`
- **Purpose & role:** Conditional output based on `SV_Position` region.
- **Important symbols/config:** branch on `position.xy < (64,64)`, writes integer target from `position.w`.
- **Dependencies:** Position interpolation and integer RTV support.
- **Risks & study notes:** Useful for verifying viewport-space position semantics.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_shader_io_5.ps_5_0.hlsl`
- **Purpose & role:** Struct-based color semantic consumption.
- **Important symbols/config:** `COLOR/COLOR1/COLOR2` blend into final RGBA.
- **Dependencies:** VS partner `vs_shader_io_5`.
- **Risks & study notes:** Checks color semantic linkage beyond TEXCOORD-style paths.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_triangle_fan.ps_5_0.hlsl`
- **Purpose & role:** Constant output shader for triangle-fan raster tests.
- **Important symbols/config:** returns `0.5.xxxx`.
- **Dependencies:** Triangle fan pipeline state setup.
- **Risks & study notes:** Isolates topology behavior from shading complexity.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_view_id.ps_6_1.hlsl`
- **Purpose & role:** Validates propagated view/instance/custom data in PS.
- **Important symbols/config:** input fields `COOKIE/VID/IID`.
- **Dependencies:** VS `vs_view_id` producer and multiview.
- **Risks & study notes:** Good endpoint check for user-defined semantics carrying view metadata.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/ps_view_id_passthrough.ps_6_0.hlsl`
- **Purpose & role:** Reads packed `UV_VIEWID` payload and returns it.
- **Important symbols/config:** `uint rt_data : UV_VIEWID` -> `SV_TARGET0`.
- **Dependencies:** VS/GS/MS passthrough multiview companions.
- **Risks & study notes:** Direct integer comparison-friendly output for tests.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_append_aligned_element.vs_5_0.hlsl`
- **Purpose & role:** VS for input-layout append-aligned-element tests with instancing offset.
- **Important symbols/config:** `SV_INSTANCEID` shifts `position.x`; passes split colors.
- **Dependencies:** PS partner `ps_append_aligned_element`.
- **Risks & study notes:** Exercises per-instance math and dual color semantic propagation.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_create_pso.vs_5_0.hlsl`
- **Purpose & role:** Minimal VS for PSO creation.
- **Important symbols/config:** `POS` -> `SV_POSITION` passthrough.
- **Dependencies:** Basic vertex input layout.
- **Risks & study notes:** Baseline compile/link sanity.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_dynamic_depth_bias.vs_5_0.hlsl`
- **Purpose & role:** Generates positions with controllable depth slope for depth-bias testing.
- **Important symbols/config:** cbuffer `depth/slope`, uses `SV_VERTEXID`.
- **Dependencies:** Raster depth-bias state under test.
- **Risks & study notes:** Declared `SamplerState/Texture2D` unused; likely intentional/noise tolerance check.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_index_strip_cut.vs_5_0.hlsl`
- **Purpose & role:** Writes marker to UAV when vertex ID equals strip-cut sentinel.
- **Important symbols/config:** `RWStructuredBuffer<uint>`, cbuffer `strip_cut_value`.
- **Dependencies:** UAV write in VS and IA strip-cut behavior.
- **Risks & study notes:** Detects whether strip-cut indices are reaching VS unexpectedly.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_interstage.vs_5_0.hlsl`
- **Purpose & role:** Straight passthrough for interstage interpolation test data.
- **Important symbols/config:** struct includes `nointerpolation` + mixed scalar/vector TEXCOORDs.
- **Dependencies:** PS partner `ps_interstage`.
- **Risks & study notes:** Control case isolating linkage/interpolation from VS computation.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_line_raster.vs_5_0.hlsl`
- **Purpose & role:** Produces two line endpoints from vertex ID.
- **Important symbols/config:** `x = id*2-1`, `y = x*0.55`.
- **Dependencies:** Line raster PS/tests.
- **Risks & study notes:** Deterministic geometry for rasterization assertions.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_mismatch.vs_5_0.vs_6_0.hlsl`
- **Purpose & role:** Canonical VS producer for PS/GS/HS/DS mismatch suites.
- **Important symbols/config:** outputs `ARG0=float3`, `ARG1=float2`, `ARG2=uint4`.
- **Dependencies:** Numerous `*_mismatch_*` consumer shaders.
- **Risks & study notes:** Serves as common baseline; changes here cascade broadly.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_mismatch_min16float.vs_5_0.vs_6_0.hlsl`
- **Purpose & role:** Same baseline producer but with `min16float2 ARG1`.
- **Important symbols/config:** min-precision output semantic.
- **Dependencies:** min16float consumer variants in PS/MS paths.
- **Risks & study notes:** Precision lowering differences may appear across backends.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_multiview_export_layer_viewport.vs_6_1.hlsl`
- **Purpose & role:** VS emits layer/viewport plus packed metadata for multiview tests.
- **Important symbols/config:** cbuffer `layer/viewport`, outputs `SV_RENDERTARGETARRAYINDEX` and `SV_VIEWPORTARRAYINDEX`.
- **Dependencies:** GS/PS multiview export tests.
- **Risks & study notes:** No `SV_VIEWID` input here by design; isolates explicit layer/viewport export path.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_no_ps.vs_5_0.hlsl`
- **Purpose & role:** VS for pipelines without PS.
- **Important symbols/config:** input semantic `A`, output `SV_Position`.
- **Dependencies:** Rasterizer-only or depth-only pipeline config.
- **Risks & study notes:** Ensures VS-only graphics PSO handling.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_null_root_signature.vs_5_0.hlsl`
- **Purpose & role:** VS with explicit root constants RS and procedural fullscreen-ish triangle/quad coords.
- **Important symbols/config:** `[RootSignature(rs_text)]`, uses `SV_VERTEXID`.
- **Dependencies:** Root signature compatibility at VS stage.
- **Risks & study notes:** Tests shader-declared RS use even without explicit resource loads.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_prim_id_read.vs_5_0.hlsl`
- **Purpose & role:** Passes `SV_InstanceID` into custom `IID` semantic.
- **Important symbols/config:** return type `uint : IID`.
- **Dependencies:** HS/DS/GS primitive-ID chain tests.
- **Risks & study notes:** Establishes instance provenance entering tessellation path.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_primitive_restart.vs_5_0.hlsl`
- **Purpose & role:** Simple position passthrough for primitive-restart tests.
- **Important symbols/config:** `int4 POSITION` -> `SV_Position`.
- **Dependencies:** IA primitive-restart index handling.
- **Risks & study notes:** Keeps shader neutral so failures indicate IA behavior.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_sample_mask.vs_6_0.hlsl`
- **Purpose & role:** Minimal VS feeding sample-mask PS tests.
- **Important symbols/config:** one-line position passthrough.
- **Dependencies:** `ps_sample_mask*` companions.
- **Risks & study notes:** Pure plumbing stage.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_shader_io_1.vs_5_0.hlsl`
- **Purpose & role:** Produces mixed UINT/FLOAT custom semantics for PS IO tests.
- **Important symbols/config:** outputs scalar `UINT` from `in_uint.y`, constant float3.
- **Dependencies:** `ps_shader_io_1`.
- **Risks & study notes:** Verifies non-TEXCOORD custom semantic transport.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_shader_io_2.vs_5_0.hlsl`
- **Purpose & role:** Swizzle/repack TEXCOORD data for PS validation.
- **Important symbols/config:** case variation in `Sv_Position`.
- **Dependencies:** `ps_shader_io_2/3/4`-style consumers.
- **Risks & study notes:** Excellent for channel-order regression detection.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_shader_io_5.vs_5_0.hlsl`
- **Purpose & role:** Struct-return VS emitting COLOR semantics for PS struct input.
- **Important symbols/config:** fields `COLOR/COLOR1/COLOR2`.
- **Dependencies:** `ps_shader_io_5`.
- **Risks & study notes:** Tests struct-based semantic packing and return-value style VS.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_topology.vs_5_0.vs_6_0.hlsl`
- **Purpose & role:** Constant-position VS for topology-focused GS tests.
- **Important symbols/config:** returns `GsIo` with fixed `SV_POSITION`.
- **Dependencies:** `gs_topology_*` shaders.
- **Risks & study notes:** Geometry invariant removes vertex-data variability.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_triangle_fan.vs_5_0.hlsl`
- **Purpose & role:** VS for triangle-fan raster path.
- **Important symbols/config:** `float2 POSITION` -> homogeneous clip position.
- **Dependencies:** `ps_triangle_fan`.
- **Risks & study notes:** Simple, deterministic coordinate mapping.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_view_id.vs_6_1.hlsl`
- **Purpose & role:** Generates per-vertex positions influenced by instance/view IDs and emits custom view metadata.
- **Important symbols/config:** inputs `SV_VertexID/SV_InstanceID/SV_ViewID`, cbuffer `cookie`, outputs `VID/IID/COOKIE`.
- **Dependencies:** `ps_view_id` and multiview setup.
- **Risks & study notes:** Includes conditional XOR on view ID (`cookie > 200`), so host constants materially affect expected outputs.

### `sources/gaming/vkd3d-proton/tests/shaders/pso/vs_view_id_passthrough.vs_6_1.hlsl`
- **Purpose & role:** Passes `SV_VIEWID` to custom `UV_VIEWID` and emits procedural triangle coords.
- **Important symbols/config:** out param `out_view_id : UV_VIEWID`.
- **Dependencies:** `ps_view_id_passthrough`/multiview pipeline.
- **Risks & study notes:** Clean passthrough case for direct verification of view-ID propagation.

