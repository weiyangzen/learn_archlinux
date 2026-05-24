# Research: sources/desktop/qtbase/examples/gui/rhiwindow/shaders/prebuilt/color.frag.qsb

Source group: `group-013515-2e12f4a93d60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/qtbase/examples/gui/rhiwindow/shaders/prebuilt/color.frag.qsb](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/gui/rhiwindow/shaders/prebuilt/color.frag.qsb)
- **Purpose**: Prebuilt Qt shader-binary (`.qsb`) for the colored triangle fragment stage used by `m_colorPipeline`.
- **Important symbols/configuration**: Corresponds to GLSL in [color.frag](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/gui/rhiwindow/shaders/color.frag): `layout(location=0) in vec3 v_color`, `layout(location=0) out vec4 fragColor`, `layout(std140, binding=0) uniform buf { mat4 mvp; float opacity; }`, output is premultiplied (`vec4(v_color * opacity, opacity)`).
- **Dependencies**: Uniform buffer binding `0` must match [rhiwindow.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/gui/rhiwindow/rhiwindow.cpp) (`m_colorTriSrb`, `uniformBuffer(0, VertexStage|FragmentStage, m_ubuf)`), and resource alias in [rhiwindow.qrc](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/gui/rhiwindow/rhiwindow.qrc).
- **Integration role**: Loaded via `getShader(":/color.frag.qsb")`, paired with `color.vert.qsb`, blended onto swapchain target after the fullscreen textured pass.
- **Risks**: UBO layout coupling is strict (`std140`, offsets 0 and 64, total 68 bytes in C++). Any GLSL layout change requires regenerating `.qsb` and updating CPU-side buffer writes.
- **Study notes**: File starts with zlib-like bytes (`78 9c`), i.e., serialized/compressed payload; exact backend variants cannot be inspected here without `qsb` tooling.

### [sources/desktop/qtbase/examples/gui/rhiwindow/shaders/prebuilt/color.vert.qsb](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/gui/rhiwindow/shaders/prebuilt/color.vert.qsb)
- **Purpose**: Prebuilt vertex shader for transforming and coloring the demo triangle.
- **Important symbols/configuration**: Mirrors [color.vert](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/gui/rhiwindow/shaders/color.vert): `position` at location `0`, `color` at `1`, `v_color` at `0`, `buf` UBO at binding `0`, `gl_Position = mvp * position`.
- **Dependencies**: Vertex input layout in [rhiwindow.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/gui/rhiwindow/rhiwindow.cpp) must stay aligned: stride `5*sizeof(float)`, attr0 `Float2` offset 0, attr1 `Float3` offset 8; shared UBO binding with fragment stage.
- **Integration role**: Supplies clip-space position + interpolated color for triangle pass (`cb->setVertexInput(...); cb->draw(3)`).
- **Risks**: Shader declares `vec4 position` while pipeline feeds `Float2`; relies on default component fill behavior. Portability is generally handled by Qt/RHI, but changing attribute formats may break cross-backend consistency.
- **Study notes**: Same serialized binary format pattern as other `.qsb` files; source-of-truth behavior is easiest to review in the `.vert` text shader plus pipeline setup.

### [sources/desktop/qtbase/examples/gui/rhiwindow/shaders/prebuilt/quad.frag.qsb](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/gui/rhiwindow/shaders/prebuilt/quad.frag.qsb)
- **Purpose**: Prebuilt fragment shader for fullscreen textured background pass.
- **Important symbols/configuration**: Matches [quad.frag](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/gui/rhiwindow/shaders/quad.frag): `v_uv` input location `0`, `fragColor` output location `0`, `sampler2D tex` at binding `0`, output premultiplies sampled color (`vec4(c.rgb * c.a, c.a)`).
- **Dependencies**: Requires sampled-texture SRB in [rhiwindow.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/gui/rhiwindow/rhiwindow.cpp): `sampledTexture(0, FragmentStage, m_texture, m_sampler)`.
- **Integration role**: First pass drawn each frame (`cb->draw(3)`) to display QPainter-rendered texture covering the window.
- **Risks**: Binding index `0` must remain consistent with SRB; premultiplied-alpha assumption should match blend state/compositor expectations.
- **Study notes**: This shader is sensitive to texture orientation handling done on CPU side (`image.flip()` when needed).

### [sources/desktop/qtbase/examples/gui/rhiwindow/shaders/prebuilt/quad.vert.qsb](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/gui/rhiwindow/shaders/prebuilt/quad.vert.qsb)
- **Purpose**: Prebuilt vertex shader that generates a fullscreen triangle procedurally (no vertex buffer).
- **Important symbols/configuration**: From [quad.vert](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/gui/rhiwindow/shaders/quad.vert): outputs `v_uv`; computes UV and clip-space position from `gl_VertexIndex`.
- **Dependencies**: Works with empty vertex input layout (`setVertexInputLayout({})`) and draw call `draw(3)` in [rhiwindow.cpp](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/gui/rhiwindow/rhiwindow.cpp).
- **Integration role**: Drives fullscreen pass cheaply, avoiding a dedicated quad vertex buffer.
- **Risks**: Assumes backend support/translation for vertex-index-driven fullscreen triangle semantics; any change to draw vertex count or UV math breaks coverage/texture mapping.
- **Study notes**: This is a common Vulkan-style fullscreen triangle pattern; in this example it is backend-abstracted by Qt RHI and paired with `quad.frag.qsb`.

