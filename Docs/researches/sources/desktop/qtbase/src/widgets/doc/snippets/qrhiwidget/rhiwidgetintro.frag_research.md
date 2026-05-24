# Research: sources/desktop/qtbase/src/widgets/doc/snippets/qrhiwidget/rhiwidgetintro.frag

Source group: `group-014798-7e208f6e64aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/widgets/doc/snippets/qrhiwidget/rhiwidgetintro.cpp`

**Purpose**
- Demonstration snippet for `QRhiWidget` showing a minimal GPU rendering loop in Qt Widgets using QRhi.
- Renders a rotating, colored triangle with a uniform-buffer-driven MVP transform.

**Important symbols / configuration**
- `ExampleRhiWidget : public QRhiWidget`: main sample widget.
- Lifecycle overrides:
  - `initialize(QRhiCommandBuffer *cb)`: creates/recreates GPU resources and projection state.
  - `render(QRhiCommandBuffer *cb)`: per-frame uniform update + draw pass.
- Resource members:
  - `m_vbuf` (`QRhiBuffer::Immutable`, vertex data).
  - `m_ubuf` (`QRhiBuffer::Dynamic`, 64 bytes for one `mat4`).
  - `m_srb` with binding `0` for vertex-stage uniform buffer.
  - `m_pipeline` with vertex/fragment `.qsb` shaders from `:/shader_assets/...`.
- Vertex layout:
  - Binding stride `5 * sizeof(float)`.
  - Attribute 0: `Float2` at offset `0` (position xy).
  - Attribute 1: `Float3` at offset `2 * sizeof(float)` (color rgb).
- Camera/projection:
  - Uses `clipSpaceCorrMatrix()` and `perspective(45°, aspect, 0.01, 1000)`, then `translate(0,0,-4)`.
- Animation:
  - `m_rotation += 1.0f` each frame; frame-driven, not time-delta-driven.
  - Calls `update()` at end of render for continuous redraw.

**Dependencies**
- Qt Widgets + Rendering Hardware Interface:
  - `QRhiWidget`, `QRhi`, `QRhiCommandBuffer`, `QRhiBuffer`, `QRhiGraphicsPipeline`, etc.
- Shader assets expected as serialized `QShader` binaries (`.qsb`) in Qt resources.
- Math/data types: `QMatrix4x4`, `QColor`, `QSize`.

**Integration role**
- Documentation sample bridging classic `QWidget` apps to modern GPU pipelines via QRhi.
- Shows required order: resource creation, pipeline setup with render pass descriptor, resource upload, per-frame updates, pass begin/end, draw.

**Risks / caveats**
- No explicit error checks for `create()`/shader load success; invalid shaders/resources could fail silently in snippet context.
- Aspect ratio division assumes nonzero height.
- Continuous `update()` can drive high CPU/GPU usage in real apps if not throttled.
- Rotation speed depends on frame rate (non-deterministic across systems).

**Study notes**
- Key pattern: recreate pipeline when backend/rhi changes (`if (m_rhi != rhi()) m_pipeline.reset();`).
- `renderTarget()->renderPassDescriptor()` must match pipeline render pass descriptor.
- Dynamic uniform updates are done via `QRhiResourceUpdateBatch` passed into `beginPass()`.

---

### FILE: `sources/desktop/qtbase/src/widgets/doc/snippets/qrhiwidget/rhiwidgetintro.frag`

**Purpose**
- Minimal fragment shader: outputs interpolated vertex color.

**Important symbols / configuration**
- `layout(location = 0) in vec3 v_color;`
- `layout(location = 0) out vec4 fragColor;`
- `fragColor = vec4(v_color, 1.0);`

**Dependencies**
- GLSL `#version 440`.
- Input must match vertex shader output location/type.

**Integration role**
- Final color stage for the sample pipeline; no lighting/texturing/post effects.

**Risks / caveats**
- Version/profile compatibility depends on Qt shader pipeline tooling (`.qsb` conversion); raw GLSL portability is not implied by snippet alone.

**Study notes**
- Demonstrates clean location-based interface linking between shader stages.

---

### FILE: `sources/desktop/qtbase/src/widgets/doc/snippets/qrhiwidget/rhiwidgetintro.vert`

**Purpose**
- Vertex shader for transforming positions by MVP matrix and passing color to fragment stage.

**Important symbols / configuration**
- Inputs:
  - `layout(location = 0) in vec4 position;`
  - `layout(location = 1) in vec3 color;`
- Uniform block:
  - `layout(std140, binding = 0) uniform buf { mat4 mvp; };`
- Outputs:
  - `layout(location = 0) out vec3 v_color;`
- Core operation:
  - `gl_Position = mvp * position;`

**Dependencies**
- Must match C++ side:
  - Vertex attribute locations/packing.
  - Uniform binding index `0` and 64-byte matrix upload.
- GLSL `#version 440`.

**Integration role**
- Connects CPU-updated transform (`m_ubuf`) to GPU vertex positioning each frame.

**Risks / caveats**
- `position` declared as `vec4` while CPU provides 2 floats; behavior relies on default missing component expansion rules (commonly `z=0, w=1`), which is convenient but implicit.

**Study notes**
- Good example of minimal uniform-block usage with `std140` layout and explicit binding for QRhi SRB alignment.

