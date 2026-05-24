# Research: sources/desktop/qtbase/tests/auto/widgets/widgets/qrhiwidget/data/simple.vert.qsb

Source group: `group-016826-29b043aacb91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qrhiwidget/data/simple.frag`
- **Purpose**: Minimal fragment shader for the `QRhiWidget` test path; outputs a constant solid red pixel color.
- **Important symbols/config**:
  - `#version 440`
  - `layout(location = 0) out vec4 fragColor;`
  - `fragColor = vec4(1.0, 0.0, 0.0, 1.0);`
- **Dependencies**: GLSL 4.40 syntax and the pipeline wiring that maps fragment output location `0` to the color attachment.
- **Integration role**: Paired with `simple.vert(.qsb)` to render a red triangle in `tst_qrhiwidget.cpp` (`SimpleRhiWidget::initialize` sets stage shaders from `:/data/simple.*.qsb`).
- **Risks**:
  - If this source is edited but compiled `.qsb` is not regenerated, runtime test behavior will not reflect source.
  - Version/profile portability depends on the Qt shader bake step, not this file alone.
- **Study notes**: This shader is intentionally constant-color to isolate geometry/pipeline/framebuffer behavior in tests.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qrhiwidget/data/simple.frag.qsb`
- **Purpose**: Precompiled/packaged Qt shader binary consumed at runtime by `getShader(":/data/simple.frag.qsb")`.
- **Important symbols/config**: Opaque binary in this view; human-readable shader logic is not directly inspectable.
- **Dependencies**: Qt RHI shader loading path (`QRhiShaderStage::Fragment` + `getShader`) and Qt test data/resource packaging.
- **Integration role**:
  - This is the artifact actually used by the test runtime.
  - Included via `data/*` in `qrhiwidget/CMakeLists.txt` (`TESTDATA` + `BUILTIN_TESTDATA`), then loaded through the `:/data/...` resource path.
- **Risks**:
  - Stale artifact risk if source GLSL and `.qsb` diverge.
  - Binary corruption or missing resource entry causes shader load/render failure.
- **Study notes**: Treat as generated artifact; authoritative readable logic remains in `simple.frag`.

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qrhiwidget/data/simple.vert`
- **Purpose**: Minimal vertex shader passing input position directly to clip-space output.
- **Important symbols/config**:
  - `#version 440`
  - `layout(location = 0) in vec4 position;`
  - `gl_Position = position;`
- **Dependencies**:
  - Vertex input location `0`.
  - Built-in `gl_Position`.
  - Pipeline vertex layout in test code: binding stride `2*sizeof(float)`, attribute `Float2` at location `0`.
- **Integration role**:
  - Consumes triangle vertices uploaded in `SimpleRhiWidget::initialize` and renders with the constant-red fragment shader.
  - Used indirectly through `simple.vert.qsb` runtime loading.
- **Risks**:
  - Shader expects `vec4` while pipeline provides `Float2`; behavior relies on backend/default component expansion conventions. Works for this test but is a portability sensitivity point.
  - As with fragment source, edits require `.qsb` regeneration.
- **Study notes**: Extremely small shader keeps test focused on QRhiWidget render path and readback validation (center pixel expected red).

### `sources/desktop/qtbase/tests/auto/widgets/widgets/qrhiwidget/data/simple.vert.qsb`
- **Purpose**: Precompiled/packaged vertex shader binary used by runtime test pipeline.
- **Important symbols/config**: Binary blob; not meaningfully inspectable as text here.
- **Dependencies**: Loaded as `QRhiShaderStage::Vertex` via `getShader(":/data/simple.vert.qsb")`; packaged through test `data/*` resources.
- **Integration role**:
  - Runtime artifact paired with `simple.frag.qsb` in `SimpleRhiWidget` pipeline creation.
  - Critical for cross-backend test execution (`OpenGL`, `Vulkan`, `Metal`, `D3D11/12`, `Null` cases in test matrix).
- **Risks**:
  - Drift from `simple.vert` source if regeneration is skipped.
  - Backend translation issues would surface only at runtime since artifact is opaque.
- **Study notes**: For debugging behavior differences, inspect generation pipeline and corresponding GLSL source rather than reverse-reading this file.

