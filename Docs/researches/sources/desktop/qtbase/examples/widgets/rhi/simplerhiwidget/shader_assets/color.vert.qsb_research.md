# Research: sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/shader_assets/color.vert.qsb

Source group: `group-013673-eb32879e5221`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/shader_assets/color.frag.qsb`

- **Purpose**
  - Precompiled Qt shader pack (`.qsb`) for the fragment stage in `simplerhiwidget`.
  - Loaded at runtime via `QShader::fromSerialized()` and bound as `QRhiShaderStage::Fragment` in `examplewidget.cpp`.

- **Important symbols / configuration**
  - Binary payload is not human-readable here; effective interface is inferred from [`shaders/color.frag`]( /home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/shaders/color.frag ):
    - Input: `layout(location = 0) in vec3 v_color`
    - Output: `layout(location = 0) out vec4 fragColor`
    - Writes `fragColor = vec4(v_color, 1.0)`

- **Dependencies**
  - Must match vertex shader varying output (`v_color` at location 0).
  - Must be present in Qt resource system (`:/shader_assets/color.frag.qsb`) via:
    - [`CMakeLists.txt`]( /home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/CMakeLists.txt )
    - [`simplerhiwidget.qrc`]( /home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/simplerhiwidget.qrc )

- **Integration role**
  - Second half of the minimal pipeline: consumes interpolated color and emits final pixel color.
  - No uniform bindings; strictly pass-through color shading.

- **Risks**
  - Binary asset drift from source GLSL (`shaders/color.frag`) can cause confusing behavior.
  - Missing/resource path mismatch returns empty `QShader()` from `getShader()`, likely breaking pipeline creation.
  - Varying location/type mismatch with vertex stage will fail validation or render incorrectly.

- **Study notes**
  - Treat `.qsb` as build artifact; inspect/edit canonical GLSL source, then regenerate `.qsb`.
  - For debugging, verify pipeline creation success right after `setShaderStages()`/`create()` in `examplewidget.cpp`.

---

### FILE: `sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/shader_assets/color.vert.qsb`

- **Purpose**
  - Precompiled Qt shader pack (`.qsb`) for the vertex stage in `simplerhiwidget`.
  - Loaded from `:/shader_assets/color.vert.qsb` and bound as `QRhiShaderStage::Vertex`.

- **Important symbols / configuration**
  - Binary content is opaque in this view; effective contract comes from [`shaders/color.vert`]( /home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/shaders/color.vert ):
    - Inputs:
      - `layout(location = 0) in vec4 position`
      - `layout(location = 1) in vec3 color`
    - Output:
      - `layout(location = 0) out vec3 v_color`
    - Uniform block:
      - `layout(std140, binding = 0) uniform buf { mat4 mvp; }`
    - Position transform: `gl_Position = mvp * position`

- **Dependencies**
  - Matches CPU vertex layout in [`examplewidget.cpp`]( /home/sansha/Github/learn_archlinux/sources/desktop/qtbase/examples/widgets/rhi/simplerhiwidget/examplewidget.cpp ):
    - Stride `5 * sizeof(float)`
    - Attribute 0: `Float2` at offset 0 (mapped to shader `vec4 position`, relying on default z/w fill)
    - Attribute 1: `Float3` at offset `2 * sizeof(float)`
  - Depends on uniform buffer binding 0 (`m_ubuf`, 64 bytes) updated each frame with MVP matrix.
  - Included in resources via CMake/qrc entries.

- **Integration role**
  - Core transform stage: rotates/project triangle each frame using uploaded MVP.
  - Passes per-vertex color to fragment stage.

- **Risks**
  - Attribute-type mismatch (`Float2` fed to `vec4`) is intentional/minimal but fragile if shader changes.
  - Any binding/location change requires synchronized updates across shader source, `.qsb`, and C++ input layout/SRB setup.
  - Stale `.qsb` after GLSL edits is a common regression source.

- **Study notes**
  - This file embodies the ABI between CPU-side vertex/uniform setup and GPU pipeline; track it as an interface contract.
  - When modifying, review as a triad: vertex buffer layout, uniform binding declarations, and fragment varying compatibility.

