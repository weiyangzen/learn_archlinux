# Research: sources/gaming/vkd3d-proton/tests/shaders/depth_stencil/ps_stencil_export.ps_5_0.ps_6_0.hlsl

Source group: `group-018366-07a8e50f2b77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cs_load_depth.cs_5_0.hlsl`
- **Purpose:** Minimal compute shader that copies a depth texel from `t` to UAV `u` at the same coordinate.
- **Important symbols/config:** `Texture2D<float> t`, `RWTexture2D<float> u`, `[numthreads(1,1,1)]`, `SV_GroupID` used as pixel index.
- **Dependencies:** Requires bound SRV/UAV with compatible dimensions and single-channel float format behavior.
- **Integration role:** Likely validates depth-plane SRV read + UAV write path in depth/stencil tests.
- **Risks:** Uses `SV_GroupID` (not `SV_DispatchThreadID`), so correctness depends on dispatch dimensions matching intended coordinates.
- **Study notes:** Good probe for resource state transitions and typed load/store compatibility for depth data.

### `cs_load_stencil.cs_5_0.hlsl`
- **Purpose:** Compute copy from stencil-like texture data to UAV using integer vector type.
- **Important symbols/config:** `Texture2D<uint4> t`, `RWTexture2D<uint4> u`, `[numthreads(1,1,1)]`, index via `SV_GroupID`.
- **Dependencies:** Needs integer-compatible SRV/UAV bindings and matching extents.
- **Integration role:** Companion to depth copy test, focused on stencil channel representation and integer fetch/store.
- **Risks:** Same `SV_GroupID` indexing assumption; channel meaning is external to shader.
- **Study notes:** Useful to check how stencil planes are exposed (often via `.y` in related shaders).

### `ps_depth_bias_behaviour.ps_5_0.hlsl`
- **Purpose:** Outputs interpolated clip-space/depth `z` to color target.
- **Important symbols/config:** Input `SV_POSITION`, output scalar `SV_TARGET`.
- **Dependencies:** Vertex shader must generate meaningful `z` variation.
- **Integration role:** Pixel-side observer for depth bias behavior by visualizing/recording depth-related value.
- **Risks:** Behavior interpretation depends on render target format and test harness expectations.
- **Study notes:** Pairs naturally with `vs_depth_bias_behaviour.vs_5_0.hlsl`.

### `ps_depth_clip.ps_5_0.hlsl`
- **Purpose:** Forces depth output via `SV_Depth` and emits constant green color.
- **Important symbols/config:** Global `float depth`, `out float out_depth : SV_Depth`.
- **Dependencies:** Depth-stencil state and clip rules in pipeline.
- **Integration role:** Isolates explicit depth export behavior from geometry-derived depth.
- **Risks:** Global `depth` must be set by host constants; unset value would invalidate test.
- **Study notes:** Good for validating depth clipping and explicit depth write semantics.

### `ps_depth_compare.ps_5_0.hlsl`
- **Purpose:** Performs depth comparison sampling and returns comparison result.
- **Important symbols/config:** `Texture2D t`, `SamplerComparisonState s : register(s1)`, scalar `ref`, `SampleCmp(...)`.
- **Dependencies:** Comparison sampler setup (func, filtering), depth texture SRV, fixed viewport normalization constants (`640x480`).
- **Integration role:** Tests depth compare sampling path and sampler state translation.
- **Risks:** Hardcoded resolution assumptions; result sensitive to sampler compare func and address mode.
- **Study notes:** Return type is `float4`; comparison result is replicated/converted per HLSL rules.

### `ps_depth_stencil_layout.ps_5_0.hlsl`
- **Purpose:** Empty pixel shader entry point.
- **Important symbols/config:** `void main() {}` no IO.
- **Dependencies:** Pipeline can still run with no color/depth outputs if state allows.
- **Integration role:** Likely used to test attachment/layout/state handling independent of PS writes.
- **Risks:** Any observed behavior comes from fixed-function state, not shader logic.
- **Study notes:** Pair with layout-focused VS and render-pass configuration.

### `ps_early_depth_stencil.ps_5_0.hlsl`
- **Purpose:** Verifies early depth/stencil execution ordering using a UAV atomic side effect.
- **Important symbols/config:** `RWTexture2D<int> u`, `[earlydepthstencil]`, `InterlockedAdd(u[0,0], 1)`.
- **Dependencies:** UAV binding, depth/stencil test setup, raster workload.
- **Integration role:** Checks that fragments failing depth/stencil are culled before UAV increment when early tests apply.
- **Risks:** Driver/hardware may constrain early-z with UAV usage; test outcome depends on those rules.
- **Study notes:** Classic pattern for early-vs-late depth/stencil validation.

### `ps_front_back.ps_5_0.hlsl`
- **Purpose:** Emits different colors for front/back faces.
- **Important symbols/config:** `SV_IsFrontFace`; front => red, back => green.
- **Dependencies:** Rasterizer cull mode, winding order, viewport transforms.
- **Integration role:** Confirms face classification and front/back stencil/depth interactions.
- **Risks:** Winding/cull mismatches can flip expected colors.
- **Study notes:** Simple diagnostic for primitive orientation handling.

### `ps_load_depth.ps_5_0.hlsl`
- **Purpose:** Loads depth value directly by integer pixel coordinates.
- **Important symbols/config:** `Texture2D<float> t`, `t[int2(position.x, position.y)]`.
- **Dependencies:** Correct depth SRV view and coordinate mapping from `SV_Position`.
- **Integration role:** Tests raw depth texel fetch without filtering/comparison.
- **Risks:** Float-to-int truncation and coordinate conventions at pixel center edges.
- **Study notes:** Distinct from `Sample`; this is an unfiltered direct lookup.

### `ps_load_stencil.ps_5_0.hlsl`
- **Purpose:** Loads stencil-like integer vector data by pixel coordinate.
- **Important symbols/config:** `Texture2D<uint4> t`, returns `uint4`.
- **Dependencies:** Integer SRV interpretation for stencil plane.
- **Integration role:** Direct stencil plane read test analogous to depth load path.
- **Risks:** Channel mapping of stencil data is API/view-dependent.
- **Study notes:** Companion to `ps_sample_stencil` and `ps_stencil_export_load`.

### `ps_read_only_depth.ps_5_0.hlsl`
- **Purpose:** Outputs a constant color, intentionally not writing depth.
- **Important symbols/config:** Global `float4 color`; returns `SV_Target`.
- **Dependencies:** Constant/CB setup for `color`.
- **Integration role:** Baseline shader for scenarios where depth attachment should remain read-only.
- **Risks:** If pipeline state still enables depth writes, test intent may be undermined externally.
- **Study notes:** Shader itself is trivial; behavior is mainly state-driven.

### `ps_sample_depth.ps_5_0.hlsl`
- **Purpose:** Samples depth texture with standard sampler and returns sampled value(s).
- **Important symbols/config:** `Texture2D t`, `SamplerState s`, `Sample(s, uv)`, UV from `position/640x480`.
- **Dependencies:** SRV/sampler setup and expected texture type conversion to `float4`.
- **Integration role:** Tests filtered depth sampling path (non-comparison).
- **Risks:** Hardcoded resolution and normalized coordinate assumptions.
- **Study notes:** Contrast with `ps_load_depth` (direct) and `ps_depth_compare` (comparison).

### `ps_sample_depth_stencil.ps_5_0.hlsl`
- **Purpose:** Reads depth (sample) and stencil (load), then combines into one scalar output.
- **Important symbols/config:** `depth_tex`, `stencil_tex`, `GetDimensions`, `Sample`, `Load`, returns `depth + stencil`.
- **Dependencies:** Dual resource bindings with consistent size, stencil channel convention (`.y`), sampler binding.
- **Integration role:** Joint depth+stencil access validation in one PS.
- **Risks:** Mixed float/int math and implicit conversions; coordinate scaling tied to `640x480`.
- **Study notes:** Good end-to-end check of separate planes/views used together.

### `ps_sample_stencil.ps_5_0.hlsl`
- **Purpose:** Loads stencil-like value from texture and outputs the `.y` component.
- **Important symbols/config:** `Texture2D<uint4> t : register(t1)`, `GetDimensions`, `Load(int3(...)).y`.
- **Dependencies:** Explicit register `t1`, integer texture view, coordinate transform.
- **Integration role:** Isolates stencil plane sampling/loading behavior and binding slot correctness.
- **Risks:** `.y` channel assumption; output type is `float4` but expression is scalar (relies on implicit cast rules/compatibility).
- **Study notes:** Explicit slot usage helps detect descriptor mapping regressions.

### `ps_stencil_export.ps_5_0.ps_6_0.hlsl`
- **Purpose:** Exports per-pixel stencil reference value.
- **Important symbols/config:** Global `uint stencil_ref`; output semantic `SV_StencilRef`.
- **Dependencies:** Feature support for stencil ref export in target shader model/runtime path.
- **Integration role:** Validates programmable stencil reference emission.
- **Risks:** Not universally supported on all backends/SM paths; test likely conditional.
- **Study notes:** Filename suggests cross-compilation coverage (`ps_5_0` / `ps_6_0` variants).

### `ps_stencil_export_load.ps_5_0.hlsl`
- **Purpose:** Reads stencil export result texture and returns green channel.
- **Important symbols/config:** `Texture2D<uint4> tex : register(t0)`, indexed read `tex[uint2(pos.xy)].g`.
- **Dependencies:** Correct texture layout/view where stencil ref is stored in expected channel.
- **Integration role:** Verification stage for stencil export pipeline.
- **Risks:** Channel mapping and integer-to-target conversion assumptions.
- **Study notes:** Direct indexer path avoids filtering ambiguity.

### `vs_constant_depth.vs_5_0.hlsl`
- **Purpose:** Generates fullscreen-like triangle/quad positions with constant depth from cbuffer.
- **Important symbols/config:** `cbuffer constants : register(b0) { float depth; }`, `SV_VERTEXID` bit logic.
- **Dependencies:** No vertex buffer required; relies on draw call vertex ID sequencing.
- **Integration role:** Controlled geometry source for depth-focused PS tests.
- **Risks:** Bit-manipulated positions assume specific vertex count/topology.
- **Study notes:** Useful for deterministic depth layer tests.

### `vs_depth_bias_behaviour.vs_5_0.hlsl`
- **Purpose:** Emits positions with varying `z` based on vertex ID-derived coords.
- **Important symbols/config:** `coords` from bit ops, `z = 0.5 + dot(coords, float2(0.15,0.25))`.
- **Dependencies:** Vertex ID-driven procedural geometry.
- **Integration role:** Provides depth gradient needed to observe depth bias effects in PS/output.
- **Risks:** Implicit topology/vertex count expectations.
- **Study notes:** Designed to produce non-uniform depth across primitive.

### `vs_depth_stencil_layout.vs_5_0.hlsl`
- **Purpose:** Emits oversized fullscreen triangle with configurable depth `z`.
- **Important symbols/config:** `cbuffer C : register(b0) { float z; }`, branch on `vid` 0/1/else.
- **Dependencies:** Draw with at least 3 vertices, no vertex buffer needed.
- **Integration role:** Foundation geometry for depth/stencil layout/state tests.
- **Risks:** Any vertex ID mismatch changes coverage.
- **Study notes:** Standard fullscreen-triangle pattern for screen-space tests.

### `vs_passthrough.vs_5_0.hlsl`
- **Purpose:** Pass-through vertex shader from input `POSITION` to `SV_Position`.
- **Important symbols/config:** `float4 main(float4 pos : POSITION) : SV_Position`.
- **Dependencies:** Requires bound vertex buffer/input layout with `POSITION`.
- **Integration role:** Neutral VS used when geometry is provided externally.
- **Risks:** No validation/transform; assumes input is already clip-space ready.
- **Study notes:** Baseline control shader for isolating pixel/depth-stencil behavior.

