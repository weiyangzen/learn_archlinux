# Research: sources/desktop/qtbase/tests/manual/rhi/msaarenderbuffer/msaarenderbuffer.qrc

Source group: `group-017294-a872829547d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/rhi/msaarenderbuffer/CMakeLists.txt`
- **Purpose**: Defines the `msaarenderbuffer` manual Qt RHI test target in CMake builds, and packages required precompiled shader resources (`.qsb`).
- **Important symbols/config**:
  - `qt_internal_add_manual_test(msaarenderbuffer ...)` with `GUI`, source `msaarenderbuffer.cpp`, and libs `Qt::Gui`, `Qt::GuiPrivate`.
  - `set_source_files_properties(... QT_RESOURCE_ALIAS ...)` maps shared shader files to runtime aliases.
  - `qt_internal_add_resource(...)` embeds shader assets under resource prefix `/`.
- **Dependencies**:
  - Source file: `msaarenderbuffer.cpp`.
  - Shared shader binaries from `../shared/*.qsb`.
  - Qt internal test/build macros and private GUI module.
- **Integration role**: Build-system entry for Qt’s manual RHI test suite; ensures shader paths like `:/color.vert.qsb` resolve in runtime.
- **Risks**:
  - Alias/resource path drift can break `getShader(":/...")` lookups.
  - `GuiPrivate` usage ties this to internal/private API stability.
- **Study notes**: Compare with `.pro`/`.qrc` for parity; this file is the CMake-side equivalent of legacy qmake resource wiring.

---

### `sources/desktop/qtbase/tests/manual/rhi/msaarenderbuffer/msaarenderbuffer.cpp`
- **Purpose**: Demonstrates offscreen MSAA rendering into a multisample renderbuffer, resolving into a non-MSAA texture, then sampling that texture in an onscreen pass.
- **Important symbols/config**:
  - Global state struct `d` stores all `QRhi*` resources plus matrices/rotation.
  - Geometry arrays:
    - `vertexData` + `indexData` for textured fullscreen-ish quad.
    - `triangleData` for colored rotating triangle rendered offscreen.
  - `customInit()`:
    - Creates buffers, `QRhiRenderBuffer` (`Color`, `512x512`, sample count `4`), resolve `QRhiTexture`, render target/pass descriptor.
    - Creates two pipelines:
      - `triPs` offscreen pipeline with `setSampleCount(4)` and color shaders.
      - `ps` onscreen pipeline with texture shaders sampling resolved texture.
    - Prepares initial uploads and uniform setup (`flip`, opacity, MVP base).
  - `customRender()`:
    - Merges one-time `initialUpdates`.
    - Updates rotating triangle MVP every frame.
    - Pass 1: render triangle to MSAA RT, resolve to `d.tex`.
    - Pass 2: render indexed quad to swapchain using `d.tex`.
  - `customRelease()`: deletes pooled resources.
- **Dependencies**:
  - `../shared/examplefw.h` framework providing `Window`, `m_r`, `m_sc`, `m_rp`, `m_proj`, `getShader(...)`.
  - Qt RHI classes (`QRhiBuffer`, `QRhiRenderBuffer`, `QRhiTextureRenderTarget`, pipelines, SRBs, command buffer).
  - Embedded shaders: `:/color.vert.qsb`, `:/color.frag.qsb`, `:/texture.vert.qsb`, `:/texture.frag.qsb`.
- **Integration role**: Manual validation sample for backend MSAA resolve behavior and texture sampling pipeline correctness across RHI backends.
- **Risks**:
  - **Sample-count coupling**: `triPs->setSampleCount(4)` must match render target sample count.
  - **Uniform layout assumptions**: hardcoded offsets/sizes (`64` matrix + `4` scalar/flag) must match shader expectations/std140 packing assumptions used by Qt’s shader pipeline.
  - **Resource lifetime discipline** relies on `releasePool`; missed additions can leak.
  - Fixed offscreen size (`512x512`) may not reflect swapchain aspect/scale behavior.
- **Study notes**:
  - Key mechanism is `QRhiColorAttachment(d.rb)` + `setResolveTexture(d.tex)`.
  - The file is a compact reference for two-pass RHI flow: offscreen MSAA + onscreen textured composite.

---

### `sources/desktop/qtbase/tests/manual/rhi/msaarenderbuffer/msaarenderbuffer.pro`
- **Purpose**: qmake project definition for the same manual test app.
- **Important symbols/config**:
  - `TEMPLATE = app`
  - `QT += gui-private`
  - `SOURCES = msaarenderbuffer.cpp`
  - `RESOURCES = msaarenderbuffer.qrc`
- **Dependencies**:
  - qmake build system.
  - Qt GUI private module.
  - Local `.qrc` for shader embedding.
- **Integration role**: Legacy/alternate build path parallel to CMake in Qt test infrastructure.
- **Risks**:
  - Potential divergence from CMake target settings over time.
- **Study notes**: Useful for tracking dual-build maintenance; verify shader/resource parity with CMake file.

---

### `sources/desktop/qtbase/tests/manual/rhi/msaarenderbuffer/msaarenderbuffer.qrc`
- **Purpose**: Embeds shader binaries into Qt resource system with runtime aliases.
- **Important symbols/config**:
  - `<file alias="...">../shared/...qsb</file>` for 4 shaders:
    - `color.vert.qsb`, `color.frag.qsb`, `texture.vert.qsb`, `texture.frag.qsb`.
- **Dependencies**:
  - Shared shader binaries under `../shared/`.
  - Qt resource compiler/runtime (`qrc` / `:/` paths).
- **Integration role**: Provides resource resolution used by `getShader(":/...")` in `msaarenderbuffer.cpp`.
- **Risks**:
  - Alias/path mismatch breaks shader loading at runtime.
  - Shared-file relocation impacts multiple manual tests.
- **Study notes**: This mirrors the CMake resource aliasing; consistency between both systems is critical.

