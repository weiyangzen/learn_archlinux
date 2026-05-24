# Research: sources/desktop/qtbase/src/gui/kernel/qguiapplication_platform.h

Source group: `group-014352-9ba8ba5f646f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/gui/kernel/qguiapplication.cpp`

**Purpose**
- Core implementation of `QGuiApplication` and `QGuiApplicationPrivate`: GUI app lifecycle, platform plugin/theme bootstrapping, global GUI state, event dispatch, and window/input/system integration.

**Important symbols / configuration**
- Globals/state: `platform_integration`, `platform_theme`, `window_list`, `screen_list`, `focus_window`, `popup_list`, `modalWindowList`, `app_font`, `app_pal`, `app_icon`.
- Startup pipeline: `createPlatformIntegration()`, `init_platform()`, `init_plugins()`, `createEventDispatcher()`, `eventDispatcherReady()`, `init()`.
- CLI/env handling: `-platform`, `-platformpluginpath`, `-platformtheme`, `-plugin`, `-qwindowgeometry`, `-qwindowtitle`, `-qwindowicon`, `-reverse`, `-session`; uses `QT_QPA_*` env vars.
- Input/event routing: `processWindowSystemEvent()` dispatches to `processMouseEvent`, `processTouchEvent`, `processKeyEvent`, `processTabletEvent`, etc.
- Modal/popup control: `showModalWindow()`, `hideModalWindow()`, `isWindowBlocked()`, `closeAllPopups()`.
- DPI/screen cache: `devicePixelRatio()`, `resetCachedDevicePixelRatio()`, `_q_updatePrimaryScreenDpis()`.
- App settings propagation: palette/font/layout direction/theme-change handlers.
- Shutdown: destructor tears down clipboard/session manager/theme/integration/threadpool/icons/fonts/caches.

**Dependencies**
- Heavy dependency on QPA interfaces: `QPlatformIntegration`, `QPlatformTheme`, `QPlatformWindow`, `QPlatformCursor`, `QPlatformInputContext`, `QWindowSystemInterface`.
- Core event framework: `QCoreApplication`, `QAbstractEventDispatcher`, `QEvent` hierarchy.
- Screen/window internals: `QScreenPrivate`, `QWindowPrivate`, `QHighDpi`.
- Optional feature gates via `QT_CONFIG(...)` and OS `#ifdef`s.

**Integration role**
- Bridge between public Qt GUI API and platform backend (QPA).
- Normalizes native window-system events into Qt events and enforces cross-platform behavior (double-click, synth mouse/touch, popup/modal blocking).
- Central source of app-wide mutable GUI state consumed by windows, input method, style hints, icon/theme subsystems.

**Risks**
- Large global mutable state and static lifetime ordering risk (init/destruct sequencing).
- Event synthesis/forwarding complexity can cause subtle regressions (duplicate/missing events, ordering bugs).
- Platform plugin load failures are fatal; behavior depends on runtime environment/plugins.
- Multiple conditional code paths by platform/feature increase test matrix and edge-case exposure.

**Study notes**
- Trace startup first: ctor → `init()` → `createPlatformIntegration()` → `init_platform()`.
- Follow `processWindowSystemEvent()` as the main event demux map.
- Read modal/popup blocking flow with `isWindowBlocked()` + `forwardToPopup()`.
- Track high-DPI interactions at call sites using `QHighDpi::to/fromNative*`.

---

## `sources/desktop/qtbase/src/gui/kernel/qguiapplication.h`

**Purpose**
- Public API declaration for `QGuiApplication`: app object, global GUI services, signals/properties, and event-loop entry.

**Important symbols / configuration**
- Convenience macros: `qApp`, `qGuiApp`.
- Key properties: `windowIcon`, `applicationDisplayName`, `desktopFileName`, `layoutDirection`, `platformName`, `quitOnLastWindowClosed`, `primaryScreen`.
- Static global accessors: windows/screens/focus, clipboard, palette/font, input method, keyboard/mouse state, platform/native hooks.
- Lifecycle/event API: `exec()`, `notify()`, `event()`, `sync()`.
- Session management API guarded by `QT_NO_SESSIONMANAGER`.
- Native interface accessor macro integration: `QT_DECLARE_NATIVE_INTERFACE_ACCESSOR(QGuiApplication)`.

**Dependencies**
- Inherits `QCoreApplication`; references GUI types (`QWindow`, `QScreen`, `QStyleHints`, `QInputMethod`, `QIcon`, etc.).
- PIMPL via `QGuiApplicationPrivate`.

**Integration role**
- Stable public facade over the private implementation in `qguiapplication.cpp`/`_p.h`.
- Contract point for application developers and for Qt internals consuming app-level GUI state.

**Risks**
- API surface is broad and mostly static/global; misuse before app construction is common.
- Behavior depends on platform backend and feature flags; some signals are deprecated and event-based replacements are required.

**Study notes**
- Map each public static method to its private implementation path in `qguiapplication.cpp`.
- Note which APIs are property-backed versus computed/runtime-backend dependent.

---

## `sources/desktop/qtbase/src/gui/kernel/qguiapplication_p.h`

**Purpose**
- Private/internal declaration of `QGuiApplicationPrivate` and related internal/native interface types.

**Important symbols / configuration**
- Core private methods: platform integration creation, event dispatcher hooks, all `process*Event` handlers, modal/popup logic, quit logic, palette/theme hooks.
- Static state mirrors cpp globals: input state, screen/window lists, focus/popup/modal pointers, font/palette/icon/theme/platform objects.
- `QLastCursorPosition` helper with custom fuzzy comparison to suppress move-noise.
- Touch/tablet synthesized mouse tracking (`SynthesizedMouseData`, `m_fakeMouseSourcePointId`).
- Threadpool accessor `qtGuiThreadPool()` and primary-screen DPI atomic cache.

**Dependencies**
- Internal QtCore/QtGui private headers, QPA window system internals, optional shortcut/drag/session features.
- Native interface private namespace declarations (`QWindowsApplication`, etc.).

**Integration role**
- Internal contract between GUI kernel implementation and other Qt private components/plugins.
- Encapsulates backend-facing behavior not exposed in public API.

**Risks**
- Not source/binary stable by design; external use is fragile.
- Dense private surface couples many subsystems (input, theme, windows, sessions), increasing change blast radius.

**Study notes**
- Treat as the map of private responsibilities; use it to locate where each GUI event type is processed.
- Pay attention to static members: they explain cross-call shared state in cpp.

---

## `sources/desktop/qtbase/src/gui/kernel/qguiapplication_platform.h`

**Purpose**
- Public native-interface header for platform-specific `QGuiApplication` access (`QNativeInterface` types).

**Important symbols / configuration**
- `QNativeInterface::QX11Application`: exposes `Display*` and `xcb_connection_t*`.
- `QNativeInterface::QWaylandApplication`: exposes Wayland globals (`wl_display`, compositor, seat, keyboard/pointer/touch, serial, optional `xkb_context`).
- `QNativeInterface::QVisionOSApplication`: immersive-space compositor layer hooks.
- Build-time guards: `QT_CONFIG(xcb)`, `QT_CONFIG(wayland)`, `Q_OS_VISIONOS`.

**Dependencies**
- Platform C structs/types from X11/XCB/Wayland/VisionOS SDK interop.
- `QGuiApplication` native interface framework (`qnativeinterface.h`).

**Integration role**
- Safe(ish) typed bridge from Qt app layer to platform-native handles.
- Consumed by platform-specific advanced integrations/extensions.

**Risks**
- Explicit warning: this API can break source/binary compatibility across Qt versions.
- Native handle lifetime/threading constraints are platform-defined and easy to misuse.

**Study notes**
- Pair with `QGuiApplication::resolveInterface()` implementation to see runtime resolution paths.
- Use only when cross-platform abstraction is insufficient.

---

## `sources/desktop/qtbase/src/gui/kernel/qguivariant.cpp`

**Purpose**
- Registers GUI metatype interfaces/conversions for `QVariant` through `QMetaTypeModuleHelper`.

**Important symbols / configuration**
- `QVariantGuiHelper::interfaceForType()` and `convert()` implement GUI-type lookup/conversion rules.
- Conversion pairs include `QColor`↔`QString/QByteArray`, `QFont`↔`QString`, `QPixmap`/`QImage`/`QBitmap` interconversions, `QBrush` conversions, and `QKeySequence` conversions when shortcuts enabled.
- `qRegisterGuiVariant()` installs helper into global `qMetaTypeGuiHelper`.
- `Q_CONSTRUCTOR_FUNCTION(qRegisterGuiVariant)` auto-registers at load time.

**Dependencies**
- Wide set of GUI/Core value types and private metatype infrastructure (`qmetatype_p.h`).

**Integration role**
- Enables QVariant/meta-object conversion behavior for GUI types across signals/properties/dynamic APIs.

**Risks**
- Implicit conversions may be lossy or conditional (e.g., brush style checks, validity checks).
- Global registration timing/order matters for early meta-type usage.

**Study notes**
- Good reference for which GUI QVariant conversions are officially wired by Qt internals.
- For debugging conversion failures, inspect `makePair(toTypeId, fromTypeId)` cases.

---

## `sources/desktop/qtbase/src/gui/kernel/qhighdpiscaling.cpp`

**Purpose**
- Implements high-DPI scaling policy/state and conversions between device-independent and native coordinate systems.

**Important symbols / configuration**
- Global scaling state: `m_factor`, `m_active`, `m_usePlatformPluginDpi`, per-screen factors, DPI adjustment policy.
- Env vars: `QT_ENABLE_HIGHDPI_SCALING`, `QT_SCALE_FACTOR`, `QT_SCREEN_SCALE_FACTORS`, `QT_SCALE_FACTOR_ROUNDING_POLICY`, `QT_DPI_ADJUSTMENT_POLICY`, `QT_USE_PHYSICAL_DPI`.
- Key methods: `initHighDpiScaling()`, `updateHighDpiScaling()`, `setGlobalFactor()`, `setScreenFactor()`, `roundScaleFactor()`, `logicalDpi()`, `scaleAndOrigin()`.
- Parsing helpers: `parseScreenScaleFactorsSpec()`, enum lookup helpers for policies.

**Dependencies**
- `QGuiApplication`, `QScreen`, `QPlatformScreen`, `QPlatformIntegration`, `QScreenPrivate`.
- Logging via `lcHighDpi`.

**Integration role**
- Central scaling policy engine used by GUI/QPA boundary code.
- Feeds `QHighDpi` conversion helpers used across window geometry/input mapping.

**Risks**
- Behavior heavily environment-driven; misconfigured vars can produce surprising scaling.
- Rounding and DPI-adjustment policy interactions can cause UI/text mismatch.
- Screen hotplug and named-factor persistence add complexity.

**Study notes**
- Read in order: init env parse → update with screens → conversion calls.
- Distinguish “Qt scale factor” vs platform OS scale factor; this code handles Qt-side layer.

---

## `sources/desktop/qtbase/src/gui/kernel/qhighdpiscaling_p.h`

**Purpose**
- Private declaration of `QHighDpiScaling` state machine and `QHighDpi` conversion helpers.

**Important symbols / configuration**
- `QHighDpiScaling` API/state declarations (policies, factors, screen factor parsing, `ScaleAndOrigin`).
- `QHighDpi` namespace template helpers: `toNativePixels`, `fromNativePixels`, local/global position mapping, window-geometry mapping, region scaling helpers.
- Compile-time dual path: full implementation vs `QT_NO_HIGHDPISCALING` no-op stubs.

**Dependencies**
- Geometry/math/container types (`QPoint`, `QRect`, `QMargins`, `QRegion`, `QTransform`, etc.).
- `QScreen`, `QWindow`, `QPlatformScreen`.

**Integration role**
- Shared conversion API used pervasively at QtGui↔QPA boundaries to keep coordinate spaces consistent.
- Encodes scaling semantics in reusable templated utilities.

**Risks**
- Wrong helper choice (local vs global vs window geometry) causes subtle coordinate bugs.
- Top-level vs child origin behavior in geometry conversion is easy to misuse.

**Study notes**
- Treat helper families as distinct contracts:
  - `to/fromNativePixels` for sizes/margins/rects
  - `to/fromNativeLocalPosition` for local coordinates
  - `to/fromNativeGlobalPosition` for screen/global coordinates
  - `to/fromNativeWindowGeometry` for `QWindow::geometry()` semantics.

