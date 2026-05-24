# Research: sources/desktop/qtbase/examples/gui/rhiwindow/shaders/color.frag

Source group: `group-013514-2f061e251f22`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/gui/rhiwindow/shaders/color.frag`

**Purpose**
- Fragment shader for per-vertex-colored geometry with global opacity control.

**Important symbols / configuration**
- `#version 440`
- Input: `layout(location = 0) in vec3 v_color;`
- Output: `layout(location = 0) out vec4 fragColor;`
- UBO (`std140`, `binding = 0`): `mat4 mvp; float opacity;`
- Core logic: `fragColor = vec4(v_color * opacity, opacity);` (premultiplied-style output)

**Dependencies**
- Expects `v_color` from matching vertex shader (`color.vert`).
- Expects host-side uniform buffer layout to match `std140` packing and binding `0`.

**Integration role**
- Pairs with `color.vert` in a pipeline that renders colored primitives using a shared transform/opacity UBO.

**Risks**
- UBO layout mismatch (especially `std140` alignment after `mat4`) can corrupt `opacity`.
- Produces premultiplied-style RGB; blend state must be consistent with this convention.

**Study notes**
- Good minimal example of global fade via UBO.
- Demonstrates explicit interface locations for robust cross-stage linkage.

---

## FILE: `sources/desktop/qtbase/examples/gui/rhiwindow/shaders/color.vert`

**Purpose**
- Vertex shader transforming positions by MVP and forwarding vertex color.

**Important symbols / configuration**
- Inputs: `position` at location `0`, `color` at location `1`
- Output: `v_color` at location `0`
- UBO (`std140`, `binding = 0`): `mat4 mvp; float opacity;`
- Core logic: `gl_Position = mvp * position;`, `v_color = color;`

**Dependencies**
- Vertex buffer format must provide location `0` (`vec4`) and location `1` (`vec3`) correctly.
- UBO binding/layout must match host and fragment shader declaration.

**Integration role**
- Geometry stage for the same draw path as `color.frag`; shares the same uniform block definition to keep pipeline resources consistent.

**Risks**
- Attribute format/stride mismatch causes wrong transforms/colors.
- Matrix convention (row/column-major usage on host side) must match GLSL expectations.

**Study notes**
- Includes `opacity` in UBO even though unused here; keeps a single shared block across stages.

---

## FILE: `sources/desktop/qtbase/examples/gui/rhiwindow/shaders/quad.frag`

**Purpose**
- Fragment shader for textured fullscreen/pass quad output.

**Important symbols / configuration**
- Input UV: `layout(location = 0) in vec2 v_uv;`
- Output: `layout(location = 0) out vec4 fragColor;`
- Sampler: `layout(binding = 0) uniform sampler2D tex;`
- Core logic: sample then output `vec4(c.rgb * c.a, c.a)` (premultiplied alpha conversion)

**Dependencies**
- UVs must come from `quad.vert`.
- Texture must be bound to sampler binding `0`.

**Integration role**
- Likely post-process or blit-style pass in the example; converts sampled straight-alpha color to premultiplied output.

**Risks**
- If source texture is already premultiplied, this multiplies alpha twice.
- Requires blend/composition expectations to match premultiplied output.

**Study notes**
- Common pattern when rendering UI/composited content with premultiplied blending pipelines.

---

## FILE: `sources/desktop/qtbase/examples/gui/rhiwindow/shaders/quad.vert`

**Purpose**
- Generates a fullscreen primitive procedurally, without vertex buffers.

**Important symbols / configuration**
- Output: `layout(location = 0) out vec2 v_uv;`
- Uses `gl_VertexIndex` bit tricks:
  - `v_uv = vec2((gl_VertexIndex << 1) & 2, gl_VertexIndex & 2);`
  - `gl_Position = vec4(v_uv * 2.0 - 1.0, 0.0, 1.0);`

**Dependencies**
- Draw call must provide appropriate vertex count/indexing pattern (typically fullscreen triangle technique).
- Paired with `quad.frag` expecting UV at location `0`.

**Integration role**
- Minimal vertex stage for fullscreen texture pass; avoids vertex/index buffer setup overhead.

**Risks**
- Vertex count/topology mistakes can produce incomplete coverage or artifacts.
- UV orientation can differ by backend conventions; may need Y-flip handling elsewhere.

**Study notes**
- References Sascha Willems fullscreen technique; useful for efficient post-processing passes.

