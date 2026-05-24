# Research: sources/desktop/gnome-shell/js/ui/extensionDownloader.js

Source group: `group-010239-4c688ae09656`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/js/ui/closeDialog.js`
- **Purpose:** Implements `Meta.CloseDialog` UI for hung windows (“Force Quit” / “Wait”), including dimming the window and periodic alive checks.
- **Important symbols/config:** `FROZEN_WINDOW_BRIGHTNESS=-0.3`, `DIALOG_TRANSITION_TIME=150`, `ALIVE_TIMEOUT=5000`; `vfunc_show/hide/focus`; `Meta.CloseDialogResponse`.
- **Dependencies:** `Meta`, `Shell.WindowTracker`, `Clutter` effects/animation, `GLib` timeout, local `Dialog` module.
- **Integration role:** Bound to a `Meta.Window`; overlays dialog on compositor actor, controls compositor unredirect during modal display.
- **Risks:** Theme scale-factor signal uses `connect` (not object-bound) and is not explicitly disconnected; assumes compositor private/surface child exist.
- **Study notes:** Follow lifecycle: `_initDialog()` → `_addWindowEffect()` → timeout `check_alive()` loop → `response()` path → animated hide/destruction.

## `sources/desktop/gnome-shell/js/ui/components.js`
- **Purpose:** Session-mode-driven component loader/unloader.
- **Important symbols/config:** `_allComponents` cache; `_enabledComponents`; dynamic import `./components/${name}.js`; `enable()/disable()`.
- **Dependencies:** `Main.sessionMode` (`components`, `isLocked`), ESM dynamic import.
- **Integration role:** Central switch that activates optional shell subcomponents when session mode updates.
- **Risks:** `Promise.allSettled()` swallows enable failures unless `logError` in callee; rapid session updates can overlap async enable work.
- **Study notes:** Read with session mode definitions to see exact component names and lock-screen behavior.

## `sources/desktop/gnome-shell/js/ui/ctrlAltTab.js`
- **Purpose:** Implements Ctrl+Alt+Tab panel/window switcher and ordering.
- **Important symbols/config:** `SortGroup` (`TOP/MIDDLE/BOTTOM`), `POPUP_APPICON_SIZE=96`, `CtrlAltTabManager.popup()`, custom `SwitcherPopup` subclass.
- **Dependencies:** `Main`, `Meta.TabList.DOCKS`, `Shell.WindowTracker`, `SwitcherPopup`, `Params`.
- **Integration role:** Aggregates focusable shell groups + dock/desktop windows into one keyboard navigation surface.
- **Risks:** Relies on actor transformed X for sort stability; popup singleton (`this._popup`) suppresses re-entry while open.
- **Study notes:** Trace from keybinding action → `popup()` item build → `CtrlAltTabPopup._finish()` focus transfer.

## `sources/desktop/gnome-shell/js/ui/dash.js`
- **Purpose:** Overview dash (favorites + running apps), icon sizing, drag-reorder/favorite/unfavorite, labels, separators.
- **Important symbols/config:** `DASH_ANIMATION_TIME=200`; `DashItemContainer`; `ShowAppsIcon`; `Dash._redisplay()` diff logic; `handleDragOver/acceptDrop`.
- **Dependencies:** `AppDisplay`, `AppFavorites`, `DND`, `IconGrid`, `Main`, `Overview`, `Shell.AppSystem`, `Meta.LaterType`.
- **Integration role:** Core launcher strip in overview; integrates with DND monitors and favorites settings.
- **Risks:** `_redisplay()` move logic assumes mostly single-item moves; many timing paths (`GLib.timeout_add_once`) and placeholder animation counters can race under rapid drag updates.
- **Study notes:** Focus on three flows: redisplay diffing, icon-size recalculation vs theme scale, and DND placeholder positioning/commit.

## `sources/desktop/gnome-shell/js/ui/dateMenu.js`
- **Purpose:** Full clock/calendar dropdown: today header, events, world clocks, weather, notification indicator, message list.
- **Important symbols/config:** `MAX_FORECASTS=5`; `TodayButton`, `EventsSection`, `WorldClocksSection`, `WeatherSection`, `DateMenuButton`; `FreezableBinLayout`.
- **Dependencies:** `Calendar`, `PanelMenu`, `WeatherClient`, `GnomeDesktop.WallClock`, `GWeather`, `Gio.Settings`, D-Bus proxy for GNOME Clocks integration.
- **Integration role:** Top panel date menu aggregator coordinating shell notifications, calendar backends, clocks/weather apps, and session-mode visibility.
- **Risks:** High signal/proxy complexity; event source and app availability can change dynamically; multiple async/UI update paths increase stale-state risk.
- **Study notes:** Start at `DateMenuButton._init()` composition, then `_sessionUpdated()`, then each section’s `_sync()` contract.

## `sources/desktop/gnome-shell/js/ui/dialog.js`
- **Purpose:** Reusable dialog primitives: modal content container, buttons with key bindings, message/list sections.
- **Important symbols/config:** `Dialog.addButton()` default key mapping (`Return/KP_Enter/ISO_Enter`), `MessageDialogContent` auto “lightweight” title style, `ListSection`, `ListSectionItem`.
- **Dependencies:** `St`, `Clutter`, `GObject` properties/signals, `Meta.LaterType`, `Pango`.
- **Integration role:** Foundation used by close/end-session/extension dialogs and other shell modal UIs.
- **Risks:** Key handling depends on matching press/release symbol; style update uses compositor later queue and needs destroy-time cleanup (implemented).
- **Study notes:** Useful to understand shell dialog behavior globally; inspect callers for lifecycle/ownership conventions.

## `sources/desktop/gnome-shell/js/ui/dnd.js`
- **Purpose:** Generic shell drag-and-drop engine with gesture start, drag actor management, hover/drop routing, cancel/revert animations.
- **Important symbols/config:** `DragMotionResult`, `DragDropResult`, `SCALE_ANIMATION_TIME`, `SNAP_BACK_ANIMATION_TIME`, `REVERT_ANIMATION_TIME`, `makeDraggable()`, global `dragMonitors`.
- **Dependencies:** `St.DndStartGesture`, `Main.pushModal/popModal`, `Shell.util_set_hidden_from_pick`, `Params`, GLib idles.
- **Integration role:** Shared DND substrate used by dash and other draggable shell widgets.
- **Risks:** Complex state machine with many destroy/cleanup branches; drop targets can throw (caught); async hover updates can observe rapidly changing target trees.
- **Study notes:** Map `_gestureRecognized()` → `_updateDragHover()` → `_dragActorDropped()` → `_dragComplete()` for correctness audits.

## `sources/desktop/gnome-shell/js/ui/endSessionDialog.js`
- **Purpose:** D-Bus-exposed logout/restart/shutdown dialog with countdown, inhibitor/app listing, other sessions, offline update options, battery safety warning.
- **Important symbols/config:** `DialogType`, `DialogContent` templates, `LOW_BATTERY_THRESHOLD=30`, `_roundSecondsToInterval()`, `OpenAsync()`, `_confirm()`.
- **Dependencies:** `ModalDialog`, `Dialog` components, `LoginManager`, `GnomeSession.Inhibitor`, `AccountsService`, `UPower`, software offline updates D-Bus proxy.
- **Integration role:** Session manager interaction surface for controlled end-session UX and policy enforcement.
- **Risks:** Many async dependencies (logind, gnome-software, inhibitor proxies); timer/alt-key capture cleanup must always happen on all close paths.
- **Study notes:** Read `OpenAsync()` as orchestrator: resolve update state → build lists/buttons → open dialog → start timer → emit D-Bus results.

## `sources/desktop/gnome-shell/js/ui/environment.js`
- **Purpose:** Early bootstrap and runtime patching layer for shell JS environment.
- **Important symbols/config:** global gettext bindings (`_`, `C_`, `ngettext`), promisification (`Gio._promisify`), animation wrappers (`ease/easeAsync`), signal tracker helpers, GLib spawn wrappers.
- **Dependencies:** Core GI modules (`Clutter`, `St`, `Shell`, `Gio`, `GLib`, etc.), `SignalTracker`, animation/error utilities.
- **Integration role:** Establishes global behavior used by nearly every JS module before regular shell imports.
- **Risks:** Extensive monkeypatching of prototypes/global APIs can create broad side effects and hard-to-debug regressions.
- **Study notes:** Treat as foundational contract; verify downstream code assumptions against these patches (especially `ease`, connectObject, and spawn semantics).

## `sources/desktop/gnome-shell/js/ui/extensionDownloader.js`
- **Purpose:** Install/uninstall/update GNOME Shell extensions via extensions.gnome.org, with user confirmation dialog and archive extraction.
- **Important symbols/config:** repository URLs, `installExtension()`, `downloadExtensionUpdate()`, `checkForUpdates()`, `extractExtensionArchive()`.
- **Dependencies:** `Soup` HTTP, `Gio.Subprocess` (`unzip`, `glib-compile-schemas`), `Main.extensionManager`, `ModalDialog`, `Dialog.MessageDialogContent`.
- **Integration role:** Network/update backend for extension lifecycle actions initiated by shell extension system.
- **Risks:** External command dependence (`unzip`, schema compiler); remote archive trust model is server-based; partial failures logged but may leave intermediate state.
- **Study notes:** Distinguish install path (interactive + invocation replies) vs background update path (best-effort logging).

## `sources/desktop/gnome-shell/js/ui/extensionSystem.js`
- **Purpose:** Central extension manager state machine: discovery, load/init/enable/disable/reload, settings sync, update notifications, stylesheet variant reload.
- **Important symbols/config:** settings keys (`enabled-extensions`, `disabled-extensions`, etc.), `ExtensionState` transitions, `_extensionOrder` rebasing logic, daily update timeout.
- **Dependencies:** `ExtensionDownloader`, `FileUtils`, `extensionUtils`, `Main.sessionMode`, `MessageTray`, `St.ThemeContext`.
- **Integration role:** Owns runtime extension policy and execution order for user/system extensions.
- **Risks:** Complex async sequencing between settings changes and session updates; disable/enable rebasing can amplify failures/conflicts across dependent extensions.
- **Study notes:** Track three axes: state transitions, persistent settings precedence, and update-install/reload flow after major version checks.

## `sources/desktop/gnome-shell/js/ui/focusCaretTracker.js`
- **Purpose:** ATSPI event bridge emitting shell-level `focus-changed` and `caret-moved` events.
- **Important symbols/config:** ATSPI event strings (`object:state-changed:*`, `object:text-caret-moved`), registration toggles, ATSPI timeout `(250,250)`.
- **Dependencies:** `Atspi`, local `Signals.EventEmitter`.
- **Integration role:** Accessibility support utility for modules needing global focus/caret tracking.
- **Risks:** ATSPI init may fail silently to callers except no-op behavior; listener lifecycle is manual (register/deregister discipline required).
- **Study notes:** Minimal but important for a11y integrations; inspect consumers for proper deregistration.

## `sources/desktop/gnome-shell/js/ui/grabHelper.js`
- **Purpose:** Stack-based keyboard/pointer grab manager with nested grabs and user-dismiss behavior.
- **Important symbols/config:** `grab()/ungrab()/grabAsync()`, `_grabStack`, escape-to-pop, click-outside-to-pop, `savedFocus` restoration.
- **Dependencies:** `Main.pushModal/popModal`, `Clutter.ClickGesture`, `Params`, `St` focus navigation.
- **Integration role:** Shared utility for popups/menus/modal surfaces that need consistent modal interaction semantics.
- **Risks:** Focus restoration depends on captured focus still valid; nested-grab interactions across unrelated actors can be subtle.
- **Study notes:** Validate callers’ `onUngrab` behavior since auto-dismiss can happen anytime by design.

## `sources/desktop/gnome-shell/js/ui/ibusCandidatePopup.js`
- **Purpose:** IBus candidate/preedit/aux popup UI, positioned at input cursor, with paging and keyboard suggestion bridge.
- **Important symbols/config:** `MAX_CANDIDATES_PER_PAGE=16`, `CandidateArea` signals, `setPanelService()` signal wiring, dummy cursor actor positioning.
- **Dependencies:** `IBus`, `BoxPointer`, `Main.keyboard`, `Mtk.Rectangle`, `St/Clutter`.
- **Integration role:** Input method frontend integrating IBus panel service with shell UI and on-screen keyboard suggestions.
- **Risks:** Heavy runtime signal wiring; coordinate conversion differs for protocol/stage and Wayland-relative cursor paths; depends on panel service signal availability.
- **Study notes:** Follow visibility arbitration (`_updateVisibility`) and cursor geometry updates to debug placement/overlay issues.

