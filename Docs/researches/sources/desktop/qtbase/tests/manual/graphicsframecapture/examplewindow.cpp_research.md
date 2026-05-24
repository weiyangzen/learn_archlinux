# Research: sources/desktop/qtbase/tests/manual/graphicsframecapture/examplewindow.cpp

Source group: `group-017190-c9256b0a9883`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/graphicsframecapture/CMakeLists.txt`
- **Purpose:** Defines a Qt manual test executable `graphicsframecapture` and bundles precompiled shader resources into the app.
- **Important symbols/config:** `qt_internal_add_manual_test(...)`; links `Qt::Gui` and `Qt::GuiPrivate`; sets `QT_RESOURCE_ALIAS` for `color.vert.qsb`/`color.frag.qsb`; embeds via `qt_internal_add_resource(...)` at prefix `/`.
- **Dependencies:** Source files in this directory plus shader binaries from `../rhi/shared/`.
- **Integration role:** Build-system glue so runtime shader loads using `:/color.vert.qsb` and `:/color.frag.qsb` succeed.
- **Risks:** Tight coupling to relative shader paths; if shared shader artifacts are missing/outdated, runtime fails with fatal shader-load errors.
- **Study notes:** This file is the contract between runtime resource names and actual shader files.

### `sources/desktop/qtbase/tests/manual/graphicsframecapture/examplewindow.cpp`
- **Purpose:** Implements concrete rendering logic (animated rotating quad + opacity pulse) on top of `Window`’s RHI lifecycle.
- **Important symbols/config:** `vertexData` (6 vertices, pos+color-like payload); `getShader()` loads serialized `QShader`; `customInit()` creates vertex/uniform buffers, SRB, graphics pipeline, blend state, vertex layout; `customRender()` updates MVP/opacity uniforms and records draw pass.
- **Dependencies:** `Window` base members (`m_rhi`, `m_sc`, `m_rp`, `m_proj`); Qt RHI classes (`QRhiBuffer`, `QRhiGraphicsPipeline`, `QRhiCommandBuffer`); embedded shader resources.
- **Integration role:** Backend-agnostic render workload used to validate frame capture across APIs.
- **Risks:** Hardcoded uniform buffer size/layout (`68` bytes: matrix+float) must match shader expectations exactly; shader resource names are fixed; no graceful fallback beyond `qFatal`.
- **Study notes:** Good reference for minimal QRhi pipeline setup with dynamic uniform updates and one-time static buffer upload.

### `sources/desktop/qtbase/tests/manual/graphicsframecapture/examplewindow.h`
- **Purpose:** Declares `ExampleWindow`, a `Window` subclass specializing initialization/render callbacks.
- **Important symbols/config:** Overrides `customInit()`/`customRender()`; resource handles `m_vbuf`, `m_ubuf`, `m_srb`, `m_ps`; animation state `m_rotation`, `m_opacity`, `m_opacityDir`.
- **Dependencies:** Inherits from `Window`; uses QRhi resource types and `QShader`.
- **Integration role:** Encapsulates test scene logic while `Window` handles platform/RHI/swapchain plumbing.
- **Risks:** Stateful animation and resource readiness (`m_vbufReady`) assume single-threaded render/event flow.
- **Study notes:** Demonstrates a clean separation: platform lifecycle in base, scene rendering in subclass.

### `sources/desktop/qtbase/tests/manual/graphicsframecapture/main.cpp`
- **Purpose:** App entry point; selects graphics backend at runtime, creates window, configures Vulkan instance when needed, and ensures swapchain teardown on exit edge case.
- **Important symbols/config:** `graphicsApiFromCmd()` with CLI flags (`--null`, `--opengl`, `--vulkan`, `--d3d11`, `--d3d12`, `--metal`); platform-default backend selection via preprocessor; `QSurfaceFormat` depth/stencil defaults; `graphicsApiName()`.
- **Dependencies:** `QGuiApplication`, `QCommandLineParser`, `ExampleWindow`; conditional Vulkan support (`QVulkanInstance`, `QRhiVulkanInitParams`).
- **Integration role:** Orchestrates startup/backend selection and lifecycle hygiene around window close vs app quit behavior.
- **Risks:** Multiple CLI options are not mutually exclusive (last matching setter wins); Vulkan failure silently downgrades to OpenGL with warning.
- **Study notes:** Useful pattern for cross-backend runtime selection while keeping render code backend-neutral.

### `sources/desktop/qtbase/tests/manual/graphicsframecapture/window.cpp`
- **Purpose:** Implements reusable RHI window framework: init backend, manage swapchain, frame loop, resize/expose handling, and frame-capture triggers.
- **Important symbols/config:** Constructor sets `QWindow` surface type per `QRhi::Implementation`; `event()` handles `UpdateRequest`, `PlatformSurface` teardown, F9 capture start flag, F10 open capture; `init()` creates backend-specific `QRhi` with debug markers; `render()` handles resize/out-of-date swapchain, begin/end frame, capture start/end, and continuous `requestUpdate()`.
- **Dependencies:** Qt window/event system; QRhi backend init param types (Null/GLES2/Vulkan/D3D11/D3D12/Metal); `QGraphicsFrameCapture` private API.
- **Integration role:** Core lifecycle layer used by `ExampleWindow`; central place where capture tooling and backend abstraction meet.
- **Risks:** Uses private header API (`qgraphicsframecapture_p.h`) that is not stable; backend availability gated by compile-time flags; robust behavior depends on correct expose/surface event sequencing.
- **Study notes:** Strong example of safe swapchain management and why `surfacePixelSize()` is preferred over `QWindow::size()` in cross-platform rendering.

### `sources/desktop/qtbase/tests/manual/graphicsframecapture/window.h`
- **Purpose:** Declares the base window abstraction for QRhi rendering and capture control.
- **Important symbols/config:** Virtual hooks `customInit()`/`customRender()`; protected resource ownership and destruction-order comment (`m_fallbackSurface` must outlive `m_rhi`); private lifecycle methods `init()`, `resizeSwapChain()`, `render()`; state flags for exposure/swapchain/capture.
- **Dependencies:** `QWindow`, `QOffscreenSurface`, `rhi/qrhi.h`, and QtGui private frame capture header.
- **Integration role:** Defines extension point contract used by `ExampleWindow` and enforces shared render-loop behavior.
- **Risks:** Private API dependency and platform-conditional members complicate portability and long-term maintenance.
- **Study notes:** Key file for understanding ownership/lifetime guarantees across RHI, swapchain, and platform surfaces.

