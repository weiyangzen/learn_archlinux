# Research: sources/desktop/qtbase/examples/gui/doc/src/rasterwindow.qdoc

Source group: `group-013511-bd5a865aea46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/examples/gui/doc/src/rasterwindow.qdoc`

- **Purpose**
  - QDoc narrative for the `rasterwindow` example: minimal `QWindow` app rendered via `QPainter` using a `QBackingStore` CPU-backed path.
- **Important symbols / configuration**
  - Core classes: `QGuiApplication`, `QWindow`, `QBackingStore`, `QPainter`.
  - Lifecycle hooks emphasized: `exposeEvent()`, `resizeEvent()`, `event()`.
  - Rendering entry points: immediate `renderNow()` vs deferred `renderLater()` via `QWindow::requestUpdate()`.
- **Dependencies**
  - Qt GUI module (`<QtGui>` umbrella include in the example).
  - No Qt Quick/Widgets dependency implied by this doc.
- **Integration role**
  - Serves as foundational documentation pattern for basic window/event/render loop handling in raw `QWindow` apps.
  - Explicitly noted as reusable in other examples (helper functions like `renderLater()`).
- **Risks / caveats**
  - Must guard rendering with `isExposed()`; otherwise wasted work or invalid assumptions when obscured.
  - Full-window repaint strategy ignores exposed sub-region; simple but potentially inefficient for complex scenes.
  - Correct begin/end paint + flush ordering is critical to avoid artifacts.
- **Study notes**
  - This file is explanatory only; real behavior is in referenced snippets (`main.cpp`, `rasterwindow.h/.cpp`).
  - Good baseline before reading more advanced GPU-window examples (`rhiwindow`).

---

## FILE: `sources/desktop/qtbase/examples/gui/doc/src/rhiwindow.qdoc`

- **Purpose**
  - QDoc for `rhiwindow`: low-level `QWindow` + `QRhi` rendering without Qt Quick/Widgets infrastructure.
- **Important symbols / configuration**
  - Key runtime objects: `QRhi`, `QRhiSwapChain`, `QRhiRenderBuffer` (depth/stencil), `QRhiCommandBuffer`, `QRhiGraphicsPipeline`, `QRhiShaderResourceBindings`.
  - Backend selection CLI: `--d3d11`, `--d3d12`, `--metal`, `--vulkan`, `--opengl`, `--null`.
  - Build detail: links `Qt6::GuiPrivate` to allow `#include <rhi/qrhi.h>`.
  - Shader packaging path: prebuilt `.qsb` resources (since `qt_add_shaders` not used in this example context).
  - Event-driven loop: `requestUpdate()` + `QEvent::UpdateRequest`; robust expose/renderable checks; swapchain resize via `createOrResize()`.
- **Dependencies**
  - Qt GUI module plus private GUI API surface (`GuiPrivate`) for RHI headers.
  - API-specific init in `main()` for some backends (`QVulkanInstance`, `QSurfaceFormat` depth for OpenGL).
  - Shader toolchain assumption for generating `.qsb` (documented `qsb --qt6 ...` flow).
- **Integration role**
  - Demonstrates reusable base class split: generic `RhiWindow` infrastructure + example-specific `HelloWindow` rendering logic.
  - Acts as bridge pattern for apps needing custom GPU rendering outside Qt Quick, including possible embedding through `QWidget::createWindowContainer()`.
- **Risks / caveats**
  - `QRhi` compatibility is explicitly “in-between” public/private API with limited compatibility promise.
  - Renderability is platform-dependent; requires careful checks for exposure and zero-sized surfaces (e.g., minimized windows).
  - Swapchain/resource lifetime semantics are subtle: resizing implies recreate native resources, while wrapper objects remain.
  - Uniform buffer layout (`std140`) alignment mistakes can silently break shaders.
  - Backend-specific clip-space differences require `clipSpaceCorrMatrix()` handling.
- **Study notes**
  - This doc is dense and architecture-oriented; use it as a map while reading the referenced snippets.
  - Focus first on: init path, expose/update/render loop, swapchain resize path, then pipeline/resource setup and per-frame updates.

