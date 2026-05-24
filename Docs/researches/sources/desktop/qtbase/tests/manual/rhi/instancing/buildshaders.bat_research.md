# Research: sources/desktop/qtbase/tests/manual/rhi/instancing/buildshaders.bat

Source group: `group-017292-c90eddc0b0a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/rhi/instancing/CMakeLists.txt`
- **Purpose**: Defines a Qt manual test executable `tst_manual_instancing` for QRhi instancing, and embeds precompiled shader assets.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(...)` with `GUI`, source `instancing.cpp`, libs `Qt::Gui` + `Qt::GuiPrivate`.
  - Resource list `instancing_resource_files` includes `inst.frag.qsb`, `inst.vert.qsb`.
  - `qt_internal_add_resource(... PREFIX "/")` makes shaders available via `:/inst.vert.qsb` and `:/inst.frag.qsb`.
- **Dependencies**: Qt internal CMake APIs, Qt GUI/private modules, generated `.qsb` files.
- **Integration role**: Build-system entrypoint for the CMake path; must stay aligned with shader filenames used in C++.
- **Risks**: Renaming/missing `.qsb` files breaks runtime shader loading.

### `sources/desktop/qtbase/tests/manual/rhi/instancing/buildshaders.bat`
- **Purpose**: Compiles GLSL shaders to Qt Shader Baker outputs (`.qsb`) for multiple graphics backends.
- **Important symbols/config**:
  - `qsb --glsl "330,300 es" --hlsl 50 --msl 12 ...`
  - Generates `inst.vert.qsb` and `inst.frag.qsb`.
- **Dependencies**: `qsb` tool availability; source shaders `inst.vert`/`inst.frag`.
- **Integration role**: Asset generation step for both qmake/CMake resource packaging.
- **Risks**: Windows-only script; stale `.qsb` if shader source changes but script not rerun.

### `sources/desktop/qtbase/tests/manual/rhi/instancing/inst.frag`
- **Purpose**: Fragment shader outputs per-instance color.
- **Important symbols/config**:
  - Input `layout(location = 0) in vec3 vColor;`
  - Output `layout(location = 0) out vec4 fragColor;`
  - `fragColor = vec4(vColor, 1.0);`
- **Dependencies**: Vertex shader must provide matching `vColor`.
- **Integration role**: Final color stage in pipeline; no lighting/texture complexity.
- **Risks**: Minimal; depends on correct attribute wiring from vertex stage.

### `sources/desktop/qtbase/tests/manual/rhi/instancing/inst.frag.qsb`
- **Purpose**: Precompiled Qt shader package for fragment stage.
- **Important symbols/config**: Binary artifact; human-readable shader metadata not available in this view.
- **Dependencies**: Produced from `inst.frag` by `qsb`.
- **Integration role**: Runtime-loaded resource via `getShader(":/inst.frag.qsb")`.
- **Risks**: Binary drift/staleness vs source shader; hard to review in diffs.

### `sources/desktop/qtbase/tests/manual/rhi/instancing/inst.vert`
- **Purpose**: Vertex shader applying per-instance transform and per-instance color.
- **Important symbols/config**:
  - Vertex input `location 0`: `vec4 position`.
  - Instanced inputs: `location 1` `mat4 instMat` (occupies 1..4), `location 5` `vec3 instColor`.
  - Uniform block `binding = 0` with `mat4 mvp`.
  - Output `vColor`; position computed as `ubuf.mvp * instMat * position`.
- **Dependencies**: CPU-side vertex layout and buffer strides must exactly match locations/packing.
- **Integration role**: Core instancing logic demonstrating per-instance matrix/color use.
- **Risks**: Layout mismatch causes corrupt transforms/colors; backend GLSL version expectations handled via `.qsb` conversion.

### `sources/desktop/qtbase/tests/manual/rhi/instancing/inst.vert.qsb`
- **Purpose**: Precompiled Qt shader package for vertex stage.
- **Important symbols/config**: Binary artifact; detailed reflection not visible here.
- **Dependencies**: Produced from `inst.vert` by `qsb`.
- **Integration role**: Runtime-loaded resource via `getShader(":/inst.vert.qsb")`.
- **Risks**: Same as fragment `.qsb`: stale/generated mismatch is easy to miss.

### `sources/desktop/qtbase/tests/manual/rhi/instancing/instancing.cpp`
- **Purpose**: Manual QRhi test rendering 1024 instanced cubes with random translations and color gradient.
- **Important symbols/config**:
  - `INSTANCE_COUNT = 1024`.
  - Feature gate: `QRhi::Instancing` checked in `customInit()`.
  - Buffers:
    - `vbuf` immutable vertex buffer for `cube` geometry.
    - `instBuf` immutable per-instance data buffer sized `INSTANCE_COUNT * 19 * sizeof(float)` (`mat4 + vec3`).
    - `ubuf` dynamic uniform buffer (`64 + 12` bytes allocated; only first 64 used for MVP update).
  - SRB binding: uniform buffer at binding `0`, vertex stage.
  - Vertex input layout:
    - Binding 0 stride `3 * float` (cube positions).
    - Binding 1 stride `19 * float`, `PerInstance`.
    - Attributes map matrix across locations 1-4 and color at location 5.
  - Draw call: `cb->draw(36, INSTANCE_COUNT)`.
- **Dependencies**: `examplefw.h` test harness (`Window`, `m_r`, `m_sc`, `m_proj`), `cube.h` vertex data, Qt RHI classes, embedded `.qsb`.
- **Integration role**: Main executable logic tying shaders, buffers, pipeline, and frame rendering.
- **Risks**:
  - Tight coupling to exact shader location/stride layout.
  - `ubuf` size (`64 + 12`) is larger than current use; benign but potentially confusing.
  - Randomized positions from `QRandomGenerator::global()` reduce deterministic visual baselines.
- **Study notes**:
  - Good reference for QRhi instancing setup end-to-end (feature check, per-instance binding, merged initial updates).
  - Demonstrates update-on-projection-change optimization (`d.winProj != m_proj`).

### `sources/desktop/qtbase/tests/manual/rhi/instancing/instancing.pro`
- **Purpose**: qmake build definition for the same manual test app.
- **Important symbols/config**:
  - `TEMPLATE = app`
  - `QT += gui-private`
  - `SOURCES = instancing.cpp`
  - `RESOURCES = instancing.qrc`
- **Dependencies**: qmake toolchain, Qt GUI private module, `instancing.qrc`.
- **Integration role**: Legacy/parallel build-system path (alongside CMake file).
- **Risks**: Divergence from CMake config can create inconsistent build behavior.

### `sources/desktop/qtbase/tests/manual/rhi/instancing/instancing.qrc`
- **Purpose**: Qt resource manifest embedding shader binaries.
- **Important symbols/config**:
  - Files: `inst.vert.qsb`, `inst.frag.qsb`.
  - Default `qresource` prefix (empty), making paths effectively `:/inst.vert.qsb`, `:/inst.frag.qsb`.
- **Dependencies**: Generated `.qsb` files present at build time.
- **Integration role**: Resource packaging used by qmake build; path contract must match `instancing.cpp`.
- **Risks**: Missing files or prefix/path changes will break shader lookup at runtime.

