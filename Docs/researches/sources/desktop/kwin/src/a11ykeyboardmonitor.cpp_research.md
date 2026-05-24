# Research: sources/desktop/kwin/src/a11ykeyboardmonitor.cpp

Source group: `group-011228-a4b3594706a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/CMakeLists.txt`
- **Purpose:** Top-level build recipe for `src/` in KWin: defines core `kwin` shared library, `kwin_wayland` executable, generated DBus code, optional feature gates, install/export rules, and public headers.
- **Important symbols/config:** `KWIN_BUILD_*` conditionals (`X11`, `ACTIVITIES`, `TABBOX`, `SCREENLOCKER`, `NOTIFICATIONS`, `KCMS`), `KWIN_KILLER_BIN`, `KWIN_DIALOG_BIN`, `SOVERSION 6`, Vulkan compile defs (`VULKAN_HPP_NO_EXCEPTIONS`, `VULKAN_HPP_ASSERT_ON_RESULT=void`), `KWinDBusInterfaces` custom target.
- **Dependencies:** Heavy Qt6 + KF6 + Wayland + DRM/EGL/Vulkan/XKB stack; optional XCB/X11 libs; KDecoration3; lcms2; libdisplayinfo; optional systemd, activities, notifications, screenlocker.
- **Integration role:** Central composition point wiring nearly all source modules and subdirs (`backends`, `plugins`, `wayland`, `xwayland`, etc.), and the install-time developer API surface (`include/kwin/...`).
- **Risks:** Build matrix complexity; feature-flag drift between compiled sources and installed headers; duplicated/optional linkage (`epoxy` appears in both public/private scopes).
- **Study notes:** Use this file first to map runtime capabilities and to identify which modules are always present vs feature-conditional.

## `sources/desktop/kwin/src/Messages.sh`
- **Purpose:** Translation extraction script for KWin core (excluding `kcms/*`).
- **Important symbols/config:** Uses `$EXTRACTRC` on `.kcfg` + `.ui`, `$XGETTEXT` on `.cpp` + `.qml`, writes `$podir/kwin.pot`.
- **Dependencies:** KDE l10n tooling environment variables and shell `find`.
- **Integration role:** i18n pipeline hook used by KDE translation workflows.
- **Risks:** Exclusion pattern is path-based; moving files under `kcms/` changes extraction behavior.
- **Study notes:** Confirms translation domain coverage includes QML and C++ in this subtree.

## `sources/desktop/kwin/src/a11ykeyboardmonitor.cpp`
- **Purpose:** Implements `org.freedesktop.a11y.KeyboardMonitor` DBus service for keyboard grab/watch forwarding aimed at screen readers.
- **Important symbols/config:** `processKey(...)`, `GrabKeyboard/WatchKeyboard/SetKeyGrabs`, `emitKeyEvent(...)`, permission gate in `checkPermission()` against `org.gnome.Orca.KeyboardMonitor`.
- **Dependencies:** KWin input stack (`input()->keyboard()->xkb()`), Wayland seat repeat delay, Qt DBus types/watcher.
- **Integration role:** Intercepts key stream and conditionally consumes/forwards events per DBus client grab state.
- **Risks:** Authorization is hardcoded to Orca bus name owner; tight coupling may block other assistive tech. Event-consumption decisions (`true`/`false`) are security- and UX-sensitive.
- **Study notes:** Key behavior hinges on modifier timing (`lastModifierTime` vs repeat delay) and `pressedModifiers` tracking.

## `sources/desktop/kwin/src/a11ykeyboardmonitor.h`
- **Purpose:** Declares DBus-exposed accessibility keyboard monitor and client grab state model.
- **Important symbols/config:** `Q_CLASSINFO("D-Bus Interface", "org.freedesktop.a11y.KeyboardMonitor")`, `KeyStroke`, `GrabData`, signal `KeyEvent(...)`, `processKey(...)`.
- **Dependencies:** `QDBusContext`, `QDBusServiceWatcher`, input event enums.
- **Integration role:** API contract between compositor input handling and assistive clients over DBus.
- **Risks:** `GrabData` has several stateful fields without explicit default initialization for some members; correctness depends on map value initialization/update paths.
- **Study notes:** Serialization operators for `KeyStroke` are part of DBus ABI for this interface.

## `sources/desktop/kwin/src/activation.cpp`
- **Purpose:** Core focus/activation policy implementation, including focus stealing prevention and activation token logic.
- **Important symbols/config:** `setActiveWindow`, `activateWindow`, `requestFocus`, `activateNextWindow`, `allowFullClientRaising`, `mayActivate`; uses `FocusStealingPreventionLevel`.
- **Dependencies:** Workspace/focus chain, virtual desktops, activities (optional), layer-shell, X11 NETWM paths under `KWIN_BUILD_X11`.
- **Integration role:** Central arbiter for who gets focus and when; invoked across user input, window mapping, desktop/activity switching, and protocol requests.
- **Risks:** Policy is complex with many special cases; regressions can cause focus theft or inaccessible windows. Token logic and layer-shell exceptions are subtle.
- **Study notes:** The long comment block documents historical rationale and is essential context when modifying behavior.

## `sources/desktop/kwin/src/activities.cpp`
- **Purpose:** Activity manager bridge: tracks current activity, per-output last desktop per activity, and window membership updates.
- **Important symbols/config:** `m_lastVirtualDesktop`, `setCurrent(...)`, `notifyCurrentDesktopChanged(...)`, `slotCurrentChanged(...)`, `toggleWindowOnActivity(...)`.
- **Dependencies:** `KActivities::Controller`, `KSharedConfig`, workspace/windows/virtual desktop manager.
- **Integration role:** Keeps activity switching coherent with per-output virtual desktop state and restacking/focus behavior.
- **Risks:** Persistent state map consistency (activity/output UUID keys) and recursive transient toggling can create hard-to-debug focus/stack side effects.
- **Study notes:** Startup includes config cleanup/migration behavior; useful when diagnosing session/activity persistence issues.

## `sources/desktop/kwin/src/activities.h`
- **Purpose:** Public/exported declaration of `Activities` service class.
- **Important symbols/config:** exported `KWIN_EXPORT Activities`, signals (`currentChanged`, `added`, `removed`), `findLastDesktopForOutput`.
- **Dependencies:** Plasma Activities controller, shared config, `std::unordered_map` persistence cache.
- **Integration role:** Interface consumed by workspace/activation paths when `KWIN_BUILD_ACTIVITIES` is enabled.
- **Risks:** Public API stability concerns (exported class) and lifecycle expectations around controller service status.
- **Study notes:** `nullUuid()` mirrors upstream activities consumer convention.

## `sources/desktop/kwin/src/appmenu.cpp`
- **Purpose:** Integrates global application menu DBus services with KWin window objects.
- **Important symbols/config:** Watches `org.kde.kappmenu`; optional viewer service `org.kde.kappmenuview`; handlers `slotShowRequest/menuShown/menuHidden`.
- **Dependencies:** Generated `OrgKdeKappmenuInterface`, DBus watcher/calls, workspace decoration settings.
- **Integration role:** Routes menu show/hide state to the correct `Window` based on appmenu service/object-path properties.
- **Risks:** Depends on matching service/object path metadata on windows; missing/incorrect metadata yields silent no-op behavior.
- **Study notes:** Respects decoration button configuration before honoring show requests.

## `sources/desktop/kwin/src/appmenu.h`
- **Purpose:** Declares `ApplicationMenu` coordinator class and signals.
- **Important symbols/config:** `applicationMenuEnabled`, `setViewEnabled`, `applicationMenuEnabledChanged`.
- **Dependencies:** Qt object model + DBus types.
- **Integration role:** Small façade used by workspace/window logic for global menu operations.
- **Risks:** Minimal; primarily state tracking and DBus wiring.
- **Study notes:** Private lookup helper ties runtime menu requests back to a KWin `Window`.

## `sources/desktop/kwin/src/atoms.cpp`
- **Purpose:** Initializes X11 atom registry object with all atom names KWin uses.
- **Important symbols/config:** `Atoms::Atoms()` creates many `Xcb::Atom` wrappers; `retrieveHelpers()` eagerly resolves helper atoms once.
- **Dependencies:** XCB atom utility wrappers.
- **Integration role:** Shared atom dictionary for X11/Xwayland interop across many modules.
- **Risks:** Atom naming/typo mismatches are protocol-level bugs; e.g. member `kde_color_sheme` reflects historical spelling.
- **Study notes:** Most atoms are lazily resolved; helper retrieval is explicit to announce support.

## `sources/desktop/kwin/src/atoms.h`
- **Purpose:** X11-only exported declaration of global atom container.
- **Important symbols/config:** `#if !KWIN_BUILD_X11 #error`, `extern KWIN_EXPORT Atoms *atoms`.
- **Dependencies:** `config-kwin.h`, `utils/xcbutils.h`.
- **Integration role:** Central X11 symbol access point used by X11-specific code paths.
- **Risks:** Global pointer lifetime/order assumptions; include forbidden on non-X11 builds by design.
- **Study notes:** Useful map of all protocol properties/events KWin cares about in X11 mode.

## `sources/desktop/kwin/src/client_machine.cpp`
- **Purpose:** Resolves and classifies a window’s client host as local vs remote.
- **Important symbols/config:** `ClientMachine::resolve(...)`, `checkForLocalhost()`, async helper `GetAddrInfo` with dual `getaddrinfo` queries.
- **Dependencies:** X11 NETWM (`WM2ClientMachine`) when enabled; QtConcurrent/QFutureWatcher; POSIX networking (`gethostname/getaddrinfo`).
- **Integration role:** Supports policy/metadata features that depend on window origin host.
- **Risks:** Async DNS resolution complexity and cancellation/lifetime handling; hostname/canonical-name comparisons can be environment-sensitive.
- **Study notes:** Falls back to `"localhost"` and short-name matching before async resolution.

## `sources/desktop/kwin/src/client_machine.h`
- **Purpose:** Declares host-resolution helper classes and public status API.
- **Important symbols/config:** `GetAddrInfo`, `ClientMachine`, signals `local()` / `localhostChanged()`, inline helpers `localhost()`, `isResolving()`.
- **Dependencies:** X11 types guarded by `KWIN_BUILD_X11`; Qt object/future types.
- **Integration role:** Header contract for host-origin metadata consumers.
- **Risks:** Stateful async API; callers must tolerate delayed `localhostChanged`.
- **Study notes:** `resolve(...)` is compiled only for X11 builds.

## `sources/desktop/kwin/src/compositor.cpp`
- **Purpose:** Main compositor runtime: backend selection, frame loop, output/layer assignment, direct scanout, rendering fallback, presentation.
- **Important symbols/config:** singleton `Compositor::create/self`; `start/stop/reinitialize`; `attemptOpenGLCompositing`, `attemptQPainterCompositing`; `composite(RenderLoop*)`; layer setup helpers (`assignLayers`, `prepareDirectScanout`, `prepareRendering`).
- **Dependencies:** Render backends (EGL/QPainter), scene/item system, output backend/layers, effects, DBus interface, optional notifications.
- **Integration role:** Core frame scheduler and renderer orchestrator for all outputs; bridges scene graph to hardware planes and presentation APIs.
- **Risks:** Very high complexity around fallback paths, direct scanout tests, VRR/tearing, brightness/HDR animation; regressions can cause black screens or severe latency issues.
- **Study notes:** The multi-stage fallback logic (ideal → scene+cursor → primary-only) is key to robustness and worth tracing with logs.

## `sources/desktop/kwin/src/compositor.h`
- **Purpose:** Declares compositor lifecycle and rendering coordination interfaces.
- **Important symbols/config:** `State` enum, `LayerData`, `SetupType`, signals `compositingToggled/aboutToToggleCompositing`.
- **Dependencies:** Render/effect globals, region type, output/view forward declarations.
- **Integration role:** Public control surface used by DBus wrapper and other core modules.
- **Risks:** Singleton/global state and mutable per-render-loop maps require careful synchronization assumptions (event-loop single-threaded model).
- **Study notes:** Header cleanly reflects architecture: backend selection + per-output view/layer management.

## `sources/desktop/kwin/src/config-kwin.h.cmake`
- **Purpose:** CMake-generated compile-time configuration header for KWin.
- **Important symbols/config:** version macros, `KWIN_BUILD_*` feature flags, capability probes (`HAVE_*`), path constants (`KWIN_KILLER_BIN`, `LIBEXEC_DIR`, `XWAYLAND_SESSION_SCRIPTS`).
- **Dependencies:** CMake configure-time variables and detection checks.
- **Integration role:** Global feature gating and path/version constants consumed across source.
- **Risks:** Mismatch between configured flags and runtime assumptions can silently disable functionality.
- **Study notes:** First place to verify which optional subsystems are compiled in a given build.

## `sources/desktop/kwin/src/cursor.cpp`
- **Purpose:** Implements cursor state/theme management and global cursor registry (`Cursors`).
- **Important symbols/config:** singleton `Cursors::self`, hide/show reference counter, theme loading from env/config, `CursorShape::alternatives()` name fallback map, `setSource`.
- **Dependencies:** KConfig, DBus global settings notifications, cursor source abstraction, output geometry.
- **Integration role:** Supplies active cursor geometry/theme and shape resolution for rendering/input subsystems.
- **Risks:** Very large alternative-name table is compatibility-critical; mistakes break cursor fallback on some themes.
- **Study notes:** Theme precedence: env (`XCURSOR_THEME`/`XCURSOR_SIZE`) then KConfig.

## `sources/desktop/kwin/src/cursor.h`
- **Purpose:** Declares cursor abstractions: shape wrapper, per-pointer cursor, and global cursor manager.
- **Important symbols/config:** `ExtendedCursor::Shape`, `CursorShape::name/alternatives`, `Cursor` signals (`posChanged`, `themeChanged`), `Cursors` hide/show API.
- **Dependencies:** Qt object model + KWin geometry types.
- **Integration role:** Type-level contract for cursor producers/consumers and rendering paths.
- **Risks:** `CursorShape` int-based wrapper relies on consistent enum value handling across APIs.
- **Study notes:** `Q_DECLARE_METATYPE(KWin::CursorShape)` enables signal/property transport.

## `sources/desktop/kwin/src/cursorsource.cpp`
- **Purpose:** Implements concrete cursor content sources: themed shape sprites and Wayland surface-backed cursor.
- **Important symbols/config:** `ShapeCursorSource::refresh/selectSprite`, animated sprite timer; `SurfaceCursorSource::update/refresh/reset/frame`.
- **Dependencies:** cursor theme loader (`CursorTheme`), Wayland `SurfaceInterface`.
- **Integration role:** Provides image/hotspot/size updates consumed by `Cursor` and compositor cursor rendering.
- **Risks:** Surface lifecycle correctness (disconnect/reset on destroy) is crucial to avoid stale pointers; animation timing impacts cursor smoothness.
- **Study notes:** Shape fallback uses `CursorShape::alternatives()` when primary name missing.

## `sources/desktop/kwin/src/cursorsource.h`
- **Purpose:** Declares cursor source hierarchy and update contracts.
- **Important symbols/config:** base `CursorSource` (`size`, `hotspot`, `changed`), derived `ShapeCursorSource` and `SurfaceCursorSource`.
- **Dependencies:** Qt image/timer/object types, cursor theme utilities.
- **Integration role:** Interface boundary between cursor content providers and cursor state consumer.
- **Risks:** API is event-driven; consumers must react to `changed()` consistently.
- **Study notes:** `frame(std::chrono::milliseconds)` hook supports frame callbacks for surface-backed cursors.

## `sources/desktop/kwin/src/dbusinterface.cpp`
- **Purpose:** Implements DBus façade objects for `/KWin`, `/Compositor`, `/VirtualDesktopManager`, `/Plugins`.
- **Important symbols/config:** `DBusInterface` methods (`reconfigure`, desktop nav, `queryWindowInfo`, `showDesktop` watcher safety), `CompositorDBusInterface::reinitialize`, desktop and plugin manager wrappers.
- **Dependencies:** Generated adaptors (`kwinadaptor`, `compositingadaptor`, etc.), workspace/compositor/virtual desktop/plugin managers, Qt DBus.
- **Integration role:** External control and introspection surface for scripts/tools/system components.
- **Risks:** API compatibility expectations are high; delayed reply path (`queryWindowInfo`) and service watcher logic in `showDesktop` are easy regression points.
- **Study notes:** `clientToVariantMap()` defines practical DBus window info schema consumed by tooling.

## `sources/desktop/kwin/src/dbusinterface.h`
- **Purpose:** Declares DBus-facing wrapper classes and exported properties/signals/slots.
- **Important symbols/config:** `Q_CLASSINFO` interfaces, `Q_PROPERTY` declarations for desktop/compositor state, CRUD-style virtual desktop slots, plugin load/unload slots.
- **Dependencies:** Qt DBus context/message types and KWin dbus type structs.
- **Integration role:** Stable header contract for generated adaptors and DBus ABI.
- **Risks:** Property/method renames are ABI/API breaks for external automation.
- **Study notes:** Comments clarify separation of concerns from legacy monolithic Workspace DBus interface.

## `sources/desktop/kwin/src/debug_console.cpp`
- **Purpose:** Full implementation of KWin debug console UI: input-event tracing, GL info, window/property trees, input-device model, clipboard/selection data inspection, effect toggling.
- **Important symbols/config:** `DebugConsoleFilter` (InputEventSpy handlers), `DebugConsoleModel`, `InputDeviceModel`, `DataSourceModel`, `DebugConsoleEffectsTab`, many formatting helpers.
- **Dependencies:** Broad core dependencies (workspace/windows/input/xkb/wayland/effects/compositor), Qt Widgets/Model APIs, QtConcurrent, low-level pipe/poll I/O.
- **Integration role:** Developer/operator diagnostics surface for runtime state and event streams.
- **Risks:** Large mixed-responsibility file; UI/model/event spy concurrency and lifetime management are nontrivial. Heavy per-event HTML logging can be expensive.
- **Study notes:** Valuable for understanding internal object properties because it reflects meta-object-exposed state directly.

