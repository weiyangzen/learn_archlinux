# Research: sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/shaders/color.frag

Source group: `group-013674-74492284ef0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/shaders/color.frag`

**Purpose**
- Fragment shader that outputs interpolated per-vertex color with full opacity.
- Final stage in this simple pipeline: no lighting, texturing, or post-processing.

**Important symbols / configuration**
- `#version 440`: GLSL 4.40 target.
- `layout(location = 0) in vec3 v_color;`: color input from vertex shader.
- `layout(location = 0) out vec4 fragColor;`: render target output slot 0.
- `fragColor = vec4(v_color, 1.0);`: forces alpha to `1.0`.

**Dependencies**
- Must be paired with a vertex shader that writes `v_color` at location 0.
- Requires pipeline/shader compilation path that supports GLSL 440 (or a translation step in Qt RHI workflow).

**Integration role**
- Consumes interpolated varyings from `color.vert`.
- Writes a straightforward RGBA value to the framebuffer attachment used by the example widget.

**Risks / caveats**
- Hardcoded opaque alpha may be wrong if blending/transparency is expected later.
- Strict layout/location matching is required; mismatch with vertex stage or pipeline reflection can break rendering.
- GLSL version/platform support constraints if backend lacks equivalent capability without translation.

**Study notes**
- Good minimal reference for stage I/O linkage (`location=0` in/out).
- Demonstrates “pass-through color” fragment behavior for debugging geometry and interpolation.

---

### FILE: `sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/shaders/color.vert`

**Purpose**
- Vertex shader that transforms positions by an MVP matrix and forwards vertex color to rasterization.

**Important symbols / configuration**
- `#version 440`: GLSL 4.40 target.
- Inputs:
  - `layout(location = 0) in vec4 position;`
  - `layout(location = 1) in vec3 color;`
- Output:
  - `layout(location = 0) out vec3 v_color;`
- Uniform block:
  - `layout(std140, binding = 0) uniform buf { mat4 mvp; };`
- Main ops:
  - `v_color = color;`
  - `gl_Position = mvp * position;`

**Dependencies**
- Vertex buffer layout must provide `position` at location 0 and `color` at location 1 with compatible formats.
- Host side must bind a uniform buffer at binding 0 containing `mvp` in `std140` layout.
- Fragment shader must read `v_color` at matching location/type.

**Integration role**
- Core geometry stage in the sample’s RHI pipeline.
- Connects CPU-side transform updates (MVP UBO) to clip-space output and per-fragment coloring.

**Risks / caveats**
- Uniform block layout/padding mismatch on host side can corrupt transform matrix.
- Assumes `position` is `vec4`; if mesh data is `vec3`, pipeline input conversion must handle missing `w`.
- No color-space handling; colors are passed as-is.

**Study notes**
- Clear example of explicit attribute locations + explicit UBO binding.
- Useful for understanding how Qt RHI examples keep shaders backend-agnostic while using GLSL semantics.

