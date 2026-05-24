# Research: sources/gaming/vkd3d-proton/tests/shaders/vrs/vrs_depth_ps_fixed.ps_5_0.ps_6_0.hlsl

Source group: `group-018408-d2ced8dab87a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/vkd3d-proton/tests/shaders/vrs/vrs.ps_5_0.hlsl`
- **Purpose:** Pixel-shader-side probe for screen-space derivatives, encoding `ddx`/`ddy` of position into color channels for validation.
- **Important symbols/config:** `SV_POSITION` input, `SV_Target0` output, `ddx(vPos.x)`, `ddy(vPos.y)`, normalization by `255.0`.
- **Dependencies:** HLSL derivative intrinsics; rasterization/quad execution behavior; Shader Model 5.0 compilation path.
- **Integration role:** Likely used by VRS-related tests to observe how coarse/fine shading affects derivative results.
- **Risks:** Derivative expectations are pipeline-state sensitive (viewport size, raster pattern, helper lanes). Encoding into 8-bit-like scale can hide tiny differences.
- **Study notes:** Same body appears in `vrs_image.ps_5_0.hlsl`, suggesting reuse for different test scenarios/resources rather than different math.

### `sources/gaming/vkd3d-proton/tests/shaders/vrs/vrs_depth_ps.ps_5_0.ps_6_0.hlsl`
- **Purpose:** Pixel shader that both writes color-classified depth and explicitly writes `SV_Depth`.
- **Important symbols/config:** `VSOut.depth : D` custom interpolant, `POut.col : SV_Target`, `POut.depth : SV_Depth`, `epsilon = 1.0 / 256.0`, quantization `uint(vin.depth * 64.0 + epsilon)`.
- **Dependencies:** Matching vertex shader must provide semantic `D`; pipeline must permit depth export; supports SM5.0/6.0 variants (per filename).
- **Integration role:** Test path for explicit depth output behavior, likely compared against fixed depth path to catch interpolation/precision differences in VRS contexts.
- **Risks:** Quantization thresholding can still be sensitive around bin edges; explicit depth writes may alter early-z behavior depending on state.
- **Study notes:** Comment documents intent: mitigate micro floating-point interpolation noise before integer cast.

### `sources/gaming/vkd3d-proton/tests/shaders/vrs/vrs_depth_ps_fixed.ps_5_0.ps_6_0.hlsl`
- **Purpose:** Pixel shader variant that writes only color, relying on fixed-function depth instead of `SV_Depth`.
- **Important symbols/config:** Same `VSOut.depth : D` and same `epsilon` + `*64` quantization, but no depth output field.
- **Dependencies:** Requires depth coming from rasterized `SV_Position.z` (from VS); SM5.0/6.0 compilation path.
- **Integration role:** Baseline/control for comparing against explicit-depth shader to isolate effects of programmable depth writes.
- **Risks:** If VS depth setup or depth state differs, comparisons with explicit depth path can be misleading.
- **Study notes:** Nearly identical to `vrs_depth_ps...` except `SV_Depth` removal, making A/B test intent very clear.

### `sources/gaming/vkd3d-proton/tests/shaders/vrs/vrs_depth_vs.vs_5_0.vs_6_0.hlsl`
- **Purpose:** Full-screen-ish triangle generator with deterministic depth ramp.
- **Important symbols/config:** `SV_VertexID` procedural positions, custom varying `depth : D`, `SV_Position`, depth formula `vout.depth = vout.pos.x * 0.5 + 0.5`, then `vout.pos.z = vout.depth`.
- **Dependencies:** Draw call with vertex-id-based generation (no vertex buffer required); paired with depth pixel shaders expecting semantic `D`.
- **Integration role:** Supplies both interpolated custom depth value and matching clip-space Z for tests that compare color-encoded depth vs actual depth path behavior.
- **Risks:** Procedural oversized triangle coordinates (`*4.0-1.0`, `*2.0-1.0`) depend on viewport assumptions; interpolation precision may vary slightly by implementation.
- **Study notes:** Ensures color-classification depth and depth-buffer depth originate from same analytic expression.

### `sources/gaming/vkd3d-proton/tests/shaders/vrs/vrs_image.ps_5_0.hlsl`
- **Purpose:** Duplicate derivative probe shader (same logic as `vrs.ps_5_0.hlsl`).
- **Important symbols/config:** `ddx/ddy` of `SV_POSITION`, normalized to R/G by `/255.0`.
- **Dependencies:** SM5.0 derivative support and raster quad behavior.
- **Integration role:** Likely bound in an “image” test path (different attachment/resource setup) while keeping shader math constant.
- **Risks:** Same derivative sensitivity concerns as `vrs.ps_5_0.hlsl`.
- **Study notes:** Duplication implies test organization by scenario, not by shader algorithm.

### `sources/gaming/vkd3d-proton/tests/shaders/vrs/vrs_ps.ps_6_4.hlsl`
- **Purpose:** Pixel shader that decodes `SV_ShadingRate` and writes its X/Y rate components to color channels.
- **Important symbols/config:** `SV_ShadingRate` input, masks/shifts (`VALID_MASK=0x3`, `X_AXIS_SHIFT=2`), R channel = X-rate field, G channel = Y-rate field, both `/255.0`.
- **Dependencies:** Requires Shader Model 6.4+ and hardware/API support for VRS shading rate semantic.
- **Integration role:** Readback-friendly diagnostic shader to verify per-primitive/per-pixel shading-rate propagation through the pipeline.
- **Risks:** Assumes D3D12 bit layout constants; portability to non-D3D-style layouts is not implied. Normalizing to tiny floats may lose visibility without precise comparison.
- **Study notes:** Complements `vrs_vs.vs_6_4.hlsl`, which sets the outgoing shading rate.

### `sources/gaming/vkd3d-proton/tests/shaders/vrs/vrs_vs.vs_6_4.hlsl`
- **Purpose:** Vertex shader that emits a simple fullscreen triangle and assigns a constant shading rate.
- **Important symbols/config:** `SV_VertexID` procedural coordinates, `SV_ShadingRate` output set to `0x1` (commented `1x2`), `SV_Position` generation from bit ops.
- **Dependencies:** SM6.4 vertex-stage support for writing shading rate; paired with `vrs_ps.ps_6_4.hlsl` for decode/verification.
- **Integration role:** Source of known shading-rate metadata for downstream pixel validation.
- **Risks:** Hardcoded shading-rate enum value relies on D3D12 encoding assumptions; if constants differ in test harness expectations, assertions fail.
- **Study notes:** Minimal geometry plus fixed rate makes it suitable for deterministic VRS semantic plumbing tests.

