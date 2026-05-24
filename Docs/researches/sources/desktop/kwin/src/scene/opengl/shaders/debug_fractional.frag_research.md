# Research: sources/desktop/kwin/src/scene/opengl/shaders/debug_fractional.frag

Source group: `group-011442-bb75d3a245fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/scene/opengl/shaders/debug_fractional.frag`

- **Purpose**
  - Debug fragment shader that visualizes subpixel/fractional sampling issues in OpenGL compositing.
  - Highlights cases likely to introduce blur from non-integer texture sampling/alignment.

- **Important symbols / configuration**
  - `uniform float fractionalPrecision`: threshold and quantization basis for “meaningful” fractional error.
  - `uniform vec2 geometrySize`: converts normalized UVs to source-pixel space.
  - `in vec2 texcoord0`: UVs (already adjusted by vertex shader).
  - `in float vertexFractional`: per-vertex flag from vertex shader (0 or 1).
  - `strength = 0.4`: blend intensity for debug overlays.
  - Color logic:
    - Blue overlay when `vertexFractional > 0.5` (fractional vertex placement).
    - Red overlay when sampled-source error `> fractionalPrecision` (fractional texture read).

- **Dependencies**
  - GLSL `#version 140`.
  - Paired with `debug_fractional.vert` varying contract (`texcoord0`, `vertexFractional`).
  - Requires host-side uniform setup for `fractionalPrecision` and `geometrySize`.

- **Integration role**
  - Diagnostic pass in KWin’s OpenGL scene pipeline to inspect scaling/placement artifacts.
  - Distinguishes geometry misalignment (blue) from texture sampling misalignment (red), aiding compositor debugging.

- **Risks / caveats**
  - Precision sensitivity: threshold choice can under/over-report issues.
  - Assumes source-pixel interpretation via `geometrySize` is correct for the bound texture.
  - Uses summed fractional parts (`dot(fract(...), vec2(1.0))`), which is simple but not directional.

- **Study notes**
  - `sourcePixel = texcoord0 * geometrySize + 0.5` models center-of-texel sampling.
  - Quantization (`round(... * errorCorrection)/errorCorrection`) suppresses tiny FP noise below target precision.


### `sources/desktop/kwin/src/scene/opengl/shaders/debug_fractional.vert`

- **Purpose**
  - Detects fractional vertex placement in screen space and prepares corrected UVs so fragment analysis reflects meaningful alignment issues, not tiny FP drift.

- **Important symbols / configuration**
  - `uniform mat4 modelViewProjectionMatrix`: transforms vertices to clip space.
  - `uniform float fractionalPrecision`: threshold for flagging fractional error.
  - `uniform vec2 screenSize`: clip->pixel conversion.
  - `uniform vec2 geometrySize`: scales UV correction term.
  - Inputs: `vertex`, `texcoord`.
  - Outputs:
    - `vertexFractional`: binary flag (`1.0` if vertex grid error exceeds threshold).
    - `texcoord0`: UV adjusted by `(error / geometrySize)`.

- **Dependencies**
  - GLSL `#version 140`.
  - Downstream dependency on fragment shader consuming `texcoord0` and `vertexFractional`.
  - Host code must provide coherent `screenSize`, `geometrySize`, `fractionalPrecision`.

- **Integration role**
  - Front half of a debug shader pair; computes per-vertex diagnostics and stabilization data.
  - Enables fragment shader to separate vertex-grid misalignment from texture-read misalignment.

- **Risks / caveats**
  - UV correction assumes UVs span `0..1` over full triangle (explicitly documented); atypical UV layouts may be mischaracterized.
  - Threshold/rounding strategy may hide borderline artifacts or exaggerate them if misconfigured.
  - Screen-space computation depends on accurate `gl_Position.w` handling and correct framebuffer size.

- **Study notes**
  - Screen pixel position is derived from NDC: `((xy/w + 1)/2) * screenSize`.
  - Binary `vertexFractional` avoids interpolation ambiguity that would occur with continuous per-vertex values.
  - This shader intentionally trades exactness for stable, debuggable signaling.

