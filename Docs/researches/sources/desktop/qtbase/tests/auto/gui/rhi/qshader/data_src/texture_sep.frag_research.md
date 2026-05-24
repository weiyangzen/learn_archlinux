# Research: sources/desktop/qtbase/tests/auto/gui/rhi/qshader/data_src/texture_sep.frag

Source group: `group-016268-4310c059d62e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/rhi/qshader/data_src/color.vert`

**Purpose**
- Vertex shader for passing per-vertex color through to later stages while transforming positions by an MVP matrix.

**Important symbols / configuration**
- `layout(location = 0) in vec4 position`
- `layout(location = 1) in vec3 color`
- `layout(location = 0) out vec3 v_color`
- UBO `buf` at `binding = 0` with `mat4 mvp` and `float opacity`
- Writes `gl_Position` via `ubuf.mvp * position`
- Uses `#version 440` and explicit `gl_PerVertex` block

**Dependencies**
- Requires a pipeline vertex input layout matching locations 0/1.
- Requires a bound std140 UBO at binding 0 with matching field order/alignment.
- Downstream stage is expected to consume `v_color` at location 0.

**Integration role**
- Test input for Qt RHI/qshader reflection and cross-backend shader handling of explicit locations and std140 UBO layout.

**Risks**
- `opacity` is declared but unused in this shader; tests must tolerate unused uniform members.
- std140 alignment/padding around `mat4` + `float` can be mishandled by host code if mirrored struct is wrong.

**Study notes**
- Good minimal case for verifying attribute location mapping plus uniform block reflection.
- Useful to compare generated metadata against expected binding/location contracts.

---

### `sources/desktop/qtbase/tests/auto/gui/rhi/qshader/data_src/texture.frag`

**Purpose**
- Fragment shader that samples a texture and modulates result by uniform opacity.

**Important symbols / configuration**
- `layout(location = 0) in vec2 qt_TexCoord`
- `layout(location = 0) out vec4 fragColor`
- UBO `buf` at `binding = 0` with `mat4 qt_Matrix` and `float opacity`
- `layout(binding = 1) uniform sampler2D qt_Texture`
- Output: `texture(qt_Texture, qt_TexCoord) * ubuf.opacity`

**Dependencies**
- Expects interpolated UV at location 0 from vertex stage.
- Expects UBO at binding 0 and texture sampler at binding 1.
- Host-side resource binding indices must exactly match.

**Integration role**
- Exercises qshader handling of combined image sampler plus std140 uniform block in fragment stage.
- Likely paired with a vertex shader in the same test set to validate pipeline interface and reflection output.

**Risks**
- `qt_Matrix` is unused here; same risk as above for unused UBO members.
- Potential test fragility if backend optimizations strip unused uniforms differently (reflection expectations must account for this).

**Study notes**
- Shows Qt-style naming (`qt_*`) common in internal shader test fixtures.
- Good case for checking that opacity multiplication survives translation across shader targets.

---

### `sources/desktop/qtbase/tests/auto/gui/rhi/qshader/data_src/texture_sep.frag`

**Purpose**
- Fragment shader testing separate texture and sampler objects, plus a combined sampler, in one shader.

**Important symbols / configuration**
- Input: `layout(location = 0) in vec2 v_texcoord`
- Output: `layout(location = 0) out vec4 fragColor`
- `binding = 1`: `sampler2D combinedTexSampler`
- `binding = 2`: `texture2D sepTex`
- `binding = 3`: `sampler sepSampler`
- `binding = 4`: `sampler sepSampler2`
- Samples `sepTex` twice with two samplers, multiplies with sample from combined sampler.

**Dependencies**
- Requires backend/API support or emulation for separate texture/sampler descriptors.
- Requires all four bindings to be populated correctly.
- Requires matching UV input at location 0.

**Integration role**
- Strong reflection/translation stress case for qshader resource classification:
  combined image-sampler vs separate texture vs separate sampler.
- Validates descriptor binding handling and generated code correctness for multiple sample ops.

**Risks**
- Not all graphics backends model separate samplers identically; cross-compilation layers may need remapping.
- Binding collisions or wrong descriptor types will fail at runtime in strict APIs.
- Multiplicative chaining can hide individual sampling errors unless inspected carefully.

**Study notes**
- High-value fixture for studying how Qt RHI abstracts Vulkan/D3D/Metal differences in sampler-texture separation.
- Useful for checking whether generated shader metadata preserves distinct resource kinds and bindings.

