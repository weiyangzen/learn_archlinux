# Research: sources/desktop/kwin/src/plugins/qpa/eglplatformcontext.cpp

Source group: `group-011371-7a401d166e8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/plugins/qpa/CMakeLists.txt`
- **Purpose:** Defines the `KWinQpaPlugin` object library and its source set for KWin’s custom Qt Platform Abstraction (QPA) plugin.
- **Important symbols/config:** `KWinQpaPlugin`, logging category `KWIN_QPA` (`kwin_qpa_plugin`, default severity `Critical`), `QT_STATICPLUGIN`.
- **Dependencies:** Links against `Qt::Concurrent`, `Qt::CorePrivate`, `Qt::GuiPrivate`, and `kwin`.
- **Integration role:** Build glue that assembles all QPA components (windowing, rendering, clipboard, screens) into the plugin.
- **Risks:** Use of Qt private APIs (`CorePrivate`, `GuiPrivate`) increases ABI fragility across Qt upgrades.
- **Study notes:** Start here to map compile units and understand cross-file coupling surface.

## `sources/desktop/kwin/src/plugins/qpa/backingstore.cpp`
- **Purpose:** Implements raster backing-store rendering path for QPA windows via KWin graphics buffers.
- **Important symbols/config:** `BackingStore::beginPaint/endPaint/flush`, `swapchain(...)`, `GraphicsBufferView`, DRM format `DRM_FORMAT_ARGB8888` with `DRM_FORMAT_MOD_LINEAR`.
- **Dependencies:** `Window`, `Swapchain`, `InternalWindow`, `GraphicsBuffer`, `GraphicsBufferView`, Qt painting (`QPainter`), libdrm format constants.
- **Integration role:** Bridges Qt raster painting into KWin’s internal presentation (`InternalWindow::present` with damage tracking).
- **Risks:** Minimal error recovery on allocation/mapping failure; assumes `m_buffer` exists at `flush`; memcpy reuse path depends on matching size and valid old mapping.
- **Study notes:** Damage conversion uses DPR scaling + `roundedOut`; alpha clear path avoids stale pixels in translucent regions.

## `sources/desktop/kwin/src/plugins/qpa/backingstore.h`
- **Purpose:** Declares `BackingStore` as `QPlatformBackingStore` implementation for KWin QPA.
- **Important symbols/config:** `m_buffer` (`QPointer<GraphicsBuffer>`), `m_bufferView` (`unique_ptr<GraphicsBufferView>`), Qt override surface lifecycle methods.
- **Dependencies:** Qt QPA backing-store API and KWin graphics buffer abstractions.
- **Integration role:** Type contract used by `Integration::createPlatformBackingStore`.
- **Risks:** Lifetime correctness depends on `QPointer` nulling behavior and caller sequencing (`beginPaint` before `paintDevice`/`flush`).
- **Study notes:** Header is small; most behavioral logic is entirely in `.cpp`.

## `sources/desktop/kwin/src/plugins/qpa/clipboard.cpp`
- **Purpose:** Implements clipboard bridge between Qt `QPlatformClipboard` and KWin Wayland selection/data-source model.
- **Important symbols/config:** `ClipboardDataSource`, `ClipboardMimeData`, `Clipboard`; async `writeData` via `QThreadPool`; synchronous `retrieveData` via pipe + `poll/read`.
- **Dependencies:** Wayland server interfaces (`SeatInterface`, `Display`), `AbstractDataSource`, utility `Pipe`/`FileDescriptor`, POSIX `poll/read/write`.
- **Integration role:** Allows Qt apps in KWin process to set/get clipboard through Wayland seat selection.
- **Risks:** `retrieveData` blocks with polling timeout; possible UX stalls on slow/unresponsive providers; no advanced cancellation logic in `cancel()`.
- **Study notes:** UTF-8 aliasing (`text/plain` -> `text/plain;charset=utf-8`) is explicitly normalized on set.

## `sources/desktop/kwin/src/plugins/qpa/clipboard.h`
- **Purpose:** Declares clipboard-related classes for data-source and mime-data adaptation.
- **Important symbols/config:** `ClipboardDataSource::requestData`, `ClipboardMimeData::retrieveData`, `Clipboard::mimeData/setMimeData/ownsMode`.
- **Dependencies:** Qt clipboard/mime APIs and KWin `AbstractDataSource`.
- **Integration role:** Public internal interfaces consumed by `Integration::clipboard()`.
- **Risks:** `ClipboardDataSource` holds raw `QMimeData*`; ownership assumptions must match Qt clipboard lifetime.
- **Study notes:** Only `QClipboard::Clipboard` mode is supported; no selection/FindBuffer modes.

## `sources/desktop/kwin/src/plugins/qpa/eglhelpers.cpp`
- **Purpose:** Utility routines for EGL config selection and deriving `QSurfaceFormat`.
- **Important symbols/config:** `isOpenGLES()`, `configFromFormat(...)`, `formatFromConfig(...)`; env override `KWIN_COMPOSE=O2ES`.
- **Dependencies:** `EglDisplay`, EGL API (`eglChooseConfig`, `eglGetConfigAttrib`), `QOpenGLContext`.
- **Integration role:** Shared helper for context/offscreen setup in QPA GL path.
- **Risks:** Chooser fallback returns first config when exact color match fails; may produce subtle format mismatches.
- **Study notes:** It clamps negative Qt format sizes to `0` because Qt defaults may be `-1`.

## `sources/desktop/kwin/src/plugins/qpa/eglhelpers.h`
- **Purpose:** Declares EGL helper APIs used by context/surface code.
- **Important symbols/config:** `configFromFormat` with optional `surfaceType`, `formatFromConfig`.
- **Dependencies:** Epoxy EGL headers, Qt `QSurfaceFormat`, KWin `EglDisplay`.
- **Integration role:** Thin cross-file contract for EGL negotiation utilities.
- **Risks:** None in header itself; behavior depends on runtime EGL driver support.
- **Study notes:** Function signatures indicate this plugin owns EGL config policy rather than delegating to Qt defaults.

## `sources/desktop/kwin/src/plugins/qpa/eglplatformcontext.cpp`
- **Purpose:** Implements `QPlatformOpenGLContext` backed by KWin EGL context and DMA-BUF-backed render targets.
- **Important symbols/config:** `EGLPlatformContext`, `EGLRenderTarget`, `makeCurrent`, `swapBuffers`, `defaultFramebufferObject`, `invalidateContext`.
- **Dependencies:** `EglContext`, `EglDisplay`, `Window`, `Swapchain`, `InternalWindow`, `GLTexture`, `GLFramebuffer`, GL/EGL utility functions.
- **Integration role:** Core GL path: acquire buffer -> import dmabuf as texture -> bind FBO -> flush/present to `InternalWindow`.
- **Risks:** Context reset handling clears targets and invalidates context; callers must tolerate sudden `isValid()==false`; resource lifetime relies on destroyed-buffer signal handling.
- **Study notes:** Uses `OutputTransform::FlipY` on present, indicating coordinate-system reconciliation between GL and compositor.

## `sources/desktop/kwin/src/plugins/qpa/eglplatformcontext.h`
- **Purpose:** Declares EGL-backed platform context and render-target cache structures.
- **Important symbols/config:** Native interface methods (`nativeContext`, `config`, `display`), render-target maps, zombie list for deferred cleanup.
- **Dependencies:** Qt QPA OpenGL context API, `QNativeInterface::QEGLContext`, EGL types.
- **Integration role:** Interface boundary used by Qt when creating/using OpenGL contexts under this QPA.
- **Risks:** Raw-pointer map keying on `GraphicsBuffer*` requires strict signal/lifetime discipline.
- **Study notes:** `m_markedInvalid` supports explicit invalidation separate from null context.

## `sources/desktop/kwin/src/plugins/qpa/integration.cpp`
- **Purpose:** Main QPA integration object wiring screens, windows, GL contexts, clipboard, themes, services, and event dispatcher.
- **Important symbols/config:** `Integration::initialize`, `hasCapability`, `createPlatform*` methods, output add/remove handlers, placeholder screen logic.
- **Dependencies:** Qt QPA internals, KWin app/workspace/output backend, clipboard/input method classes, Wayland server components.
- **Integration role:** Central factory and lifecycle coordinator for this plugin.
- **Risks:** Initialization ordering is delicate (`QTimer::singleShot(0)` until workspace exists); capability claims must stay aligned with actual implementation.
- **Study notes:** Adds dummy screen early so Qt always sees at least one screen before workspace outputs are ready.

## `sources/desktop/kwin/src/plugins/qpa/integration.h`
- **Purpose:** Declares `Integration` class implementing `QPlatformIntegration`.
- **Important symbols/config:** Factory overrides for window/surface/context/clipboard/services/accessibility/input context, output slot handlers.
- **Dependencies:** Qt QPA interfaces and KWin output abstractions.
- **Integration role:** Contract consumed by plugin entrypoint (`main.cpp`) to instantiate platform integration.
- **Risks:** Mix of QObject + QPA interfaces means destruction order and signal disconnections matter.
- **Study notes:** Stores output-to-screen mapping in `QHash<LogicalOutput*, Screen*>`.

## `sources/desktop/kwin/src/plugins/qpa/kwin.json`
- **Purpose:** Plugin metadata exposing integration key.
- **Important symbols/config:** `"Keys": ["wayland-org.kde.kwin.qpa"]`.
- **Dependencies:** Qt plugin loader metadata convention.
- **Integration role:** Key matched by `QPlatformIntegrationPlugin::create`.
- **Risks:** Key mismatch would prevent plugin selection.
- **Study notes:** Single key, no extra metadata fields.

## `sources/desktop/kwin/src/plugins/qpa/main.cpp`
- **Purpose:** Declares and registers Qt platform integration plugin class.
- **Important symbols/config:** `KWinIntegrationPlugin`, `Q_PLUGIN_METADATA(... FILE "kwin.json")`, `create(system, paramList)`.
- **Dependencies:** Qt plugin/QPA APIs and `Integration`.
- **Integration role:** Entry gate: returns KWin integration only for `kwin_wayland` executable (or when `KWIN_FORCE_OWN_QPA` is set) and matching system key.
- **Risks:** Hardcoded executable-name check may be brittle in renamed/test wrappers.
- **Study notes:** `paramList` currently unused; could be extension point for runtime plugin options.

## `sources/desktop/kwin/src/plugins/qpa/offscreensurface.cpp`
- **Purpose:** Minimal offscreen-surface implementation for QPA.
- **Important symbols/config:** `OffscreenSurface::format`, `isValid` always `true`, stores requested format.
- **Dependencies:** Qt offscreen surface API; includes EGL helpers/backend headers (not directly used here).
- **Integration role:** Enables Qt offscreen rendering path compatibility.
- **Risks:** Always-valid behavior may hide backend-specific invalid states.
- **Study notes:** No EGL surface creation here; likely relies on context behavior rather than real native offscreen surface.

## `sources/desktop/kwin/src/plugins/qpa/offscreensurface.h`
- **Purpose:** Declares lightweight `QPlatformOffscreenSurface` wrapper.
- **Important symbols/config:** `m_format` cache; overrides `format()` and `isValid()`.
- **Dependencies:** Qt QPA offscreen surface API.
- **Integration role:** Used by `Integration::createPlatformOffscreenSurface`.
- **Risks:** Simplified API may be insufficient for edge-case Qt features expecting richer native state.
- **Study notes:** No extra state beyond format indicates intentional minimalism.

## `sources/desktop/kwin/src/plugins/qpa/platformcursor.cpp`
- **Purpose:** Cursor bridge between Qt platform cursor API and KWin pointer input subsystem.
- **Important symbols/config:** `pos()`, `setPos()`, stub `changeCursor(...)`.
- **Dependencies:** `pointer_input.h`, global `input()` access.
- **Integration role:** Provides cursor positioning for screens/QPA.
- **Risks:** `changeCursor` TODO means cursor shape updates are not handled here; potential functional gap.
- **Study notes:** Warping uses compositor input pipeline, not direct OS cursor APIs.

## `sources/desktop/kwin/src/plugins/qpa/platformcursor.h`
- **Purpose:** Declares `PlatformCursor` implementation.
- **Important symbols/config:** Overrides for position and cursor-change entrypoint.
- **Dependencies:** Qt QPA cursor base class.
- **Integration role:** Attached via `Screen::cursor()`.
- **Risks:** Interface promises shape-changing support, but implementation currently empty.
- **Study notes:** Small surface area; behavior mostly delegated to input subsystem.

## `sources/desktop/kwin/src/plugins/qpa/screen.cpp`
- **Purpose:** Implements QPA screen abstraction for KWin logical outputs plus a placeholder screen.
- **Important symbols/config:** `Screen` getters (geometry, DPR, physical size, name), `virtualSiblings`, `forcedDpi()` via `QT_WAYLAND_FORCE_DPI`.
- **Dependencies:** `LogicalOutput`, `Integration`, `PlatformCursor`, `QWindowSystemInterface`.
- **Integration role:** Exposes compositor outputs to Qt as platform screens and forwards geometry-change events.
- **Risks:** `virtualSiblings()` reserves `siblings.size()` (likely bug; should reserve screen count); destroyed-output guards rely on `QPointer` nulling.
- **Study notes:** Default logical DPI is fixed 96 unless env override is set.

## `sources/desktop/kwin/src/plugins/qpa/screen.h`
- **Purpose:** Declares `Screen` and `PlaceholderScreen`.
- **Important symbols/config:** `QPointer<LogicalOutput>`, `handleGeometryChanged` slot, overridden screen property methods.
- **Dependencies:** Qt QPA screen APIs.
- **Integration role:** Types used by `Integration` output lifecycle handling.
- **Risks:** `Integration* m_integration` is raw pointer; assumes parent/lifetime ordering remains valid.
- **Study notes:** Placeholder screen customizes DPI only; other placeholder behavior comes from Qt base.

## `sources/desktop/kwin/src/plugins/qpa/swapchain.cpp`
- **Purpose:** Implements simple buffer pool for repeated rendering targets.
- **Important symbols/config:** `Swapchain::acquire`, stores `GraphicsBufferAllocator*`, `GraphicsBufferOptions`, list of buffers.
- **Dependencies:** KWin `GraphicsBuffer` and allocator interfaces.
- **Integration role:** Shared by raster (`BackingStore`) and GL (`Window`/`EGLPlatformContext`) paths to recycle buffers.
- **Risks:** Unbounded pool growth if buffers stay referenced long; no explicit max buffer count policy.
- **Study notes:** Destructor drops all tracked buffers, so ownership semantics rely on `drop()` reference model.

## `sources/desktop/kwin/src/plugins/qpa/swapchain.h`
- **Purpose:** Declares swapchain buffer manager.
- **Important symbols/config:** `size`, `format`, `modifiers`, `acquire`.
- **Dependencies:** Core graphics buffer allocator/types.
- **Integration role:** Encapsulates per-window allocation parameters and reuse strategy.
- **Risks:** Non-thread-safe structure; callers must serialize access.
- **Study notes:** Constructor requires an already-allocated initial buffer.

## `sources/desktop/kwin/src/plugins/qpa/window.cpp`
- **Purpose:** Implements QPA window backend mapped to KWin `InternalWindow` and swapchain allocation logic.
- **Important symbols/config:** `Window::swapchain`, `map/unmap`, `invalidateSurface`, `setGeometry`, `requestActivateWindow`, `devicePixelRatio`.
- **Dependencies:** `InternalWindow`, `Compositor` backend/DRM allocator, `ShmGraphicsBufferAllocator`, `FormatInfo`, Qt window system interface.
- **Integration role:** Core bridge from Qt `QWindow` lifecycle to KWin internal window and rendering buffers.
- **Risks:** Swapchain recreation conditions are complex; mismatched formats/modifiers/context can trigger frequent reallocations; global static window id may be process-local only.
- **Study notes:** Raster surfaces force SHM allocator; non-raster uses DRM allocator and checks 8-bit RGBA-like format suitability.

## `sources/desktop/kwin/src/plugins/qpa/window.h`
- **Purpose:** Declares `Window` QPA implementation and swapchain/context state.
- **Important symbols/config:** `m_handle` (`QPointer<InternalWindow>`), `m_swapchain`, `m_eglContext` weak ptr, exposure/window-id/scale state.
- **Dependencies:** Qt `QPlatformWindow`, KWin DRM format map and EGL context forward declarations.
- **Integration role:** Instantiated by `Integration::createPlatformWindow`; consumed by backing-store and EGL context paths.
- **Risks:** Multiple mutable rendering state fields (`swapchain`, `eglContext`, exposure) increase lifecycle coupling with render code.
- **Study notes:** `_KWIN_WINDOW_IS_OFFSCREEN` assert blocks misuse with offscreen-designated windows.

