# Research: sources/desktop/qtbase/src/gui/kernel/qplatformsharedgraphicscache.cpp

Source group: `group-014355-3e56ca43d802`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/gui/kernel/qplatformnativeinterface.cpp`
- **Purpose:** Base implementation of QPA native-handle bridge; all methods are safe no-op defaults.
- **Key symbols/config:** `nativeResourceFor*()` and `nativeResourceFunctionFor*()` return `nullptr`; `platformFunction()` returns `nullptr`; window property accessors return empty `QVariant`/`QVariantMap`; `QT_NO_CURSOR` gates cursor path.
- **Dependencies:** `QVariant`, `QMap`, `QCursor`, forward-declared QPA/windowing types.
- **Integration role/risk:** Platform plugins must override for real native handles; silent `nullptr` fallback is safe but easy to misdiagnose if callers assume support.

### `sources/desktop/qtbase/src/gui/kernel/qplatformnativeinterface.h`
- **Purpose:** QPA-facing virtual interface for querying platform-native resources and platform functions.
- **Key symbols/config:** Virtual `nativeResourceFor*`, function-pointer typedef family, `platformFunction()`, window property API, signal `windowPropertyChanged`; `Q_MOC_INCLUDE(<qpa/qplatformwindow.h>)`.
- **Dependencies:** `QObject`, `QVariant`, Qt GUI forward declarations.
- **Integration role/risk:** Internal/unstable API (`W A R N I N G` block); plugins expose native integration points while keeping app-facing APIs abstracted.

### `sources/desktop/qtbase/src/gui/kernel/qplatformoffscreensurface.cpp`
- **Purpose:** Base class implementation for platform offscreen surfaces.
- **Key symbols/config:** `offscreenSurface()` casts `m_surface`; `screen()` delegates to `QOffscreenSurface->screen()->handle()`; default `format()` is empty and `isValid()` is `false`.
- **Dependencies:** `QPlatformSurface`, `QOffscreenSurface`, `QScreen`.
- **Integration role/risk:** Plugin subclasses must provide actual surface allocation/format; default invalid state prevents accidental use before implementation.

### `sources/desktop/qtbase/src/gui/kernel/qplatformoffscreensurface.h`
- **Purpose:** Declares platform offscreen surface abstraction plus private native-interface hook(s).
- **Key symbols/config:** Inherits `QPlatformSurface`; core virtuals `screen()`, `format()`, `isValid()`; d-pointer/friend to `QOffscreenSurfacePrivate`; `QNativeInterface::Private::QAndroidOffScreenIntegration` behind `Q_OS_ANDROID`.
- **Dependencies:** `qplatformsurface.h`, `QOffscreenSurface`, `QScopedPointer`, `qnativeinterface.h`.
- **Integration role/risk:** Extension seam for platform-specific offscreen creation, especially Android native-window bridging.

### `sources/desktop/qtbase/src/gui/kernel/qplatformopenglcontext.cpp`
- **Purpose:** Base implementation for QPA OpenGL context wrapper and shared utility behavior.
- **Key symbols/config:** Tracks owning `QOpenGLContext*` in private data; default FBO is `0`; `initialize()/beginFrame()/endFrame()` no-op; `parseOpenGLVersion()` parses GL/ES strings including `"OpenGL ES 3.0V@..."` quirk.
- **Dependencies:** `QOpenGLFunctions`, Qt container/string utilities.
- **Integration role/risk:** Plugins implement core GL ops while Qt reuses version parsing and context mapping; parser is robust but string-format assumptions can still fail with exotic drivers.

### `sources/desktop/qtbase/src/gui/kernel/qplatformopenglcontext.h`
- **Purpose:** Abstract QPA contract for native GL contexts.
- **Key symbols/config:** Pure virtuals `format`, `swapBuffers`, `makeCurrent`, `doneCurrent`, `getProcAddress`; optional `isSharing/isValid`; private `setContext()` friend-linked to `QOpenGLContext`; guarded by `QT_NO_OPENGL`.
- **Dependencies:** `qsurfaceformat`, `qwindow`, `qopenglcontext`, `qnativeinterface`.
- **Integration role/risk:** Central rendering backend seam; includes platform native interfaces (Cocoa/Windows/GLX/EGL) under build flags.

### `sources/desktop/qtbase/src/gui/kernel/qplatformscreen.cpp`
- **Purpose:** Base behavior for platform screen objects plus geometry/orientation helpers.
- **Key symbols/config:** Default metrics (`logicalBaseDpi=96`, `dpr=1`, `refresh=60`, `orientation=Primary`), env overrides (`QT_FONT_DPI`, `QT_SUBPIXEL_AA_TYPE`), window enumeration helpers, maximized/fullscreen resize logic, orientation transforms (`angleBetween/transformBetween/mapBetween`), mode defaults.
- **Dependencies:** `QGuiApplication`, `QWindow`, `QScreen`, `QPlatformIntegration`, high-DPI internals.
- **Integration role/risk:** Shared fallback logic used by all plugins; env-driven statics are process-global and cached, which can surprise dynamic reconfiguration paths.

### `sources/desktop/qtbase/src/gui/kernel/qplatformscreen.h`
- **Purpose:** QPA screen abstraction interface and placeholder-screen helper.
- **Key symbols/config:** Pure virtual geometry/depth/format; optional overrides for DPI, orientation, power state, modes, cursor, metadata; static orientation utilities; `QPlatformPlaceholderScreen` for no-real-screen transitions.
- **Dependencies:** Core/GUI geometry and imaging types, `qplatformpixmap.h`.
- **Integration role/risk:** Defines screen contract for plugins; placeholder class prevents disruptive window recreation during hotplug edge cases.

### `sources/desktop/qtbase/src/gui/kernel/qplatformscreen_p.h`
- **Purpose:** Private storage and private native screen interfaces.
- **Key symbols/config:** `QPlatformScreenPrivate` holds `QPointer<QScreen>` back-link; native interfaces: `QXcbScreen`, `QVsp2Screen`, `QWebOSScreen`.
- **Dependencies:** private Qt GUI globals, `qnativeinterface`.
- **Integration role/risk:** Internal bridge for platform-specific advanced screen operations (layer composition, virtual desktop number); not API-stable.

### `sources/desktop/qtbase/src/gui/kernel/qplatformservices.cpp`
- **Purpose:** Default backend for desktop service actions (URL/document launch, desktop env detection, color picking capability).
- **Key symbols/config:** Logging category `qt.qpa.services`; `openUrl/openDocument` warn + `false`; `desktopEnvironment()` returns `"UNKNOWN"`; `colorPicker()` null; `hasCapability()` false.
- **Dependencies:** `QUrl`, `QString`, `QDebug`.
- **Integration role/risk:** Safe fallback when platform plugin does not provide services; explicit warnings aid diagnostics but feature silently unavailable at runtime.

### `sources/desktop/qtbase/src/gui/kernel/qplatformservices.h`
- **Purpose:** Declares platform services interface and optional color picker object.
- **Key symbols/config:** `QPlatformServices::Capability` currently includes `ColorPicking`; virtual open/document/env/capability/colorPicker methods; `QPlatformServiceColorPicker::pickColor()` + `colorPicked`.
- **Dependencies:** `QObject`, logging category macro.
- **Integration role/risk:** Hook point for desktop integration features outside core windowing primitives.

### `sources/desktop/qtbase/src/gui/kernel/qplatformsessionmanager.cpp`
- **Purpose:** Base implementation for session management integration.
- **Key symbols/config:** Stores session id/key, restart hint/commands/discard commands; interaction/phase2 defaults false/no-op; `appCommitData()` and `appSaveState()` forward into `QGuiApplicationPrivate`; compiled out under `QT_NO_SESSIONMANAGER`.
- **Dependencies:** `qguiapplication_p.h`.
- **Integration role/risk:** Plugins override to integrate desktop session protocols; defaults preserve API shape but provide no native session control.

### `sources/desktop/qtbase/src/gui/kernel/qplatformsessionmanager.h`
- **Purpose:** Session-manager abstraction used by Qt GUI during save/restore flows.
- **Key symbols/config:** Virtuals for interaction gating, restart/discard metadata, manager properties, phase2 flow; protected state fields for session/restart data.
- **Dependencies:** `qsessionmanager.h`, Qt metatype/namespace headers.
- **Integration role/risk:** Internal QPA surface for WM session protocols; unstable for apps.

### `sources/desktop/qtbase/src/gui/kernel/qplatformsharedgraphicscache.cpp`
- **Purpose:** Documentation-only implementation unit for shared cross-process graphics cache contract.
- **Key symbols/config:** Explains lifecycle: `ensureCacheInitialized` → `requestItems`/`insertItems`/`releaseItems`; batching via `beginRequestBatch/endRequestBatch`; buffer referencing and texture/EGL conversion semantics; invalidation/update signals.
- **Dependencies:** Corresponding header and moc.
- **Integration role/risk:** Defines expected behavior and ownership/reference rules; misuse risks stale buffer use or leaked references.

### `sources/desktop/qtbase/src/gui/kernel/qplatformsharedgraphicscache.h`
- **Purpose:** Pure virtual interface for shared graphics cache providers.
- **Key symbols/config:** Enums `PixelFormat::Alpha8`, `BufferType::OpenGLTexture`; request/update/reference APIs; signals for missing/available/updated/invalidated items.
- **Dependencies:** `QObject`, `QImage`.
- **Integration role/risk:** Plugin or subsystem-level cache backend for glyph/graphics sharing; strict buffer lifecycle discipline required.

### `sources/desktop/qtbase/src/gui/kernel/qplatformsurface.cpp`
- **Purpose:** Minimal base implementation for platform surfaces.
- **Key symbols/config:** Stores raw `QSurface*`; trivial destructor; debug-stream printer shows class/type and associated window/surface.
- **Dependencies:** `qplatformsurface.h`, debug APIs, `QWindow`.
- **Integration role/risk:** Common ancestor for `QPlatformWindow` and `QPlatformOffscreenSurface`; debug output helps trace backend object state.

### `sources/desktop/qtbase/src/gui/kernel/qplatformsurface.h`
- **Purpose:** Abstract base for platform-backed surfaces.
- **Key symbols/config:** Pure virtual `format()` and `screen()`; internal ctor with `QSurface*`; friend access for window/offscreen implementations; optional debug `operator<<`.
- **Dependencies:** `QSurface`, `QSurfaceFormat`, GUI globals.
- **Integration role/risk:** Small but fundamental abstraction boundary between Qt surface objects and platform implementations.

### `sources/desktop/qtbase/src/gui/kernel/qplatformsystemtrayicon.cpp`
- **Purpose:** Base system tray icon backend behavior and API docs.
- **Key symbols/config:** Constructor/destructor no-op; `createMenu()` default uses `QGuiApplicationPrivate::platformTheme()->createPlatformMenu()`; compiled under `!QT_NO_SYSTEMTRAYICON`.
- **Dependencies:** platform theme, gui application private API.
- **Integration role/risk:** Allows platform-specific tray implementations while offering fallback menu creation path (may still return null).

### `sources/desktop/qtbase/src/gui/kernel/qplatformsystemtrayicon.h`
- **Purpose:** Abstract interface for platform tray icon support.
- **Key symbols/config:** Enums `ActivationReason`, `MessageIcon`; pure virtual lifecycle/update/message/availability methods; signals `activated`, `contextMenuRequested`, `messageClicked`.
- **Dependencies:** `QObject`, `qplatformscreen.h`.
- **Integration role/risk:** Enables QSystemTrayIcon behavior via plugin backends; unsupported platforms must explicitly report unavailable capability.

### `sources/desktop/qtbase/src/gui/kernel/qplatformtheme.cpp`
- **Purpose:** Core default/fallback theme engine: hints, palette, key bindings, menus/dialog factories, button text, mnemonic stripping.
- **Key symbols/config:** Large `ThemeHint` plumbing with integration fallback; `defaultThemeHint()` includes env vars (`QT_DBL_CLICK_DIST`, `QT_DBL_TAP_DIST`); fusion palette creation respects `colorScheme`; shortcut map under `QT_CONFIG(shortcut)`; color-scheme change invalidates cached system palette.
- **Dependencies:** `QGuiApplicationPrivate`, `QPlatformIntegration`, icon loader, dialog helper, text format, palette/font/icon types.
- **Integration role/risk:** Central policy layer between platform integration and widgets/GUI behavior; many defaults are global and cached, so runtime theme changes require explicit invalidation paths.

### `sources/desktop/qtbase/src/gui/kernel/qplatformtheme.h`
- **Purpose:** Public QPA theme interface declaration.
- **Key symbols/config:** Extensive enums (`ThemeHint`, `DialogType`, `Palette`, `Font`, `StandardPixmap`, keyboard scheme/effects); factory methods for menu/menubar/dialog/tray/icon engine; theme hint/palette/font/icon APIs; static defaults utilities.
- **Dependencies:** QObject/QScopedPointer, optional `QKeySequence`.
- **Integration role/risk:** Main extension point for platform look-and-feel policy and UI behavior consistency.

### `sources/desktop/qtbase/src/gui/kernel/qplatformtheme_p.h`
- **Purpose:** Private backing class for `QPlatformTheme`.
- **Key symbols/config:** Holds cached `systemPalette`, theme `name`, keybinding table metadata under shortcut config, `currentKeyPlatforms()` helper.
- **Dependencies:** private GUI globals; optional private key-sequence header.
- **Integration role/risk:** Internal caching and binding data; no ABI/API guarantee.

### `sources/desktop/qtbase/src/gui/kernel/qplatformthemefactory.cpp`
- **Purpose:** Dynamic loader/factory for platform theme plugins.
- **Key symbols/config:** Global `QFactoryLoader` bound to `QPlatformThemeFactoryInterface_iid` and `/platformthemes`; `create()` splits `key` by `:` into plugin name + params, sets extra search path, stores theme name; `keys()` returns available plugin keys.
- **Dependencies:** `qplatformthemeplugin.h`, private `qfactoryloader_p.h`, Qt plugin loader utilities.
- **Integration role/risk:** Runtime selection of theme backend; key syntax and plugin path correctness are critical for discovery.

### `sources/desktop/qtbase/src/gui/kernel/qplatformthemefactory_p.h`
- **Purpose:** Private header exposing static factory API for theme plugin discovery/creation.
- **Key symbols/config:** `QPlatformThemeFactory::keys/create`.
- **Dependencies:** private GUI globals, `QStringList`.
- **Integration role/risk:** Internal creation entrypoint used during GUI platform init.

### `sources/desktop/qtbase/src/gui/kernel/qplatformthemeplugin.cpp`
- **Purpose:** Base QObject implementation for theme plugins.
- **Key symbols/config:** Minimal ctor/dtor only; behavior defined by subclasses via pure virtual `create()`.
- **Dependencies:** corresponding header.
- **Integration role/risk:** Plugin ABI anchor for Qt’s platform theme system.

### `sources/desktop/qtbase/src/gui/kernel/qplatformthemeplugin.h`
- **Purpose:** Defines platform theme plugin interface contract.
- **Key symbols/config:** IID `org.qt-project.Qt.QPA.QPlatformThemeFactoryInterface.5.1`; pure virtual `create(const QString&, const QStringList&)`.
- **Dependencies:** Qt plugin/factory headers.
- **Integration role/risk:** Stable plugin boundary for theme modules; wrong IID/signature breaks loading.

### `sources/desktop/qtbase/src/gui/kernel/qplatformwindow.cpp`
- **Purpose:** Major base implementation for native window abstraction used by `QWindow`.
- **Key symbols/config:** Geometry/state/title/visibility defaults; update-request timer path (`QT_QPA_UPDATE_IDLE_TIME`, refresh-rate scaling); high-DPI conversions across helpers; screen reassignment logic; fallback `winId()`=1; many unsupported features warn (`raise/lower/grabs/opacity/mask/...`).
- **Dependencies:** `qplatformwindow_p.h`, `qplatformscreen.h`, `QWindowSystemInterface`, `QGuiApplicationPrivate`, high-DPI and window private internals.
- **Integration role/risk:** Core contract every platform window backend relies on; correctness around geometry, expose/focus/update delivery and DPI conversion is high-impact.
- **Study note:** `initialGeometry()` and `requestUpdate()/deliverUpdateRequest()` are key hotspots for platform behavior differences and rendering cadence bugs.

### `sources/desktop/qtbase/src/gui/kernel/qplatformwindow.h`
- **Purpose:** Declaration of full window-backend abstraction API.
- **Key symbols/config:** Large virtual surface/window lifecycle API, mapping/grabs/state/system move-resize/update loop, geometry helpers, size-hint accessors; `QWINDOWSIZE_MAX` cap; inheritance from `QPlatformSurface`.
- **Dependencies:** Qt geometry/window/core headers plus `qplatformopenglcontext.h`.
- **Integration role/risk:** Primary implementation checklist for platform plugins; omissions fall back to warning/no-op behavior.

### `sources/desktop/qtbase/src/gui/kernel/qplatformwindow_p.h`
- **Purpose:** Private state and native interface extensions for windows.
- **Key symbols/config:** `QPlatformWindowPrivate` stores `rect` + update timer; `QNativeInterface::Private` adapters for WASM/Cocoa/Xcb/Windows/Wayland with platform-specific methods/signals.
- **Dependencies:** private globals, platform conditional headers/types (`wl_surface`, ObjC classes, emscripten types).
- **Integration role/risk:** Deep platform interop layer beyond stable API; revisioned native interfaces must match backend implementations.

### `sources/desktop/qtbase/src/gui/kernel/qpointingdevice.cpp`
- **Purpose:** Implements pointing-device model and persistent pointer-grab state management.
- **Key symbols/config:** Device constructors, `primaryPointingDevice()` fallback auto-creates “core pointer” mouse if none registered; tablet device lookup/discovery helpers; active point map management; exclusive/passive grab transitions and signals; debug logging category `qt.pointer.grab`; `QPointingDeviceUniqueId` wrapper and hash.
- **Dependencies:** private event/window system internals (`qwindowsysteminterface_p.h`, `qeventpoint_p.h`), `QInputDevice` infra, logging/core app.
- **Integration role/risk:** Central for pointer/touch correctness; improper registration or grab cleanup causes stuck grabs/canceled gesture anomalies.
- **Study note:** `QPointingDevicePrivate::removeGrabber`, cancel-event flow, and auto-device fallback are key behavior pivots for platform plugins/tests.

### `sources/desktop/qtbase/src/gui/kernel/qpointingdevice.h`
- **Purpose:** Public QtGui API for pointer-capable input devices and unique tool IDs.
- **Key symbols/config:** `QPointingDeviceUniqueId`, `PointerType`, `GrabTransition`, properties (pointer type/max points/button count/uniqueId), `primaryPointingDevice()`, `grabChanged` signal signature versioning for Qt 7.
- **Dependencies:** `QInputDevice`, `QObject`.
- **Integration role/risk:** App- and framework-facing abstraction over backend device registration/events.

### `sources/desktop/qtbase/src/gui/kernel/qpointingdevice_p.h`
- **Purpose:** Private implementation details for pointer device state.
- **Key symbols/config:** `EventPointData` persistent grab state, active-point flat map, grab add/remove/clear helpers, tablet lookup helpers, Wacom-related fields (`toolId`, `toolProximity`), logging category declaration.
- **Dependencies:** private input/event headers, `QVarLengthFlatMap`, `QPointer`.
- **Integration role/risk:** Performance-sensitive and correctness-critical internals for multi-touch/grab semantics.

### `sources/desktop/qtbase/src/gui/kernel/qrasterwindow.cpp`
- **Purpose:** Convenience `QWindow` implementation for CPU raster painting via backing store.
- **Key symbols/config:** Private class extends `QPaintDeviceWindowPrivate`; handles resize dirtying, `beginPaint/endPaint/flush`; ctor sets `QSurface::RasterSurface` and allocates `QBackingStore`; destructor resets backing store before window destruction.
- **Dependencies:** `QPaintDeviceWindow` internals, `QBackingStore`, `QPainter`.
- **Integration role/risk:** Thin wrapper for standard raster drawing path; careful backing-store lifetime ordering avoids teardown-time invalid access.

### `sources/desktop/qtbase/src/gui/kernel/qrasterwindow.h`
- **Purpose:** Public class declaration for raster-backed `QPaintDeviceWindow`.
- **Key symbols/config:** Overrides `metric()`, `redirected()`, `resizeEvent()`.
- **Dependencies:** `QPaintDeviceWindow`.
- **Integration role/risk:** User-facing convenience API on top of window/backing-store infrastructure.

### `sources/desktop/qtbase/src/gui/kernel/qscreen.cpp`
- **Purpose:** Public `QScreen` implementation backed by `QPlatformScreen`.
- **Key symbols/config:** Initializes geometry/DPI/orientation/refresh from platform handle with high-DPI scaling; exposes screen metadata, DPI, virtual-sibling geometry aggregation, orientation transforms, native-interface resolution, screen grab logic with DPR conversion; update-emitter class emits changed signals based on state diffs.
- **Dependencies:** `QPlatformScreen` (+ private header), `QGuiApplicationPrivate`, high-DPI internals, native-interface macros.
- **Integration role/risk:** Primary bridge from QPA screen state to public Qt API; correctness of scaling and geometry updates affects all window placement/rendering.
- **Study note:** `grabWindow()` platform coordinate differences and `UpdateEmitter` change-detection strategy are important for cross-platform behavior.

### `sources/desktop/qtbase/src/gui/kernel/qscreen.h`
- **Purpose:** Public API for querying/managing display properties and relationships.
- **Key symbols/config:** Rich `Q_PROPERTY` surface for geometry/DPI/orientation/refresh, virtual sibling APIs, `grabWindow()`, orientation helpers, native interface accessor macro, change signals.
- **Dependencies:** QObject, geometry types, `qnativeinterface`.
- **Integration role/risk:** Main app-facing display abstraction; backed by platform plugin fidelity.

### `sources/desktop/qtbase/src/gui/kernel/qscreen_p.h`
- **Purpose:** Private data model and update-helper for `QScreen`.
- **Key symbols/config:** `QScreenData` snapshot fields; `QScreenPrivate::updateGeometry/updatePrimaryOrientation`; RAII `UpdateEmitter` to emit deltas after updates.
- **Dependencies:** private QObject internals, high-DPI helpers, `qplatformscreen.h`.
- **Integration role/risk:** Internal consistency mechanism for state updates/signals.

### `sources/desktop/qtbase/src/gui/kernel/qscreen_platform.h`
- **Purpose:** Native interface declarations for platform-specific screen handles.
- **Key symbols/config:** `QNativeInterface::QWindowsScreen::handle(HMONITOR)`, `QWaylandScreen::output(wl_output*)`, `QAndroidScreen::displayId()`, `QCocoaScreen::nativeScreen()`, all revisioned via `QT_DECLARE_NATIVE_INTERFACE`.
- **Dependencies:** platform-specific native type headers/forward decls.
- **Integration role/risk:** Controlled escape hatch for platform-native screen operations from Qt API consumers; availability is compile/platform-dependent.

