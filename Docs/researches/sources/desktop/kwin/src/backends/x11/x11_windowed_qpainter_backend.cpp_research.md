# Research: sources/desktop/kwin/src/backends/x11/x11_windowed_qpainter_backend.cpp

Source group: `group-011246-58adbdd1ed09`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/backends/x11/CMakeLists.txt`
- **Purpose:** Registers the X11-windowed backend implementation units into `kwin` and links required XCB components.
- **Important symbols/configuration:** `target_sources(kwin PRIVATE ...)`; `target_link_libraries` with `XCB::XCB`, `XCB::DRI3`, `XCB::PRESENT`; optional `XCB::XINPUT` behind `if (TARGET XCB::XINPUT)`.
- **Dependencies:** Build-time dependency on XCB core plus Present/DRI3; runtime feature surface in code also checks extension availability.
- **Integration role:** Build system entrypoint that enables this backend variant in the compositor binary.
- **Risks:** Compile/link variability across systems if `XCB::XINPUT` target is missing; code has `HAVE_X11_XINPUT` guards, so build config and runtime capability must stay aligned.
- **Study notes:** Compare CMake feature detection with `config-kwin.h` (`HAVE_X11_XINPUT`) to confirm consistent optional-input behavior.

## FILE: `sources/desktop/kwin/src/backends/x11/x11_windowed_backend.cpp`
- **Purpose:** Core nested-backend runtime for KWin-on-X11: connects to X server, creates output windows, dispatches X events, exposes render/input backends.
- **Important symbols/configuration:**  
  - `X11WindowedBackend::initialize()` probes Present/SHM/DRI3/XInput and sets up event notifier loop.  
  - `X11WindowedInputDevice` + `X11WindowedInputBackend` model pointer/keyboard/touch devices.  
  - `createOutputs()`, `handleEvent()`, `grabKeyboard()`, `handlePresentEvent()`, `handleXinputEvent()`.  
  - `supportedCompositors()` gates OpenGL on render device and QPainter on SHM shared-pixmap support.
- **Dependencies:** Qt event loop/signals, XCB (core/input/present/dri3/shm/render), xkb keysyms, DRM/GBM helpers, KWin GPU/render abstractions.
- **Integration role:** Central glue between X11 host events and KWin internal backend contracts (`OutputBackend`, `InputBackend`, `EglBackend`, `QPainterBackend`).
- **Risks:**  
  - Input-device stubs are always enabled and mostly capability flags only; limited fidelity vs real hardware metadata.  
  - Keyboard grab toggle bound to `Right Control`; hardcoded UX behavior.  
  - `screenNumer()` typo in API name can propagate confusion/compat burden.  
  - Event loop flush/poll strategy relies on dispatcher hooks; subtle timing/reentrancy issues are possible.
- **Study notes:** Trace output lifecycle (`outputAdded/outputRemoved/outputsQueried`) and present event opcode routing to understand frame-completion path.

## FILE: `sources/desktop/kwin/src/backends/x11/x11_windowed_backend.h`
- **Purpose:** Declares backend/input types and options struct for nested X11 mode.
- **Important symbols/configuration:** `X11WindowedBackendOptions` (`display`, `outputCount`, `outputScale`, `outputSize`, `fullscreen`); exposed getters for XCB connection/screen, DRI formats, compositor support.
- **Dependencies:** KWin core backend interfaces, DRM device abstraction, XCB types, Qt object model.
- **Integration role:** Public contract used by EGL/QPainter/output classes to access host/X11 state and negotiated capabilities.
- **Risks:** Raw pointers for `m_renderDevice`, XCB handles, and output list demand strict lifetime ordering; naming typo `screenNumer()` is API debt.
- **Study notes:** Cross-check private handler methods with `.cpp` switch cases to map full event coverage.

## FILE: `sources/desktop/kwin/src/backends/x11/x11_windowed_egl_backend.cpp`
- **Purpose:** OpenGL/EGL rendering path for X11-windowed outputs, with primary + cursor output layers.
- **Important symbols/configuration:**  
  - `X11WindowedEglPrimaryLayer`: swapchain creation/acquire/release, fence handoff, render-time query.  
  - `X11WindowedEglCursorLayer`: renders cursor into GL texture/FBO, reads back to `QImage`, updates X cursor.  
  - `X11WindowedEglBackend::init()` sets `EGL_PLATFORM=x11`, initializes EGL/context, attaches layers per output.
- **Dependencies:** EGL backend stack, GBM allocator path via render device, GL framebuffer/texture/query utilities, X11 output abstraction.
- **Integration role:** Supplies `compatibleOutputLayers()` to compositor pipeline and drives buffer submission through `X11WindowedOutput::setPrimaryBuffer`.
- **Risks:**  
  - Cursor layer uses `glReadnPixels` each frame (GPU->CPU readback), potentially expensive.  
  - Hard dependency on `DRM_FORMAT_XRGB8888` support in backend format table for primary layer.
- **Study notes:** Follow fence handling (`EGLNativeFence`) and swapchain release semantics for synchronization correctness.

## FILE: `sources/desktop/kwin/src/backends/x11/x11_windowed_egl_backend.h`
- **Purpose:** Declares EGL backend and its two output-layer implementations.
- **Important symbols/configuration:** `X11WindowedEglPrimaryLayer`, `X11WindowedEglCursorLayer`, `X11WindowedEglBackend`; private `initializeEgl()`.
- **Dependencies:** `OutputLayer`, `EglBackend`, GL utility classes.
- **Integration role:** Type-level bridge letting backend instantiate OpenGL-capable layers per `BackendOutput`.
- **Risks:** `endFrame(...)` is declared but not defined in shown `.cpp`; likely inherited/unused, but worth confirming no ODR/interface drift.
- **Study notes:** Compare header virtual surface with base `EglBackend` to ensure expected overrides are complete.

## FILE: `sources/desktop/kwin/src/backends/x11/x11_windowed_logging.cpp`
- **Purpose:** Defines logging category for this backend.
- **Important symbols/configuration:** `Q_LOGGING_CATEGORY(KWIN_X11WINDOWED, "kwin_wayland_x11windowed", QtWarningMsg)`.
- **Dependencies:** Qt logging.
- **Integration role:** Central log channel used across backend/output/render paths.
- **Risks:** Default level `QtWarningMsg` may hide debug-only diagnostics unless category rules are configured.
- **Study notes:** Useful anchor for enabling targeted runtime tracing.

## FILE: `sources/desktop/kwin/src/backends/x11/x11_windowed_logging.h`
- **Purpose:** Declares shared logging category symbol.
- **Important symbols/configuration:** `Q_DECLARE_LOGGING_CATEGORY(KWIN_X11WINDOWED)`.
- **Dependencies:** `QLoggingCategory`.
- **Integration role:** Included by all X11-windowed modules for consistent logging namespace.
- **Risks:** None significant.
- **Study notes:** Keep category name stable for existing logging configs/scripts.

## FILE: `sources/desktop/kwin/src/backends/x11/x11_windowed_output.cpp`
- **Purpose:** Implements per-output X11 window object, buffer import/presentation, cursor management, and presentation feedback handling.
- **Important symbols/configuration:**  
  - `X11WindowedBuffer` wraps `GraphicsBuffer` ↔ X pixmap, with lock/ref tracking.  
  - `X11WindowedCursor::update()` builds X cursor from image via render picture.  
  - `X11WindowedOutput::init()` creates window, selects events/present notifications, sets NETWM metadata/icon/fullscreen.  
  - `importDmaBufBuffer()` and `importShmBuffer()` map KWin buffers into X pixmaps.  
  - `present()` performs `xcb_present_pixmap` and stores `m_frame` until complete notify.
- **Dependencies:** XCB present/dri3/shm/xfixes/render, NETWM, KWin compositor/renderloop/outputlayer/graphicsbuffer APIs.
- **Integration role:** Endpoint where backend-rendered buffers are submitted to host X11 and where present completion unlocks buffers.
- **Risks:**  
  - DRI version check in `importDmaBufBuffer()` uses `major >= 1 || minor >= 2`, which is effectively true for `1.0/1.1`; may call multi-plane API on unsupported DRI3 versions (inconsistent with backend’s stricter `>1 || >=2` check).  
  - `present()` asserts single in-flight `m_frame`; unexpected protocol behavior could violate assumption.  
  - Buffer map keyed by raw `GraphicsBuffer*`; lifetime handled via `destroyed` signal but still pointer-identity sensitive.
- **Study notes:** Validate DRI3 version predicate and confirm xfixes extension/linkage path for cursor hide/show behavior.

## FILE: `sources/desktop/kwin/src/backends/x11/x11_windowed_output.h`
- **Purpose:** Declares output/window, cursor, and imported-buffer helper classes for nested X11 output handling.
- **Important symbols/configuration:** `X11WindowedOutput` methods for init/resize/present/import/layer wiring; `X11WindowedBuffer` lock lifecycle; `X11WindowedCursor::update`.
- **Dependencies:** `BackendOutput`, XCB present/core types, Qt object/value types.
- **Integration role:** Interface consumed by backend and render backends to manage per-output state and frame submission.
- **Risks:** Raw backend pointer and mutable maps/layers require orderly teardown; `m_pendingBuffer`/`m_frame` state machine is implicit and easy to misuse.
- **Study notes:** Map member state (`m_pendingBuffer`, `m_frame`, `m_buffers`) against `present` and present-notify handlers to reason about in-flight frames.

## FILE: `sources/desktop/kwin/src/backends/x11/x11_windowed_qpainter_backend.cpp`
- **Purpose:** Software-rendering (QPainter) backend variant with primary and cursor layers, using shared-memory graphics buffers.
- **Important symbols/configuration:**  
  - `X11WindowedQPainterPrimaryLayer`: `QPainterSwapchain` acquire, CPU render timing, sets primary buffer for X11 present.  
  - `X11WindowedQPainterCursorLayer`: paints cursor into `QImage`, pushes to X cursor API.  
  - `X11WindowedQPainterBackend`: owns `ShmGraphicsBufferAllocator`, binds layers to outputs and future `outputAdded` events.
- **Dependencies:** QPainter backend core, SHM allocator, output abstraction, DRM format constants.
- **Integration role:** Fallback compositor path when OpenGL isn’t available; still uses same `X11WindowedOutput::present` transport.
- **Risks:**  
  - Performance ceiling of CPU rendering + cursor image updates.  
  - Primary layer format derives from output depth; unsupported/atypical depths could fail swapchain behavior.
- **Study notes:** Compare layer contracts with EGL backend to see common output-layer abstraction and differing buffer allocators.

## FILE: `sources/desktop/kwin/src/backends/x11/x11_windowed_qpainter_backend.h`
- **Purpose:** Declares QPainter backend and layer classes for nested X11 mode.
- **Important symbols/configuration:** `X11WindowedQPainterPrimaryLayer`, `X11WindowedQPainterCursorLayer`, `X11WindowedQPainterBackend`, allocator accessor.
- **Dependencies:** `OutputLayer`, `QPainterBackend`, Qt image/object types.
- **Integration role:** Type contract enabling compositor to request compatible layers and CPU-render path.
- **Risks:** Minimal at declaration level; correctness depends on runtime layer/output lifetime management.
- **Study notes:** Useful to contrast `scanoutDevice()` semantics: primary returns DRM device, cursor returns `nullptr` (software-only path).

