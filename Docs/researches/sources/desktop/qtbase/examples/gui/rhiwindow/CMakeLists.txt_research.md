# Research: sources/desktop/qtbase/examples/gui/rhiwindow/CMakeLists.txt

Source group: `group-013513-07e13bc2202e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/examples/gui/rhiwindow/CMakeLists.txt`
- **Purpose**: CMake build/deploy definition for the `rhiwindow` Qt example.
- **Important symbols/config**:
  - `find_package(Qt6 REQUIRED COMPONENTS Core GuiPrivate)` pulls public `Core` and private GUI APIs.
  - `qt_add_executable(rhiwindow ...)` builds from `main.cpp`, `rhiwindow.cpp/.h`.
  - Platform app flags: `WIN32_EXECUTABLE TRUE`, `MACOSX_BUNDLE TRUE`.
  - Shader resources (`*.qsb`) are aliased into root resource namespace via `QT_RESOURCE_ALIAS` and `qt_add_resources`.
  - `qt_generate_deploy_app_script(...)` adds install-time deployment helper.
- **Dependencies**: Qt6 `Core`, `Gui`, `GuiPrivate`; prebuilt shader binaries under `shaders/prebuilt/`.
- **Integration role**: Canonical Qt6/CMake path for this example; packages shaders so runtime can load `:/color.vert.qsb` etc.
- **Risks**:
  - `GuiPrivate` ties build to Qt private API stability.
  - Missing/invalid `.qsb` files cause runtime shader load failure.
  - Deployment script behavior varies by platform/toolchain.
- **Study notes**: Good reference for Qt RHI example packaging with precompiled shaders and deploy script generation.

## `sources/desktop/qtbase/examples/gui/rhiwindow/main.cpp`
- **Purpose**: App entrypoint; chooses RHI backend, configures graphics prerequisites, creates/shows `HelloWindow`, handles shutdown edge case.
- **Important symbols/config**:
  - Default backend selection by platform/features (`D3D11`, `Metal`, `Vulkan`, fallback `OpenGLES2`).
  - CLI options: `--null`, `--opengl`, `--vulkan`, `--d3d11`, `--d3d12`, `--metal`.
  - `QSurfaceFormat` depth/stencil setup (plus macOS OpenGL 4.1 core profile).
  - Vulkan path: `QVulkanInstance`, validation layer request, `QRhiVulkanInitParams::preferredInstanceExtensions()`.
  - Post-`app.exec()` safeguard: `window.releaseSwapChain()` if native handle still exists.
- **Dependencies**: `QGuiApplication`, `QCommandLineParser`, `QVulkanInstance` (when enabled), `rhiwindow.h` (`HelloWindow`/`QRhi`).
- **Integration role**: Connects user-selected API + platform setup to `RhiWindow` lifecycle.
- **Risks**:
  - Multiple backend flags are processed sequentially; last matching assignment wins (implicit precedence).
  - Validation layers can hurt performance and may be unavailable.
  - Vulkan failure silently downgrades to OpenGL with warning.
- **Study notes**: Demonstrates robust multi-backend startup and practical teardown handling for `QWindow` + swapchain.

## `sources/desktop/qtbase/examples/gui/rhiwindow/rhiwindow.cpp`
- **Purpose**: Core rendering framework (`RhiWindow`) plus concrete demo renderer (`HelloWindow`) using Qt RHI.
- **Important symbols/config**:
  - `RhiWindow` constructor maps `QRhi::Implementation` to `QWindow` surface type.
  - Event/lifecycle:
    - `exposeEvent()` initializes once, controls pause/resume by exposure and `surfacePixelSize`.
    - `event()` handles `UpdateRequest` (render loop) and `PlatformSurfaceAboutToBeDestroyed` (swapchain teardown timing).
  - `init()` creates backend-specific `QRhi` with per-API init params; enables D3D debug layers in sample.
  - Swapchain objects: `m_sc`, depth-stencil `m_ds`, render pass `m_rp`.
  - `render()` handles resize/out-of-date recovery via `beginFrame` result checks, then continuous `requestUpdate()`.
  - `HelloWindow::customInit/customRender()`:
    - Creates vertex/uniform buffers, texture/sampler, SRBs, and two pipelines.
    - Uses resource-embedded shaders via `getShader(":/...qsb")`.
    - Draw flow: textured fullscreen triangle first, then rotating colored triangle.
    - Dynamic uniform updates: MVP matrix (64 bytes) + opacity (4 bytes), total UBO size `68`.
  - `ensureFullscreenTexture()` paints CPU-side `QImage` with `QPainter`, uploads to GPU, flips for Y-up NDC.
- **Dependencies**: Qt RHI stack (`qrhi.h`, backend init params), `QShader` serialized binaries, `QPainter/QImage/QFile`, platform feature macros.
- **Integration role**: Main implementation unit; provides reusable RHI window base and concrete example scene.
- **Risks**:
  - Hard failure on RHI creation (`qFatal`) is fine for sample, not production-safe.
  - Per-frame `QImage` repaint/upload may be expensive on large/high-DPI windows.
  - UBO layout (`68` bytes) assumes backend-compatible packing; sample-oriented, not generalized ABI-safe struct usage.
  - Behavior depends on private/feature-gated backends (`QT_CONFIG(...)`).
- **Study notes**: Strong reference for swapchain lifecycle correctness, exposure-driven rendering, and backend-agnostic QRhi pipeline setup.

## `sources/desktop/qtbase/examples/gui/rhiwindow/rhiwindow.h`
- **Purpose**: Declares abstract `RhiWindow` rendering shell and concrete `HelloWindow` demo subclass.
- **Important symbols/config**:
  - `RhiWindow` API: ctor with backend, `graphicsApiName()`, `releaseSwapChain()`, pure virtual `customInit/customRender`.
  - Resource ownership via `std::unique_ptr`; comment documents critical destruction order (`fallbackSurface` > `m_rhi` > other resources).
  - Internal lifecycle flags: `m_initialized`, `m_notExposed`, `m_newlyExposed`, `m_hasSwapChain`.
  - `HelloWindow` members for buffers, texture, sampler, SRBs, pipelines, update batch, animation state.
- **Dependencies**: `QWindow`, `QOffscreenSurface` (OpenGL path), Qt RHI headers.
- **Integration role**: Contract boundary between generic window/render loop and scene-specific rendering logic.
- **Risks**:
  - Raw pointer `m_initialUpdates` requires careful release discipline (handled in cpp).
  - No explicit virtual destructor in header; relies on `QWindow` virtual destructor and ownership semantics.
- **Study notes**: Useful template for subclass-based QRhi demos with shared window/swapchain control.

## `sources/desktop/qtbase/examples/gui/rhiwindow/rhiwindow.pri`
- **Purpose**: Shared qmake include fragment for source/header/resource listing.
- **Important symbols/config**:
  - Adds include path and registers `rhiwindow.cpp`, `rhiwindow.h`, `rhiwindow.qrc`.
- **Dependencies**: qmake build flow.
- **Integration role**: Reusable unit consumed by `rhiwindow.pro`.
- **Risks**: Minimal; mainly legacy build-system maintenance overhead.
- **Study notes**: Shows Qt example dual-support for qmake alongside CMake.

## `sources/desktop/qtbase/examples/gui/rhiwindow/rhiwindow.pro`
- **Purpose**: qmake project entry for the example.
- **Important symbols/config**:
  - `include(rhiwindow.pri)` imports common file list.
  - `QT += gui-private` opts into private GUI APIs.
  - Adds `main.cpp`.
  - Install target under `$$[QT_INSTALL_EXAMPLES]/gui/rhiwindow`.
- **Dependencies**: qmake, Qt GUI private module.
- **Integration role**: Legacy/compat build path mirroring CMake target.
- **Risks**: Private API coupling; qmake path may diverge from CMake over time if not kept in sync.
- **Study notes**: Confirms intended install location and private-module requirement in qmake ecosystem.

## `sources/desktop/qtbase/examples/gui/rhiwindow/rhiwindow.qrc`
- **Purpose**: Qt resource collection for precompiled shader binaries.
- **Important symbols/config**:
  - Aliases:
    - `color.vert.qsb`
    - `color.frag.qsb`
    - `quad.vert.qsb`
    - `quad.frag.qsb`
  - These map to `shaders/prebuilt/...` and are loaded as `:/<alias>`.
- **Dependencies**: Existing prebuilt `.qsb` files; runtime `QShader::fromSerialized`.
- **Integration role**: Ensures shader assets are embedded for portable runtime loading.
- **Risks**: Alias/path mismatch breaks shader lookup at runtime.
- **Study notes**: Directly aligned with `getShader(QLatin1String(":/..."))` usage in `rhiwindow.cpp`.

