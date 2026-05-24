# Research: sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/shaders/texture.frag

Source group: `group-013671-6e7e0ee6f0b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/shaders/texture.frag`

**Purpose**
- Fragment shader for textured rendering in the `cuberhiwidget` RHI example.
- Samples a 2D texture and outputs color with premultiplied alpha.

**Important symbols / configuration**
- `#version 440`: GLSL 4.40 target.
- `layout(location = 0) in vec2 v_texcoord;`: interpolated UV from vertex stage.
- `layout(binding = 1) uniform sampler2D tex;`: texture sampler expected at descriptor/binding slot 1.
- `fragColor = vec4(c.rgb * c.a, c.a);`: converts sampled straight-alpha RGB to premultiplied-alpha output.

**Dependencies**
- Requires matching vertex shader output at location 0 (`v_texcoord`).
- Requires pipeline/resource binding that provides `sampler2D tex` at binding 1.
- Depends on graphics API backend/compiler accepting GLSL 440 (in Qt RHI flow, typically translated/packaged per backend).

**Integration role**
- Final pixel stage in textured draw path; cooperates with blending setup.
- Premultiplied output implies blend state should be configured for premultiplied alpha semantics.

**Risks / gotchas**
- If source texture is already premultiplied, multiplying by `a` again will darken edges (double premultiply).
- Binding mismatch (`binding = 1`) will sample wrong/undefined texture.
- UVs outside expected range rely on sampler addressing mode; could produce seams/artifacts.

**Study notes**
- Key behavior to verify is alpha convention (straight vs premultiplied) across asset pipeline and blend state.
- Good checkpoint shader for understanding Qt RHI resource binding layout discipline.

---

### FILE: `sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/shaders/texture.vert`

**Purpose**
- Vertex shader for textured geometry in the `cuberhiwidget` example.
- Transforms positions by MVP matrix and forwards texture coordinates.

**Important symbols / configuration**
- `layout(location = 0) in vec4 position;`
- `layout(location = 1) in vec2 texcoord;`
- `layout(std140, binding = 0) uniform buf { mat4 mvp; };`: uniform block at binding 0 containing transform matrix.
- `gl_Position = mvp * position;`: standard clip-space transform.

**Dependencies**
- Vertex input layout must provide `position` at location 0 and `texcoord` at location 1 with compatible formats.
- Uniform buffer bound at slot 0 with std140-compatible `mat4 mvp`.
- Fragment shader must consume `layout(location = 0) out vec2 v_texcoord`.

**Integration role**
- Defines per-vertex contract for textured pipeline: geometry transform + UV passthrough.
- Works with fragment shader that samples using the forwarded UV.

**Risks / gotchas**
- Any host-side mismatch in std140 packing/alignment or matrix row/column convention can break transforms.
- Binding collision or wrong descriptor set wiring for UBO at binding 0 causes invalid `gl_Position`.
- UV passthrough is direct; no flip/adjustment, so texture origin differences must be handled elsewhere if needed.

**Study notes**
- Minimal reference shader for mapping Qt RHI vertex attributes + UBO bindings to GLSL layout qualifiers.
- Useful for tracing matrix update paths and verifying backend-independent shader interface contracts.

