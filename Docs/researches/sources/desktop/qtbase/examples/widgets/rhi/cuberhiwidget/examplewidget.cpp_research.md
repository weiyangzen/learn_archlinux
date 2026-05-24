# Research: sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/examplewidget.cpp

Source group: `group-013669-5888e7dc2f6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/CMakeLists.txt`
- **Purpose**: CMake build/deploy definition for the `cuberhiwidget` Qt example app using `QRhiWidget`.
- **Important symbols/configuration**:
  - `find_package(Qt6 REQUIRED COMPONENTS Core GuiPrivate Widgets)` explicitly requires `GuiPrivate` for `<rhi/qrhi.h>`.
  - `qt_add_executable(...)` includes `examplewidget.cpp/.h`, `cube.h`, `main.cpp`.
  - `qt_add_resources(...)` embeds precompiled shader binaries: `texture.vert.qsb`, `texture.frag.qsb`.
  - `qt_generate_deploy_app_script(...)` + `install(SCRIPT ...)` sets deployment automation.
- **Dependencies**: Qt6 Core, Gui, GuiPrivate, Widgets; CMake 3.16+.
- **Integration role**: Primary build path for this example in Qt6/CMake workflows; packages shaders into Qt resource system used at runtime.
- **Risks**:
  - `GuiPrivate` is private API surface and can be less stable across Qt internals.
  - Missing `.qsb` resources will break shader loading at runtime.
- **Study notes**: Compare with `.pro` file to understand dual build-system support and migration patterns in Qt examples.

## `sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/cube.h`
- **Purpose**: Static geometry payload for cube rendering.
- **Important symbols/configuration**:
  - `static const float cube[]` stores non-interleaved arrays in one buffer: positions (36 vertices), UVs (36), normals (36).
  - Layout matches pipeline setup in `examplewidget.cpp` (positions + UVs consumed; normals unused).
- **Dependencies**: No includes; consumed directly by RHI buffer upload code.
- **Integration role**: Source data uploaded into immutable vertex buffer and addressed with offsets for multi-binding vertex input.
- **Risks**:
  - Manual raw-array layout is error-prone; any offset/count mismatch can corrupt attributes.
  - Normals are carried but unused, increasing buffer size and cognitive overhead.
- **Study notes**: Validate byte offsets against `setVertexInput` second binding offset `36 * 3 * sizeof(float)` and attribute binding definitions.

## `sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/cuberhiwidget.pro`
- **Purpose**: qmake project definition for the same example.
- **Important symbols/configuration**:
  - `QT += gui-private widgets` reflects private RHI header dependency.
  - `RESOURCES += cuberhiwidget.qrc` for shader asset embedding.
  - Install target path under Qt examples tree.
- **Dependencies**: qmake toolchain; Qt modules `gui-private`, `widgets`.
- **Integration role**: Legacy/alternate build entry point parallel to CMake.
- **Risks**:
  - Dual build specs can drift if one side is updated without the other.
- **Study notes**: Useful for understanding Qt’s transitional support between qmake and CMake in examples.

## `sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/cuberhiwidget.qrc`
- **Purpose**: Qt resource collection for shader binaries.
- **Important symbols/configuration**:
  - Prefix `/`, files `shader_assets/texture.vert.qsb` and `texture.frag.qsb`.
- **Dependencies**: Runtime shader load paths in code use `:/shader_assets/...`.
- **Integration role**: Ensures shader assets are embedded and addressable from resource URLs.
- **Risks**:
  - Path/name mismatch between `.qrc` and code will cause invalid `QShader` load.
- **Study notes**: Mirrors CMake `qt_add_resources`; verify both remain consistent.

## `sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/examplewidget.cpp`
- **Purpose**: Core rendering implementation of `ExampleRhiWidget` using Qt RHI abstraction.
- **Important symbols/configuration**:
  - `initialize()` handles backend/surface/sample-count changes and lazy scene creation.
  - `initScene()` allocates GPU resources: vertex/uniform buffers, texture, sampler, SRB, graphics pipeline.
  - `updateMvp()` updates dynamic UBO with perspective * rotation matrix.
  - `updateCubeTexture()` creates a `QImage` via `QPainter`, uploads to GPU texture.
  - `render()` consumes pending resource updates, records pass/pipeline/state, binds vertex streams, draws 36 vertices.
  - `releaseResources()` clears scene state for reinit.
- **Dependencies**: `QRhiWidget`, `rhi/qrhi.h`, `QShader` serialized `.qsb` assets, `cube.h`, Qt painting/math types.
- **Integration role**: Rendering engine behind the UI controls in `main.cpp`; reacts to text/rotation/sample count changes.
- **Risks**:
  - `getShader()` silently returns empty `QShader` on read failure; pipeline creation may fail without explicit diagnostics here.
  - Repeated texture regeneration on text edits can be expensive for high-frequency updates.
  - Resource lifecycle depends on correct `scene = {}` resets when RHI/samples change.
- **Study notes**: Good reference for RHI patterns: deferred `QRhiResourceUpdateBatch`, non-interleaved vertex bindings, and runtime-generated textures.

## `sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/examplewidget.h`
- **Purpose**: Public widget API and internal render-state definitions.
- **Important symbols/configuration**:
  - Class `ExampleRhiWidget : public QRhiWidget`.
  - Overridden hooks: `initialize`, `render`, `releaseResources`.
  - UI-facing setters: `setCubeTextureText`, `setCubeRotation` with dirty flags + `update()`.
  - Signals: `resized()`, `rhiChanged(QString)`.
  - `scene` struct owns RHI resources via `std::unique_ptr`; `itemData` tracks mutable UI-driven state.
- **Dependencies**: `QRhiWidget`, private header `<rhi/qrhi.h>`, Qt object/signals system.
- **Integration role**: Contract boundary between generic QWidget UI (`main.cpp`) and low-level RHI rendering.
- **Risks**:
  - Tight coupling to private RHI headers (`GuiPrivate`) limits API stability guarantees.
- **Study notes**: Clean example of dirty-flag-driven render updates in a QWidget-based renderer.

## `sources/desktop/qtbase/examples/widgets/rhi/cuberhiwidget/main.cpp`
- **Purpose**: Demo application wiring UI controls to `ExampleRhiWidget` features.
- **Important symbols/configuration**:
  - Creates control panel (text edit, rotation slider, MSAA toggle, overlay toggle, flip, fixed buffer size).
  - Displays active backend via `rhiChanged`.
  - Supports detaching `rhiWidget` as top-level window and framebuffer capture to PNG.
  - Overlay label demonstrates semi-transparent regular widgets on top of `QRhiWidget`.
- **Dependencies**: Qt Widgets stack (`QApplication`, layouts, controls, dialogs, palettes/fonts), `ExampleRhiWidget`.
- **Integration role**: End-user harness exercising renderer behavior, resource resize paths, and runtime property toggles.
- **Risks**:
  - Lambda connection for `cbFlip` uses `cbOvberlay` as context object; likely harmless but inconsistent and may indicate copy-paste oversight.
  - Variable name typo `cbOvberlay` reduces readability.
  - Detached-window behavior intentionally quits app on widget destruction; UX tradeoff is explicit in comment.
- **Study notes**: Useful as a functional test matrix for backend change notifications, MSAA reinit, fixed-size buffers, and texture updates from text input.

