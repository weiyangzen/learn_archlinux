# Research: sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/shader_assets/texture.vert.qsb

Source group: `group-013670-9f3daf07f2f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/shader_assets/texture.frag.qsb](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/shader_assets/texture.frag.qsb)

- Purpose: Precompiled/serialized fragment shader asset loaded at runtime for the cube texture pass.
- Important symbols/config (inferred from paired source): matches [`shaders/texture.frag`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/shaders/texture.frag), with `layout(binding = 1) uniform sampler2D tex;`, input `v_texcoord` at location 0, output `fragColor` at location 0, and premultiplied-alpha style output `vec4(c.rgb * c.a, c.a)`.
- Dependencies: consumed by `QShader::fromSerialized(...)` in [`examplewidget.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/examplewidget.cpp), bound via `QRhiShaderStage::Fragment`; depends on SRB binding 1 sampled texture setup.
- Integration role: packaged into Qt resources via [`cuberhiwidget.qrc`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/cuberhiwidget.qrc) and loaded from `:/shader_assets/texture.frag.qsb` during pipeline creation.
- Risks:
  - Binary-only artifact is hard to diff/review.
  - If source shader changes but `.qsb` is not regenerated, runtime behavior can silently diverge.
  - Binding/location mismatch with pipeline SRB or vertex/fragment interfaces causes render failure/undefined output.
- Study notes: treat as generated artifact; for logic inspection/debugging use the GLSL source and the pipeline/SRB setup in `examplewidget.cpp`.

## FILE: [sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/shader_assets/texture.vert.qsb](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/shader_assets/texture.vert.qsb)

- Purpose: Precompiled/serialized vertex shader asset for cube vertex transform and UV forwarding.
- Important symbols/config (inferred from paired source): matches [`shaders/texture.vert`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/shaders/texture.vert), with inputs `position` (location 0) and `texcoord` (location 1), output `v_texcoord` (location 0), and UBO `layout(std140, binding = 0) uniform buf { mat4 mvp; }`.
- Dependencies: consumed by `QShader::fromSerialized(...)` and used as `QRhiShaderStage::Vertex`; depends on vertex input layout configured in [`examplewidget.cpp`](/home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/examplewidget.cpp) plus SRB uniform buffer binding 0.
- Integration role: loaded from `:/shader_assets/texture.vert.qsb` when building the graphics pipeline; drives transform path (`mvp * position`) for `cb->draw(36)`.
- Risks:
  - Any drift between binary shader and declared vertex input layout (position/UV buffers) breaks rendering.
  - UBO size/layout assumptions (`std140`, 64-byte mat4) must stay consistent with `updateDynamicBuffer(..., 64, ...)`.
  - Binary corruption/invalid serialization yields empty `QShader` and pipeline creation failure.
- Study notes: verify vertex semantics against `cube` buffer layout (`positions`, `UVs` offsets) and UBO update path in `updateMvp()` for debugging transform issues.

