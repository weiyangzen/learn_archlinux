# Research: sources/desktop/kwin/src/virtualdesktopsdbustypes.cpp

Source group: `group-011233-df6938b91b1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/shadow.cpp`
- **Purpose:** Implements `KWin::Shadow`, a compositor-facing shadow model for windows, supporting multiple backends (decoration, Wayland, X11 property, internal Qt window properties).
- **Important symbols/config:** `Shadow::createShadow()` fallback order; `init(...)` overloads for X11 `QList<uint32_t>`, `KDecoration3::Decoration*`, `ShadowInterface`, and `QWindow*`; emits `offsetChanged`, `textureChanged`, `rectChanged`.
- **Dependencies/integration:** Integrates with `Window`, `InternalWindow`, `X11Window`, `wayland::SurfaceInterface/ShadowInterface`, `KDecoration3::DecorationShadow`, `GraphicsBufferView`, XCB image/property APIs.
- **Risks/study notes:** Source precedence in `updateShadow()` can change behavior when multiple shadow sources exist; X11 path assumes valid 12-field property contract; texture copies may be expensive (many `QImage::copy()`); signal disconnection/reconnection for decoration shadow is critical to avoid stale callbacks.

### `sources/desktop/kwin/src/shadow.h`
- **Purpose:** Declares the shadow abstraction and update/factory API used by compositor and window lifecycle logic.
- **Important symbols/config:** `ShadowElements` enum (8-tile layout), `createShadow()`, `updateShadow()`, `offset()`, `elementSize()`, `decorationShadow()`.
- **Dependencies/integration:** Uses `RectF`, `QImage`, `QMarginsF`, forward-declared `Window`, `ShadowInterface`, `KDecoration3::DecorationShadow`, optional X11 helpers.
- **Risks/study notes:** API exposes both decoration-backed and bitmap-backed paths; consumers must branch on `hasDecorationShadow()` correctly.

### `sources/desktop/kwin/src/shortcutdialog.ui`
- **Purpose:** Qt Designer UI for per-window shortcut assignment dialog.
- **Important symbols/config:** `QKeySequenceEdit`, clear button wired to `keySequenceEdit.clear()`, warning `QLabel`, OK/Cancel `QDialogButtonBox`.
- **Dependencies/integration:** Bound to `ShortcutDialog` in `useractions.cpp` via generated `ui_shortcutdialog.h`.
- **Risks/study notes:** Base UI is minimal; behavior correctness is in C++ slot logic, not in `.ui`.

### `sources/desktop/kwin/src/sm.cpp`
- **Purpose:** Session management implementation: save/restore window session data, DBus session state control, and Wayland logout-close flow.
- **Important symbols/config:** `sessionConfig()`, `SessionManager::storeSession/loadSession/addSessionInfo`, X11-only `storeClient()` and `takeSessionInfo()`, DBus slots `setState`, `closeWaylandWindows`, timers (`10s` warning, `2min` force-continue).
- **Dependencies/integration:** Uses `Workspace`, `VirtualDesktopManager`, `X11Window`, `XdgToplevelWindow`, `KConfig`, DBus adaptor, optional `KNotification/KService`.
- **Risks/study notes:** Static `KConfig*` cache in `sessionConfig()` is global mutable state; session matching heuristics (`sessionId/windowRole/resource/wmCommand`) can mis-associate similar windows; close/logout flow has many async branches guarded by `m_closingWindowsGuard`.

### `sources/desktop/kwin/src/sm.h`
- **Purpose:** Declares `SessionManager` DBus API and `SessionInfo` persistence schema.
- **Important symbols/config:** `SMSavePhase`, `SessionState`, DBus slots/signals, `SessionInfo` fields for geometry/state/stacking/activity/shortcut.
- **Dependencies/integration:** Inherits `QObject` + `QDBusContext`; references `X11Window`, `XdgToplevelWindow`, `DecorationPolicy`, `WindowType`.
- **Risks/study notes:** Header still declares `loadSessionInfo()` though implementation path uses `loadSession()` + `addSessionInfo()`; worth checking dead declaration usage.

### `sources/desktop/kwin/src/syncalarmx11filter.cpp`
- **Purpose:** Handles X Sync alarm notify events and acknowledges sync requests on matching X11 clients.
- **Important symbols/config:** `SyncAlarmX11Filter::event()`, compare `(alarm, counter hi/lo)` to `client->syncRequest()`, then `client->ackSync()`.
- **Dependencies/integration:** Extends `X11EventFilter`; uses `workspace()->findClient(...)` and XCB sync event structs.
- **Risks/study notes:** Matching depends on exact counter values; stale/missed counters could prevent `ackSync()` and affect client responsiveness.

### `sources/desktop/kwin/src/syncalarmx11filter.h`
- **Purpose:** Declares the X11 sync alarm event filter.
- **Important symbols/config:** Constructor registers event type via base class; override `event(xcb_generic_event_t*)`.
- **Dependencies/integration:** Tied to X11 event dispatch subsystem.
- **Risks/study notes:** Minimal wrapper; behavior entirely in `.cpp`.

### `sources/desktop/kwin/src/tablet_input.cpp`
- **Purpose:** Tablet tool/pad input handler in KWin input redirection, including cursor source management and event forwarding.
- **Important symbols/config:** `TabletInputRedirection` event methods (`tabletToolAxis/Tip/Proximity/Button`, pad strip/ring/dial); implicit grab tracking (`m_tipDown`, `m_buttonDown`); output cycling action (`Move Tablet to Next LogicalOutput`).
- **Dependencies/integration:** Uses `InputRedirection`, Wayland `TabletManagerV2/TabletSeatV2/TabletToolV2`, `Cursors`, `Workspace`, OSD, decoration hover forwarding.
- **Risks/study notes:** `setPosition()` assumes `outputAt()` returns non-null before confine; relative-mode and sync-with-mouse paths can affect focus semantics; per-tool cursor lifecycle (`m_cursorByTool`) should be validated against hotplug/removal.

### `sources/desktop/kwin/src/tablet_input.h`
- **Purpose:** Declares tablet input redirection API and state.
- **Important symbols/config:** High-frequency tool/pad event entry points, `haveImplicitGrab()`, focus/decor hooks overrides.
- **Dependencies/integration:** Inherits `InputDeviceHandler`; tracks tool→cursor map.
- **Risks/study notes:** Header exposes many event ingress points; correctness depends on caller ordering and init lifecycle.

### `sources/desktop/kwin/src/tabletmodemanager.cpp`
- **Purpose:** Determines effective tablet mode from hardware switch/events and device topology fallback, with config override and DBus export.
- **Important symbols/config:** `blocksTabletMode()` udev tag `kwin-ignore-tablet-mode`; `TabletModeSwitchEventSpy`; fallback `TabletModeTouchpadRemovedSpy`; config key `Input/TabletMode` (`auto|on|off`).
- **Dependencies/integration:** `InputRedirection`, libinput device wrapper, `KConfigWatcher`, DBus object `/org/kde/KWin` interface `org.kde.KWin.TabletModeManager`.
- **Risks/study notes:** Auto-detection fallback infers “tablet mode” as `hasTouch && !hasPointer`, which may misclassify hybrid setups; config override emits state changes based on effective mode transitions.

### `sources/desktop/kwin/src/tabletmodemanager.h`
- **Purpose:** Declares tablet mode manager state machine and DBus-facing properties.
- **Important symbols/config:** `ConfiguredMode {Auto,Off,On}`, properties `tabletModeAvailable`, `tabletMode`, signals `tabletModeChanged`, `tabletModeAvailableChanged`.
- **Dependencies/integration:** QObject + KConfig watcher; consumed by UI/policy layers via DBus/properties.
- **Risks/study notes:** `m_detecting` naming maps to “availability” concept; verify semantic consistency in downstream code.

### `sources/desktop/kwin/src/touch_input.cpp`
- **Purpose:** Touch input handler for down/up/motion/cancel/frame and focus routing.
- **Important symbols/config:** `m_activeTouchPoints`, `focusUpdatesBlocked()` logic (multi-touch and drag suppression), `cancel()` behavior to synthesize filter cancel when compositor aborts sequence.
- **Dependencies/integration:** `InputDeviceHandler`, Wayland `SeatInterface`, `InputEventSpy/InputEventFilter`, optional screen locker integration.
- **Risks/study notes:** Focus update is coupled to single-touch-first semantics; `m_windowUpdatedInCycle` guard is subtle and can affect gesture/window targeting races.

### `sources/desktop/kwin/src/touch_input.h`
- **Purpose:** Declares touch redirection public API and state accessors.
- **Important symbols/config:** `processDown/Up/Motion`, `cancel`, `frame`, `decorationPressId`, `touchPointCount`.
- **Dependencies/integration:** Inherits `InputDeviceHandler`; interacts with decoration handling hooks.
- **Risks/study notes:** `positionValid()` only true with active points; consumers must not rely on stale `m_lastPosition` after touch end.

### `sources/desktop/kwin/src/useractionprompt.cpp`
- **Purpose:** Launches external helper dialog process for user-action warnings (e.g., no-border/fullscreen undo prompt).
- **Important symbols/config:** `UserActionPrompt::Prompt`, `shouldShow()` reads `kwin_dialogsrc` key `Notification Messages/altf3warning`, helper binary resolution via `KWIN_DIALOG_BIN` or build-dir fallback.
- **Dependencies/integration:** `QProcess`, `Window` subtype detection (`X11Window`/`XdgToplevelWindow`), `waylandServer()->exportAsForeign()`, startup environment handling.
- **Risks/study notes:** Assumes window is X11 or xdg toplevel; helper contract uses exit code `2` for undo; Wayland path alters env (`QT_WAYLAND_RECONNECT` removed).

### `sources/desktop/kwin/src/useractionprompt.h`
- **Purpose:** Declares prompt helper lifecycle and undo/finished signals.
- **Important symbols/config:** `start()`, `quit()`, `isRunning()`, `shouldShow()`, `undoRequested`.
- **Dependencies/integration:** Generic QObject/QProcess wrapper used by user action menu flow.
- **Risks/study notes:** Caller must connect `finished` for cleanup (done in `useractions.cpp`).

### `sources/desktop/kwin/src/useractions.cpp`
- **Purpose:** Implements window user-actions menu, window operation dispatch, per-window shortcut dialog, and global window-management shortcuts initialization.
- **Important symbols/config:** `UserActionsMenu` lifecycle (`init/menuAboutToShow/slotWindowOperation`), `Workspace::initShortcuts()`, `performWindowOperation()`, `ShortcutDialog` validation against `KGlobalAccel`.
- **Dependencies/integration:** Broad integration with `Workspace`, `Window`, `VirtualDesktopManager`, `LogicalOutput`, scripting extensions, activities, global accel, prompts (`UserActionPrompt`).
- **Risks/study notes:** Large, high-coupling file with many conditionals/build flags; queued invocation in `slotWindowOperation` avoids decoration-destruction crash (important invariant); shortcut conflict handling relies on runtime accelerator DB and window activation shortcut namespace (`_k_session:`).

### `sources/desktop/kwin/src/useractions.h`
- **Purpose:** Declares user actions context menu and `ShortcutDialog`.
- **Important symbols/config:** Menu construction helpers (`initDesktopPopup/initScreenPopup/initActivityPopup`), operation slot, prompt helper hook, dialog signal `dialogDone(bool)`.
- **Dependencies/integration:** Uses generated `Ui::ShortcutDialog`; includes `useractionprompt.h`.
- **Risks/study notes:** Many raw `QMenu*/QAction*` members managed manually; `discard()` path must remain consistent to avoid stale pointers.

### `sources/desktop/kwin/src/virtualdesktops.cpp`
- **Purpose:** Core virtual desktop manager: desktop objects, grid layout/navigation, persistence, shortcuts/gestures, Wayland protocol exposure, per-output current desktop state.
- **Important symbols/config:** `VirtualDesktopManager` singleton, `VirtualDesktopGrid`, `setCount/setRows/setCurrent`, `create/remove/moveVirtualDesktop`, gesture threshold `GESTURE_SWITCH_THRESHOLD=.25`, config group `Desktops` (`Number`, `Rows`, `Name_i`, `Id_i`), max desktops `25`.
- **Dependencies/integration:** Workspace outputs/activities, KGlobalAccel, Wayland `PlasmaVirtualDesktopManagementInterface`, optional X11 `NETRootInfo`.
- **Risks/study notes:** Per-output vs global mode has nontrivial propagation semantics; removal/reordering updates x11 IDs and current desktop mappings; static `s_loadingDesktopSettings` gates save side effects; gesture current-changing signaling affects animation consumers.

### `sources/desktop/kwin/src/virtualdesktops.h`
- **Purpose:** Declares virtual desktop data model (`VirtualDesktop`), grid helper, and manager API/signals.
- **Important symbols/config:** Q_PROPERTIES (`count`, `current`, `navigationWrappingAround`, `perOutputVirtualDesktops`), direction enum, signals for add/remove/move/current-changing/layout changes.
- **Dependencies/integration:** Exposes API to QML, workspace logic, and protocol backends.
- **Risks/study notes:** API surface is large; callers should use manager navigation helpers instead of reimplementing adjacency logic.

### `sources/desktop/kwin/src/virtualdesktopsdbustypes.cpp`
- **Purpose:** DBus marshalling/unmarshalling operators for virtual desktop metadata structs/vectors.
- **Important symbols/config:** `operator<<`/`>>` for `DBusDesktopDataStruct` and vector, array element type `qMetaTypeId`.
- **Dependencies/integration:** Used by DBus interfaces exchanging desktop lists.
- **Risks/study notes:** Serialization order (`position,id,name`) is contract-sensitive; must stay consistent with consumers.

### `sources/desktop/kwin/src/virtualdesktopsdbustypes.h`
- **Purpose:** Declares DBus desktop data structs and metatype registrations.
- **Important symbols/config:** `DBusDesktopDataStruct {position,id,name}`, `DBusDesktopDataVector`, `Q_DECLARE_METATYPE`.
- **Dependencies/integration:** Required for QVariant/DBus transport.
- **Risks/study notes:** Typedef kept as `QList`; any ABI-sensitive changes here ripple into DBus adapters.

### `sources/desktop/kwin/src/virtualkeyboard_dbus.cpp`
- **Purpose:** DBus adapter exposing `InputMethod` virtual keyboard state/control.
- **Important symbols/config:** Registers `/VirtualKeyboard`, forwards properties and commands (`setMode`, `setActive`, `forceActivate`, `willShowOnActive`).
- **Dependencies/integration:** `InputMethod` backend object, session bus object export flags.
- **Risks/study notes:** `setMode(int)` performs unchecked cast to enum; invalid DBus values rely on `InputMethod` robustness.

### `sources/desktop/kwin/src/virtualkeyboard_dbus.h`
- **Purpose:** Declares DBus interface `org.kde.kwin.VirtualKeyboard`.
- **Important symbols/config:** Properties (`available`, `mode`, `active`, `visible`, `activeClientSupportsTextInput`) and scriptable signals.
- **Dependencies/integration:** Thin wrapper around `InputMethod`.
- **Risks/study notes:** DBus API stability matters for shell/UI clients.

### `sources/desktop/kwin/src/watchdog.cpp`
- **Purpose:** Systemd watchdog heartbeat helper initialized at app startup.
- **Important symbols/config:** Reads env `WATCHDOG_USEC`/`WATCHDOG_PID`, halves interval, sends `READY=1` then periodic `WATCHDOG=1` via `sd_pid_notify`, startup hook `Q_COREAPP_STARTUP_FUNCTION(setupWatchdog)`.
- **Dependencies/integration:** systemd `sd-daemon`, Qt timer/event loop.
- **Risks/study notes:** Environment parsing failure disables watchdog silently (debug logs only); kernel/systemd signaling failures are logged critical and can lead to service kill.

### `sources/desktop/kwin/src/wayland_server.cpp`
- **Purpose:** Central Wayland server bootstrap and runtime integration point: protocol globals, connection plumbing, window registration, output wiring, lockscreen, Xwayland/input-method bridges.
- **Important symbols/config:** `WaylandServer::init/start/initWorkspace`, `KWinDisplay::allowInterface` permission filtering (blacklist + `X-KDE-Wayland-Interfaces` checks), many protocol manager creations, optional env toggles (`KWIN_WAYLAND_NO_PERMISSION_CHECKS`, `KWIN_WAYLAND_SUPPORT_XX_FRACTIONAL_SCALE_V2`, `..._XX_PIP_V1`, buffer size env).
- **Dependencies/integration:** Heavy integration across workspace, outputs/backend, session, Xwayland, screenlocker, virtually all internal Wayland protocol interfaces.
- **Risks/study notes:** High-complexity initialization order (workspace-created timing, optional features); interface permission policy and caching (`requestedInterfaces` property) is security-critical; lockscreen and output lifecycle involve async object ownership and require careful signal cleanup.

### `sources/desktop/kwin/src/wayland_server.h`
- **Purpose:** Declares `WaylandServer` singleton API, protocol accessors, connection factories, and window/output hooks.
- **Important symbols/config:** Accessors for key managers (`seat`, `tabletManagerV2`, `windowManagement`, etc.), connection helpers (`createXWaylandConnection`, `createInputMethodConnection`, generic `createConnection`), signals (`windowCreated/Added/Removed`, `initialized`, `lockStateChanged`).
- **Dependencies/integration:** Core cross-module service locator used throughout KWin Wayland stack.
- **Risks/study notes:** Large mutable state surface; many raw pointers and conditional members require strict lifecycle sequencing.

### `sources/desktop/kwin/src/waylandshellintegration.cpp`
- **Purpose:** Minimal base constructor implementation for shell-integration abstraction.
- **Important symbols/config:** `WaylandShellIntegration::WaylandShellIntegration(QObject*)`.
- **Dependencies/integration:** Base QObject used by concrete shell integrations (e.g., xdg/layer shell integrations).
- **Risks/study notes:** No logic here; behavior is in derived integrations.

### `sources/desktop/kwin/src/waylandshellintegration.h`
- **Purpose:** Declares lightweight base class emitting `windowCreated(Window*)` for Wayland shell integrations.
- **Important symbols/config:** Single signal contract for integration modules.
- **Dependencies/integration:** Includes `window.h`; used as common abstraction point.
- **Risks/study notes:** Very small API; primarily architectural glue.

