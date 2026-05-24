# Research: sources/desktop/qtbase/tests/manual/rhi/multiwindow_threaded/multiwindow_threaded.pro

Source group: `group-017299-2a63856710f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/rhi/multiwindow_threaded/CMakeLists.txt`
- **Purpose:** Defines the manual test executable `multiwindow_threaded` in Qt’s CMake flow and packages shader/texture assets into Qt resources.
- **Important symbols/config:**
  - `qt_internal_add_manual_test(multiwindow_threaded ...)` with `GUI` target type.
  - Links private and public modules: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`.
  - Resource alias mapping for `qt256.png`, `texture.frag.qsb`, `texture.vert.qsb`.
  - `qt_internal_add_resource(... PREFIX "/")` makes assets available as `:/...`.
- **Dependencies:** Qt internal build macros and RHI-ready shader binaries (`.qsb`) from `../shared`.
- **Integration role:** Build-system entry for modern Qt (CMake) path; mirrors `.pro`/`.qrc` legacy setup.
- **Risks:** Uses private Qt APIs/modules, so API/ABI stability is not guaranteed across Qt versions.
- **Study notes:** Compare with `.pro` file to understand dual build-system support in Qt tests.

### `sources/desktop/qtbase/tests/manual/rhi/multiwindow_threaded/multiwindow_threaded.cpp`
- **Purpose:** Main test logic for multi-window, multi-thread rendering: one render thread + one `QRhi` context per window, testing threaded rendering behavior similar to Qt Quick’s threaded scenegraph loop.
- **Important symbols/config:**
  - `GraphicsApi graphicsApi`, `graphicsApiName()` select backend (`OpenGL`, `Vulkan`, `D3D11`, `D3D12`, `Metal`).
  - `RenderThreadEventQueue`: mutex/condition-based queue for cross-thread render events.
  - `Thread : QThread`: render loop with `pendingRender`, sleep/wake flow, and event processing.
  - Custom events: `InitEvent`, `RequestRenderEvent`, `SurfaceCleanupEvent`, `CloseEvent`, `SyncSurfaceSizeEvent`.
  - `Renderer`: owns `QRhi`, swapchain/resources/pipeline, lifecycle (`createRhi`, `init`, `render`, teardown).
  - `createWindow()/closeWindow()`: creates `Window` + `Renderer` pair and wires Qt signals to renderer commands.
  - `main()`: CLI backend override, Vulkan instance setup, control UI (new/close window).
- **Dependencies:**
  - Qt Widgets for control UI.
  - Qt RHI (`rhi/qrhi.h`) and backend-specific init params.
  - Shared cube geometry (`../shared/cube.h`) and resource shaders/textures (`:/...`).
  - Platform-specific pieces (`QVulkanInstance`, `QMacAutoReleasePool` on Darwin).
- **Integration role:** Orchestrates event-driven bridge from GUI thread (`Window` signals) to render thread (`Renderer` methods), and validates per-window thread isolation.
- **Risks:**
  - Complex thread coordination (`mutex`/`cond`/flags) can deadlock if signal/event ordering changes.
  - Manual event queue and raw `QEvent*` ownership are error-prone.
  - Uses private Qt internals and backend-specific paths; behavior may vary by OS/driver.
  - `closeWindow()` assumes non-empty list (guarded by UI count logic, but fragile if called elsewhere).
- **Study notes:**
  - Trace lifecycle: `exposeEvent` -> `initRequested/renderRequested` -> render-thread events.
  - Focus on `sendSurfaceGoingAway()` and `sendSyncSurfaceSize()` blocking semantics; these protect swapchain/surface correctness.

### `sources/desktop/qtbase/tests/manual/rhi/multiwindow_threaded/multiwindow_threaded.pro`
- **Purpose:** qmake project definition for the same manual test.
- **Important symbols/config:**
  - `TEMPLATE = app`
  - `QT += gui-private widgets`
  - `SOURCES`, `HEADERS`, and `RESOURCES = multiwindow_threaded.qrc`.
- **Dependencies:** qmake-based Qt build pipeline; private GUI module usage.
- **Integration role:** Legacy/alternate build path to CMake target.
- **Risks:** Divergence risk versus CMake config if one side is updated but the other is not.
- **Study notes:** Useful for identifying minimum module surface needed to compile the test.

### `sources/desktop/qtbase/tests/manual/rhi/multiwindow_threaded/multiwindow_threaded.qrc`
- **Purpose:** Declares runtime-embedded assets for texture/shader loading via Qt resource system.
- **Important symbols/config:**
  - Aliases: `qt256.png`, `texture.vert.qsb`, `texture.frag.qsb`.
  - Paths point to `../shared/...`.
- **Dependencies:** Precompiled shader binaries (`.qsb`) must exist and be compatible with selected backend.
- **Integration role:** Matches `getShader(":/...")` and texture load path in renderer init.
- **Risks:** Asset path or alias mismatches will fail shader/texture initialization at runtime.
- **Study notes:** Directly maps to CMake `set_source_files_properties(... QT_RESOURCE_ALIAS ...)`.

### `sources/desktop/qtbase/tests/manual/rhi/multiwindow_threaded/window.cpp`
- **Purpose:** `QWindow` subclass managing surface type selection and rendering-trigger events tied to exposure/update/platform-surface lifecycle.
- **Important symbols/config:**
  - Constructor maps `GraphicsApi` to `QWindow::SurfaceType` and sets Vulkan instance when needed.
  - `exposeEvent`: initializes once, resumes on re-expose, triggers special sync path on resize-related exposes.
  - `event` override:
    - `QEvent::UpdateRequest` -> `renderRequested(false)` if exposed.
    - `QEvent::PlatformSurface` + `SurfaceAboutToBeDestroyed` -> `surfaceGoingAway()`.
- **Dependencies:** `window.h` API enum/signals; optional global `QVulkanInstance *instance`.
- **Integration role:** GUI-thread signal source that informs renderer thread about init, frame scheduling, resize sync, and surface teardown timing.
- **Risks:**
  - Global `instance` coupling for Vulkan setup.
  - Correctness depends on platform-specific event timing, especially `PlatformSurface`.
- **Study notes:** Key file for understanding why threaded resize handling differs from single-threaded renderers.

### `sources/desktop/qtbase/tests/manual/rhi/multiwindow_threaded/window.h`
- **Purpose:** Declares rendering backend enum and `Window` interface/signals used by renderer orchestration.
- **Important symbols/config:**
  - `enum GraphicsApi { OpenGL, Vulkan, D3D11, D3D12, Metal }`.
  - Signals: `initRequested`, `renderRequested(bool)`, `surfaceGoingAway`, `syncSurfaceSizeRequested`.
  - State flags: `m_running`, `m_notExposed`.
- **Dependencies:** Qt object model (`Q_OBJECT`), `QWindow`.
- **Integration role:** Contract layer between UI window events and rendering subsystem.
- **Risks:** Enum/backend list must stay aligned with selection logic in `multiwindow_threaded.cpp`.
- **Study notes:** This header captures the minimal cross-file protocol for window/render thread coordination.

