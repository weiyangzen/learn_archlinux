# Research: sources/desktop/qtbase/tests/manual/rhi/imguirenderer/imguirenderer.cpp

Source group: `group-017291-34397188afbf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/rhi/imguirenderer/CMakeLists.txt`

- **Purpose:** Defines a Qt manual test target `imguirenderer` for RHI + ImGui rendering, and packages required shader/texture assets into Qt resources.
- **Important symbols/configuration:**
  - `qt_internal_add_manual_test(imguirenderer ...)` creates manual GUI test executable from `imguirenderer.cpp`.
  - Links `Qt::Gui` and `Qt::GuiPrivate` (uses non-public Qt internals).
  - `set_source_files_properties(... QT_RESOURCE_ALIAS ...)` normalizes runtime resource names.
  - `qt_internal_add_resource(... PREFIX "/" FILES ...)` embeds `texture.vert.qsb`, `texture.frag.qsb`, `qt256.png` into `:/...`.
  - `set(imgui_base ../shared/imgui)` + `include(${imgui_base}/imgui.cmakeinc)` pulls shared ImGui build setup.
- **Dependencies:** Qt internal CMake API, precompiled `.qsb` shader files, shared image asset, shared ImGui CMake include.
- **Integration role:** Build-layer bridge between shared RHI/ImGui test infrastructure and this specific manual test case.
- **Risks:**
  - Resource alias/path mismatch would break runtime loads (`:/texture.vert.qsb`, etc.).
  - Dependence on `Qt::GuiPrivate` and `qt_internal_*` APIs can be fragile across internal refactors.
  - Assumes shared directory layout (`../shared/...`) remains stable.
- **Study notes:** Verify `imgui.cmakeinc` contract (what sources/defines it injects) and how shader `.qsb` files are generated in the broader test suite.

## `sources/desktop/qtbase/tests/manual/rhi/imguirenderer/imguirenderer.cpp`

- **Purpose:** Implements a manual RHI rendering test that draws a textured cube and overlays an interactive ImGui UI.
- **Important symbols/configuration:**
  - `#define EXAMPLEFW_IMGUI` enables ImGui path in shared `examplefw.h`.
  - Global `d` struct stores render state/resources: buffers, texture/sampler, SRB, pipeline, release pool, GUI state (`showDemoWindow`, `rotation`).
  - `customInit()`:
    - Creates immutable vertex buffer from `cube` geometry and dynamic uniform buffer (`68` bytes: 64-byte matrix + 4-byte opacity).
    - Loads `:/qt256.png` as RGBA8, flipped vertically.
    - Builds sampler + shader resource bindings:
      - binding `0`: uniform buffer (vertex + fragment stages)
      - binding `1`: sampled texture (fragment stage)
    - Creates graphics pipeline with shaders `:/texture.vert.qsb` and `:/texture.frag.qsb`.
    - Vertex input uses one buffer with two bindings/offsets: positions then UVs.
  - `customRender()`:
    - Merges one-time `initialUpdates` into current update batch.
    - Updates MVP matrix in uniform buffer using `d.rotation`.
    - Begins pass, binds pipeline/resources/vertex input, draws `36` vertices, then renders ImGui.
  - `customRelease()` deletes all tracked `QRhiResource` objects via `releasePool`.
  - `customGui()` shows ImGui demo window and a slider controlling cube rotation.
- **Dependencies:** Shared framework (`examplefw.h`), cube data (`cube.h`), Qt RHI (`QRhi*` types), ImGui, resource-embedded shaders and texture.
- **Integration role:** Concrete example of combining custom RHI draw calls with `m_imguiRenderer->render()` in the same frame/pass lifecycle of shared test window framework.
- **Risks:**
  - Hardcoded uniform buffer size/offsets (`68`, `64`, `4`) rely on shader layout assumptions.
  - Vertex layout depends on exact memory arrangement inside `cube` data (positions then UV block).
  - Global mutable state `d` is simple for tests but not thread-safe/reentrant.
  - Manual resource lifetime tracking (`releasePool`) is error-prone if future resources are added but not registered.
- **Study notes:** Check corresponding shaders to confirm UBO layout and attribute locations; confirm `cube` array packing (36 vertices, split position/UV regions) to validate `setVertexInput` offsets.

