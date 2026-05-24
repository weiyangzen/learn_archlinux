# Research: sources/desktop/qtbase/src/plugins/platforms/offscreen/qoffscreenintegration_x11.cpp

Source group: `group-014586-66fd281dc6b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/offscreen/CMakeLists.txt`
- **Purpose:** Defines the `QOffscreenIntegrationPlugin` Qt platform plugin build target (`qoffscreen`), registering it under platform plugins.
- **Important symbols/config:** `qt_internal_add_plugin`, `PLUGIN_TYPE platforms`, `DEFAULT_IF "offscreen" IN_LIST QT_QPA_PLATFORMS`, `QT_NO_FOREACH`.
- **Dependencies:** Links `Qt::Core`, `Qt::Gui`, and private Qt Core/Gui APIs; conditionally adds X11 sources and `X11::X11` when `opengl+xlib` and not `opengles2`.
- **Integration role:** Build-time switchboard choosing base offscreen backend plus optional X11/GLX acceleration path.
- **Risks/study notes:** Heavy use of private Qt APIs implies tighter coupling to qtbase internals; conditional X11 path can change runtime behavior significantly across builds.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/offscreen/main.cpp`
- **Purpose:** Plugin entrypoint class (`QOffscreenIntegrationPlugin`) implementing factory `create(...)`.
- **Important symbols/config:** `Q_PLUGIN_METADATA(... FILE "offscreen.json")`, key match against `"offscreen"` (case-insensitive), delegates to `QOffscreenIntegration::createOffscreenIntegration`.
- **Dependencies:** `qplatformintegrationplugin.h`, offscreen integration implementation.
- **Integration role:** Runtime loader hook that instantiates the offscreen platform integration when `-platform offscreen` is selected.
- **Risks/study notes:** Only recognized key is `"offscreen"`; unknown keys return `nullptr` cleanly.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/offscreen/offscreen.json`
- **Purpose:** Declares plugin key list for Qt plugin discovery.
- **Important symbols/config:** `"Keys": ["offscreen"]`.
- **Dependencies:** Consumed by `Q_PLUGIN_METADATA` in `main.cpp`.
- **Integration role:** Enables factory resolution of this plugin from platform key.
- **Risks/study notes:** Key drift between JSON and factory string checks would break loading; currently aligned.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/offscreen/qoffscreencommon.cpp`
- **Purpose:** Implements shared offscreen screen, cursor, backing store, and native-interface helpers.
- **Important symbols/config:** `QOffscreenScreen::virtualSiblings/grabWindow`, `QOffscreenCursor::setPos`, `QOffscreenBackingStore` lifecycle (`flush/resize/scroll/beginPaint/grabWindow`), static hash `m_backingStoreForWinIdHash`, native resources `"setConfiguration"` / `"configuration"`.
- **Dependencies:** QPA window/system interfaces, `QGuiApplication` top-level window tracking, raster pixmap internals.
- **Integration role:** Core software-rendered window image storage and synthetic input/event dispatch needed for headless/offscreen behavior.
- **Risks/study notes:** Global/static maps and cursor-tracking pointer can be sensitive to object lifetime/threading assumptions; `nativeResourceForIntegration` returns function pointers via `void*` reinterpret cast (intentional but brittle ABI surface).

### FILE: `sources/desktop/qtbase/src/plugins/platforms/offscreen/qoffscreencommon.h`
- **Purpose:** Declares offscreen common primitives: `QOffscreenScreen`, optional `QOffscreenDrag`, `QOffscreenBackingStore`, `QOffscreenPlatformNativeInterface`.
- **Important symbols/config:** Screen defaults (`32bpp`, `RGB32`, DPI/DPR fields), static `windowContainingCursor`, backing-store lookup by `WId`, native interface config getters/setters.
- **Dependencies:** QPA base classes (`QPlatformScreen`, `QPlatformBackingStore`, `QPlatformNativeInterface`, etc.), Qt JSON/image/hash types.
- **Integration role:** Shared contract used by integration and window implementations.
- **Risks/study notes:** Public mutable members on `QOffscreenScreen` simplify reconfiguration but reduce encapsulation; static globals need careful cleanup discipline.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/offscreen/qoffscreenintegration.cpp`
- **Purpose:** Main offscreen platform integration implementation, including config loading/diffing, screen lifecycle, event dispatcher, theme/font/services/input-context creation, and backend selection.
- **Important symbols/config:** `defaultConfiguration()`, `resolveConfigFileConfiguration(paramList)` via `configfile=...`, `setConfiguration(...)` with screen diff by `"name"`, capabilities (`ThreadedPixmaps`, `MultipleWindows`, `RhiBasedRendering=false`), `createOffscreenIntegration` choosing X11 path unless `QT_QPA_OFFSCREEN_NO_GLX` set.
- **Dependencies:** OS-specific font DB/event dispatcher internals, QPA input/theme/services, optional `qoffscreenintegration_x11`.
- **Integration role:** Central orchestrator translating platform args/JSON config into runtime virtual screens and QPA objects.
- **Risks/study notes:** Uses `qFatal` for config-file errors (hard fail); screen identity relies solely on unique `name`; DPR/base-DPI changes only warn and may not propagate fully; typo-heavy comments suggest historical code path but logic is clear.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/offscreen/qoffscreenintegration.h`
- **Purpose:** Declares `QOffscreenIntegration` API and owned platform components.
- **Important symbols/config:** Config API (`defaultConfiguration`, `resolveConfigFileConfiguration`, `setConfiguration`, `configuration`), factory `createOffscreenIntegration`, `screens()` accessor, mutable scoped pointers for services/native interface.
- **Dependencies:** `QPlatformIntegration`, `QPlatformNativeInterface`, Qt JSON/scoped pointer types.
- **Integration role:** Main class contract consumed by plugin entrypoint and helper modules.
- **Risks/study notes:** `screens()` returns list copy of raw pointers; lifetime tied to integration teardown and `handleScreenRemoved`.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/offscreen/qoffscreenintegration_x11.cpp`
- **Purpose:** Optional X11/GLX-backed offscreen extension adding OpenGL context support and X11 native resources.
- **Important symbols/config:** `QOffscreenX11Integration::hasCapability(OpenGL/ThreadedOpenGL=true)`, `createPlatformOpenGLContext`, `QOffscreenX11Connection` (`XInitThreads`, `XOpenDisplay`), `QOffscreenX11GLXContext` (dummy window + GLX context creation, sharing fallback).
- **Dependencies:** Xlib, GLX, Qt GLX convenience internals, optional `xcb_glx_plugin`.
- **Integration role:** Enables OpenGL in offscreen mode when platform/build supports X11 GLX.
- **Risks/study notes:** Requires usable `DISPLAY`; failures can return null context or `qFatal` in some GLX init paths; dummy-window GLX strategy is practical but platform-fragile.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/offscreen/qoffscreenintegration_x11.h`
- **Purpose:** Declares X11-specific classes: native interface, integration subclass, connection wrapper, and GLX context wrapper.
- **Important symbols/config:** `QOffscreenX11PlatformNativeInterface` implementing `QX11Application` methods (when xcb enabled), `QOffscreenX11GLXContext` exposing `QNativeInterface::QGLXContext`.
- **Dependencies:** Base offscreen headers, QPA OpenGL context API, Qt GUI app native interfaces.
- **Integration role:** Header boundary for optional X11/OpenGL augmentations compiled under feature flags.
- **Risks/study notes:** Feature-macro matrix (`xcb`, `xcb_glx_plugin`, `QT_NO_OPENGL`) governs available API surface; consumers must account for absent methods/classes in some builds.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/offscreen/qoffscreenwindow.cpp`
- **Purpose:** Implements offscreen platform window behavior (geometry, visibility/expose/focus events, frame margins, window state transitions, WId mapping).
- **Important symbols/config:** `setGeometryImpl`, `setVisible`, `setWindowState`, static `m_windowForWinIdHash`, incremental static `WId counter`.
- **Dependencies:** QPA window/system interface events, private `QWindowPrivate` / `QGuiApplicationPrivate` hooks.
- **Integration role:** Bridges Qt window state changes into synthetic platform events for headless/offscreen operation.
- **Risks/study notes:** Static WId counter/hash are process-global and simplistic; behavior depends on synthetic enter/leave/focus ordering, which can impact tests sensitive to event timing.

### FILE: `sources/desktop/qtbase/src/plugins/platforms/offscreen/qoffscreenwindow.h`
- **Purpose:** Declares `QOffscreenWindow` platform window class and its state fields.
- **Important symbols/config:** Overrides for geometry/state/visibility/activation/winId/format/frameMargins; static lookup `windowForWinId`.
- **Dependencies:** `QPlatformWindow`, `QPlatformBackingStore`, Qt hash/types.
- **Integration role:** Public class contract used by integration and backing-store logic.
- **Risks/study notes:** Internal booleans (`m_pendingGeometryChangeOnShow`, `m_positionIncludesFrame`) encode nuanced event semantics; regressions likely if refactoring geometry/state ordering.

