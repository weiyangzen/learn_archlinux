# Research: sources/desktop/sddm/src/greeter/waylandkeyboardbackend.cpp

Source group: `group-017538-03ddd7574613`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/sddm/src/greeter/CMakeLists.txt`
- Purpose: Build and install the SDDM greeter executable, with Qt-version-aware target naming and embedded theme resources.
- Important symbols/configuration: `GREETER_TARGET` naming logic (`sddm-greeter` for Qt5, suffixed name for newer Qt), `GREETER_SOURCES`, `qt_add_resources`, optional `JOURNALD_FOUND`, translation deps (`components-translation`, `themes-translation`).
- Dependencies: Qt Quick, XCB/XKB libs, optional journald libs, shared `src/common` sources.
- Integration role: Central build wiring for greeter runtime, theme metadata generation, and install target.
- Risks: Qt target-name compatibility assumptions during upgrades; hard dependency on XCB/XKB linkage even when running Wayland path.
- Study notes: Track how generated `theme.qrc` and `theme/metadata.desktop` feed runtime fallback/theme loading.

### `sources/desktop/sddm/src/greeter/GreeterApp.cpp`
- Purpose: Main greeter app orchestration: theme/config setup, daemon connection, per-screen QML views, CLI parsing, runtime environment prep.
- Important symbols/configuration: `GreeterApp`, `StartupEventType`, `setThemePath()`, `addViewForScreen()`, `startup()`, `mainConfig` knobs (`Numlock`, font, HiDPI, input method), `--test-mode`, `--socket`, `--theme`.
- Dependencies: `GreeterProxy`, `SessionModel`, `UserModel`, `KeyboardModel`, `ScreenModel`, `ThemeConfig/ThemeMetadata`, Qt GUI/QML stack.
- Integration role: Bridges daemon state + system config into QML context properties (`sessionModel`, `userModel`, `sddm`, `keyboard`, etc.) and launches one fullscreen view per screen.
- Risks: Possible null `rootObject()` cursor set assumptions; screen hotplug complexity; theme load errors rely on fallback QRC theme; behavior differences across `xcb` vs `wayland` platform selection.
- Study notes: Event-posted startup defers daemon interaction until app loop is live; view-per-screen model replaced older virtual-desktop single-window approach.

### `sources/desktop/sddm/src/greeter/GreeterApp.h`
- Purpose: Declares greeter application controller and startup event class.
- Important symbols/configuration: `GreeterApp` properties-like setters (`test mode`, `socket`, `themePath`), slots for screen add/remove, members for translators/models/proxy.
- Dependencies: Qt `QObject`, `QScreen`, `QQuickView`; forward declarations for greeter subsystem classes.
- Integration role: Defines ownership graph and lifecycle entry points (`startup()`, `activatePrimary()`).
- Risks: Raw-pointer ownership requires consistent QObject parenting/deletion discipline.
- Study notes: `StartupEvent` custom event is key to startup sequencing used in `main()`.

### `sources/desktop/sddm/src/greeter/GreeterProxy.cpp`
- Purpose: IPC proxy between greeter UI and SDDM daemon via `QLocalSocket`.
- Important symbols/configuration: `GreeterProxyPrivate`, outbound greeter messages (`PowerOff`, `Reboot`, `Login`, etc.), inbound daemon message switch (`Capabilities`, `HostName`, login status, info).
- Dependencies: `Messages.h` protocol enums, `SocketWriter`, `SessionModel`, `QLocalSocket`, `QDataStream`.
- Integration role: Exposes daemon capabilities/state as Qt properties/signals consumable by QML and `GreeterApp`.
- Risks: Message framing robustness depends on protocol correctness; unknown messages only warn; login requires pre-set session model.
- Study notes: Capability bitmask translation to booleans is a key protocol boundary to verify when daemon protocol changes.

### `sources/desktop/sddm/src/greeter/GreeterProxy.h`
- Purpose: Public QObject API for daemon control and state notifications.
- Important symbols/configuration: `Q_PROPERTY` for hostname/power actions availability, slots for power/login actions, signals for daemon events.
- Dependencies: Qt meta-object system; forward-declared `SessionModel`.
- Integration role: Stable interface injected into QML as `sddm` context property.
- Risks: Const `login(...)` still performs IPC side effects (intentional but easy to misread).
- Study notes: Review QML usage of capability properties to trace shutdown/reboot UI enablement.

### `sources/desktop/sddm/src/greeter/KeyboardBackend.h`
- Purpose: Abstract backend interface for keyboard state/layout handling.
- Important symbols/configuration: Pure virtual API `init`, `disconnect`, `sendChanges`, `dispatchEvents`, `connectEventsDispatcher`.
- Dependencies: `KeyboardModelPrivate`, `KeyboardModel`.
- Integration role: Strategy base used by platform-specific backends (XCB/Wayland).
- Risks: Manual lifetime and shared mutable `KeyboardModelPrivate*` can cause backend/model coupling issues.
- Study notes: Contract implies backend must both push changes and poll/dispatch external state updates.

### `sources/desktop/sddm/src/greeter/KeyboardLayout.cpp`
- Purpose: Simple value-object implementation for keyboard layout names.
- Important symbols/configuration: `m_short`, `m_long`, getters.
- Dependencies: `KeyboardLayout.h`/Qt `QString`.
- Integration role: Instances populate `KeyboardModel` layouts list for QML.
- Risks: None significant; immutable-style object.
- Study notes: Layout objects are QObject-derived but manually deleted by model.

### `sources/desktop/sddm/src/greeter/KeyboardLayout.h`
- Purpose: QObject wrapper for keyboard layout metadata exposed to QML.
- Important symbols/configuration: `Q_PROPERTY shortName`, `Q_PROPERTY longName` (both `CONSTANT`).
- Dependencies: QtCore QObject.
- Integration role: Typed entries in `KeyboardModel::layouts`.
- Risks: Constructor not marked `explicit`; minor API footgun only.
- Study notes: `CONSTANT` indicates values fixed after construction.

### `sources/desktop/sddm/src/greeter/KeyboardModel.cpp`
- Purpose: Keyboard state model selecting and delegating to platform backend.
- Important symbols/configuration: Backend selection via `QGuiApplication::platformName()`, properties for num/caps lock, layout index/list, `dispatchEvents()` change detection.
- Dependencies: `KeyboardModel_p.h`, `XcbKeyboardBackend`, `WaylandKeyboardBackend`, Qt GUI platform detection.
- Integration role: Exposed to QML as `keyboard`; mediates user actions and backend sync.
- Risks: Wayland backend currently disabled, so feature parity differs by platform; manual deletion of layout QObjects.
- Study notes: `dispatchEvents()` snapshots old state then emits granular change signals only on differences.

### `sources/desktop/sddm/src/greeter/KeyboardModel.h`
- Purpose: Public Qt model API for keyboard toggles/layout control.
- Important symbols/configuration: Q_PROPERTIES (`numLock`, `capsLock`, `currentLayout`, `layouts`, `enabled`), update signals, backend pointer.
- Dependencies: Qt QObject/list types; backend/private forward declarations.
- Integration role: QML-facing control/state contract for keyboard UI.
- Risks: `layouts` is `QList<QObject*>`, weakly typed at QML/API boundary.
- Study notes: `dispatchEvents()` is private slot used by backend event notifier plumbing.

### `sources/desktop/sddm/src/greeter/KeyboardModel_p.h`
- Purpose: Private shared data for keyboard model/backends.
- Important symbols/configuration: `Indicator { enabled, mask }`, `enabled` flag, `layout_id`, `layouts`.
- Dependencies: Qt `QList<QObject*>`.
- Integration role: Common mutable state accessed by backend implementations.
- Risks: Shared mutable struct lacks synchronization/encapsulation; assumes single-threaded event loop.
- Study notes: `mask` fields are backend-populated XKB modifier mappings.

### `sources/desktop/sddm/src/greeter/ScreenModel.cpp`
- Purpose: Single-screen list model abstraction kept for QML compatibility.
- Important symbols/configuration: roles `name`, `geometry`; `primary()` returns `0` or `-1`; `rowCount()` fixed to one row.
- Dependencies: Qt `QAbstractListModel`, `QScreen`, `QGuiApplication`.
- Integration role: Each view gets its own `ScreenModel` representing only its assigned screen.
- Risks: `primaryChanged` signal exists but no visible emit path here; consumers may expect updates.
- Study notes: Geometry returned is normalized to `(0,0,size)` rather than global screen coordinates.

### `sources/desktop/sddm/src/greeter/ScreenModel.h`
- Purpose: Declares minimal per-screen model API for QML.
- Important symbols/configuration: `ScreenRoles`, `primary` property, `geometry()` slot.
- Dependencies: Qt model base classes/types.
- Integration role: Compatibility layer for themes expecting `screenModel`.
- Risks: Legacy API surface may obscure newer per-view architecture.
- Study notes: Model intentionally does not represent multi-screen list globally anymore.

### `sources/desktop/sddm/src/greeter/SessionModel.cpp`
- Purpose: Builds and maintains available login sessions (X11/Wayland) from `.desktop` entries.
- Important symbols/configuration: `populate()`, role data mapping, `/dev/dri` gate for Wayland sessions, `QFileSystemWatcher` auto-refresh, `stateConfig.Last.Session`.
- Dependencies: `Session`, `Configuration`, Qt filesystem/process env utilities.
- Integration role: Session chooser data source for QML and login requests via `GreeterProxy`.
- Risks: In directory-change refresh path, `d->sessions.clear()` drops pointers without deletion (possible leak); duplicate handling depends on filename uniqueness across dirs.
- Study notes: `TryExec` resolution checks absolute path or `PATH` lookup before exposing a session.

### `sources/desktop/sddm/src/greeter/SessionModel.h`
- Purpose: Public session list model contract.
- Important symbols/configuration: roles (`directory`, `file`, `type`, `name`, `exec`, `comment`), `lastIndex`, `count`.
- Dependencies: `Session.h`, Qt model classes.
- Integration role: QML-readable list and index mapping used by greeter login flow.
- Risks: `count` property is `CONSTANT`, so QML expecting dynamic updates should rely on model signals instead.
- Study notes: Internal `populate()` is central extension point for future session-source logic.

### `sources/desktop/sddm/src/greeter/UserModel.cpp`
- Purpose: Enumerates local users for greeter display with filtering, sorting, dedup, and avatar resolution.
- Important symbols/configuration: UID/shell/user hide filters from `mainConfig.Users.*`, avatar controls (`EnableAvatars`, threshold), `containsAllUsers`, `stateConfig.Last.User`.
- Dependencies: POSIX passwd APIs (`getpwent`, `getpwnam`), Qt file/string utilities, `Constants.h` accountsservice path macro.
- Integration role: Supplies login user list and metadata to QML; adapts scope based on theme need (`needAllUsers`).
- Risks: Full passwd scan cost on large identity backends; mixed icon fallback paths; adding `lastUser` when truncated may use `themeDefaultFace` path directly.
- Study notes: Model can intentionally be partial (`containsAllUsers=false`) to keep greeter responsive for large user sets.

### `sources/desktop/sddm/src/greeter/UserModel.h`
- Purpose: Public user list model API for greeter themes.
- Important symbols/configuration: roles (`name`, `realName`, `homeDir`, `icon`, `needsPassword`) plus properties `lastIndex`, `lastUser`, `disableAvatarsThreshold`, `containsAllUsers`.
- Dependencies: Qt `QAbstractListModel`.
- Integration role: QML-facing user selection data source with theme-aware capability flags.
- Risks: `count` declared `CONSTANT` though underlying list is fixed post-construction in current implementation.
- Study notes: `containsAllUsers` informs themes whether lazy/truncated population was applied.

### `sources/desktop/sddm/src/greeter/XcbKeyboardBackend.cpp`
- Purpose: X11/XCB implementation for keyboard LEDs/layout query, updates, and event handling.
- Important symbols/configuration: XKB extension init (`xcb_xkb_use_extension`), lock state updates (`xcb_xkb_latch_lock_state`), layout parsing (`parseShortNames`), event subscription (`STATE_NOTIFY`, `NEW_KEYBOARD_NOTIFY`).
- Dependencies: `xcb`/`xcb-xkb`, `QSocketNotifier`, `KeyboardLayout`, Qt regex/debug.
- Integration role: Provides fully functional keyboard control path when platform is `xcb`.
- Risks: `initLayouts()` checks `error` though reply call passes `nullptr` for error output (likely bug); raw XCB memory/error handling is fragile; typo in log (`xck-xkb`).
- Study notes: Layout short-name extraction is heuristic regex on symbols atom; verify behavior for uncommon layout naming schemes.

### `sources/desktop/sddm/src/greeter/XcbKeyboardBackend.h`
- Purpose: Declares XCB keyboard backend implementation details.
- Important symbols/configuration: helper methods (`initLedMap`, `initLayouts`, `initState`, atom helpers), static `parseShortNames`, XCB connection/notifier members.
- Dependencies: `KeyboardBackend`, xcb/xkb headers, Qt types.
- Integration role: Concrete backend selected by `KeyboardModel` on X11.
- Risks: Macro workaround around `explicit` keyword in xcb headers indicates upstream header friction.
- Study notes: Header captures full backend capability surface; useful map when tracing keyboard-related bugs.

### `sources/desktop/sddm/src/greeter/theme.qrc`
- Purpose: Embedded fallback greeter theme resource manifest.
- Important symbols/configuration: `/theme` prefix, aliases for images/QML/config, generated `metadata.desktop` from build dir.
- Dependencies: CMake variable substitution and generated metadata file.
- Integration role: Used as guaranteed fallback theme when external theme fails to load.
- Risks: Resource alias mismatch or missing generated metadata would break fallback consistency.
- Study notes: `GreeterApp` explicitly falls back to `qrc:/theme/Main.qml` and injects `__sddm_errors`.

### `sources/desktop/sddm/src/greeter/waylandkeyboardbackend.cpp`
- Purpose: Wayland keyboard backend stub with preliminary XML layout parsing helper.
- Important symbols/configuration: `parseRules()` XML walker for xkb rules, `init()` sets `d->enabled = false`, no-op methods for changes/events.
- Dependencies: Qt XML/file APIs, `KeyboardLayout`, shared keyboard private state.
- Integration role: Placeholder backend selected on Wayland, currently intentionally disabling keyboard layout/LED functionality.
- Risks: Feature gap vs X11; unused parsing helper indicates incomplete implementation path.
- Study notes: Comment links indicate known upstream discussion; this file is a likely target for future Wayland parity work.

### `sources/desktop/sddm/src/greeter/waylandkeyboardbackend.h`
- Purpose: Declares Wayland backend class conforming to `KeyboardBackend` interface.
- Important symbols/configuration: Overrides all virtual methods, currently minimal.
- Dependencies: `KeyboardBackend`.
- Integration role: Enables platform-specific backend dispatch in `KeyboardModel`.
- Risks: API complete but behavior intentionally empty, so callers must rely on `enabled` checks.
- Study notes: Keep aligned with backend interface if new methods are added to `KeyboardBackend`.

