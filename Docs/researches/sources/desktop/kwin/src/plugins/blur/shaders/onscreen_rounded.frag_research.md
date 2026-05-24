# Research: sources/desktop/kwin/src/plugins/blur/shaders/onscreen_rounded.frag

Source group: `group-011288-8fef7a643171`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/blur/shaders/downsample.frag`
- **Purpose:** 5-tap weighted downsample blur pass; keeps center sample dominant while blending diagonal/axial neighbors.
- **Important symbols/config:**
  - `#version 140`
  - `uniform sampler2D texUnit`
  - `uniform float offset` (kernel radius scale)
  - `uniform vec2 halfpixel` (half-texel step in UV space)
  - Output: `fragColor = sum / 8.0` with weights `4 + 1 + 1 + 1 + 1`.
- **Dependencies:** Requires UVs from vertex shader (`in vec2 uv`) and bound source texture.
- **Integration role:** Likely used in mip-chain/pyramid construction before upsample/compose stages in blur effect.
- **Risks:** Blur footprint depends on correct `halfpixel` and `offset`; wrong values cause over/under blur or directional artifacts. Edge sampling behavior depends on texture wrap mode.
- **Study notes:** This is cheaper than larger kernels and preserves energy via normalization by 8.

## `sources/desktop/kwin/src/plugins/blur/shaders/noise.frag`
- **Purpose:** Samples a noise texture in screen-space and outputs grayscale noise in RGB with zero alpha.
- **Important symbols/config:**
  - `uniform vec2 noiseTextureSize`
  - `uvNoise = gl_FragCoord.xy / noiseTextureSize`
  - `fragColor = vec4(texture(texUnit, uvNoise).rrr, 0)`
- **Dependencies:** Uses `gl_FragCoord` (screen-space), so behavior is tied to framebuffer coordinates.
- **Integration role:** Likely dithering/grain input mixed elsewhere to reduce banding in blurred regions.
- **Risks:** If `noiseTextureSize` mismatches actual texture size, tiling frequency is wrong. Alpha forced to 0 may require careful blending state.
- **Study notes:** Ignores incoming `uv`; this is intentional for stable per-pixel screen-space noise.

## `sources/desktop/kwin/src/plugins/blur/shaders/onscreen.frag`
- **Purpose:** 8-tap weighted blur combine pass plus color transform.
- **Important symbols/config:**
  - Same 8-direction kernel as upsample, normalized by `12.0`.
  - `uniform mat4 colorMatrix` applied as `(sum / 12.0) * colorMatrix`.
  - `offset` and `halfpixel` control blur radius and sampling spacing.
- **Dependencies:** Source blurred texture + matrix configured by host effect code.
- **Integration role:** Final on-screen blur shading step (non-rounded geometry case), including tint/intensity shaping via `colorMatrix`.
- **Risks:** Matrix multiply order is shader-language dependent convention; incorrect matrix setup can shift color/alpha unexpectedly.
- **Study notes:** Kernel weights are symmetric (cardinal weight 1, diagonals weight 2 pattern in this implementation).

## `sources/desktop/kwin/src/plugins/blur/shaders/onscreen_rounded.frag`
- **Purpose:** Same blur+color pass as `onscreen.frag`, then masks result to rounded rectangle shape with anti-aliased edge.
- **Important symbols/config:**
  - `#include "sdf.glsl"` and call `sdfRoundedBox(...)`.
  - Extra uniforms: `box`, `cornerRadius`, `opacity`.
  - `fragColor = (sum / 12.0) * colorMatrix * opacity`.
  - Edge AA: `fwidth(f)` and clamp-based coverage multiplier.
- **Dependencies:** Requires SDF helper file and vertex-space position input `in vec2 vertex`.
- **Integration role:** Blur rendering for windows/elements with rounded corners.
- **Risks:** If `df` from `fwidth` is very small, edge transition can become unstable/hard; correctness depends on coordinate space consistency between `vertex`, `box`, and radii.
- **Study notes:** Uses analytic SDF masking instead of geometry tessellation, likely reducing vertex complexity.

## `sources/desktop/kwin/src/plugins/blur/shaders/onscreen_rounded.vert`
- **Purpose:** Vertex stage for rounded on-screen blur pass; forwards both UV and local vertex position.
- **Important symbols/config:**
  - `uniform mat4 modelViewProjectionMatrix`
  - Inputs: `position`, `texcoord`
  - Outputs: `uv = texcoord`, `vertex = position`
- **Dependencies:** Paired with `onscreen_rounded.frag`.
- **Integration role:** Supplies clip-space position and local coordinates needed by SDF mask in fragment stage.
- **Risks:** If `position` space does not match `box/cornerRadius` expectations, rounded mask alignment breaks.
- **Study notes:** `vertex` passthrough is the key difference vs generic vertex shader.

## `sources/desktop/kwin/src/plugins/blur/shaders/upsample.frag`
- **Purpose:** 8-tap weighted upsample/smoothing pass.
- **Important symbols/config:**
  - Same kernel and normalization as on-screen passes, but no color matrix.
  - `fragColor = sum / 12.0`.
- **Dependencies:** UV input, source mip/blur level texture, `offset`, `halfpixel`.
- **Integration role:** Reconstructs higher-resolution blur levels in a multi-pass blur pipeline.
- **Risks:** Radius scaling (`offset`) tuning is critical; poor tuning causes ringing/over-softening across levels.
- **Study notes:** Kernel matches on-screen blur kernel, suggesting consistent blur profile across reconstruction and final compose.

## `sources/desktop/kwin/src/plugins/blur/shaders/vertex.vert`
- **Purpose:** Generic fullscreen/quad vertex shader for blur passes.
- **Important symbols/config:**
  - `uniform mat4 modelViewProjectionMatrix`
  - Passes through `uv`.
- **Dependencies:** Used by fragment passes that only need texture coordinates (e.g., downsample/upsample/noise-like UV-based passes).
- **Integration role:** Shared minimal vertex stage for most blur shaders.
- **Risks:** None major; correctness mainly depends on host-provided vertex attributes and MVP matrix.
- **Study notes:** Compared to `onscreen_rounded.vert`, this variant omits `vertex` output because no SDF masking is needed.

