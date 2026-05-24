# Research: sources/desktop/gnome-shell/js/misc/parentalControlsManager.js

Source group: `group-010235-45d299b5c347`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/js/misc/animationUtils.js`
- **Purpose:** Shared animation helpers for timing normalization, scroll-into-view behavior, and small “wiggle” affordance animations.
- **Important symbols/config:** `adjustAnimationTime()`, `ensureActorVisibleInScrollView()`, `wiggle()`; constants `SCROLL_TIME`, `WIGGLE_OFFSET`, `WIGGLE_DURATION`, `N_WIGGLES`; `params.animationRequired`.
- **Dependencies:** `St.Settings` (`enable_animations`, `slow_down_factor`), `Clutter` easing modes, local `Params.parse`, `logErrorUnlessCancelled`.
- **Integration role:** Centralized motion behavior so callers don’t duplicate GNOME animation-policy checks.
- **Risks:** `ensureActorVisibleInScrollView()` throws if actor ancestry doesn’t reach the scroll view; `wiggle()` silently no-ops when animations disabled; async ease chain can be interrupted/cancelled.
- **Study notes:** Good reference for “policy-aware” UI animation in Shell (respecting global animation settings).

### `sources/desktop/gnome-shell/js/misc/breakManager.js`
- **Purpose:** Full break-reminder subsystem: state machine (`BreakManager`) plus UX orchestration (`BreakDispatcher`, notifications, countdown OSD, brightness fade, lock-screen triggers).
- **Important symbols/config:** `BreakState`, `MIN_BREAK_LENGTH_SECONDS`, upcoming/overdue/countdown thresholds, supported types `eyesight`/`movement`; per-break GSettings (`interval-seconds`, `duration-seconds`, `delay-seconds`, notify/fade/lock flags).
- **Dependencies:** `Meta` idle monitor watches, `GLib` timers, `Gio.Settings`, `MessageTray`, `Main.layoutManager/uiGroup`, `SystemActions`, gettext pluralization.
- **Integration role:** Converts user break preferences + idle/active transitions into actionable shell events/signals (`break-due`, `break-finished`, `take-break`) and user-facing prompts/effects.
- **Risks:** Timer-heavy async state transitions can drift if clock/mock assumptions differ; many side effects depend on accurate `_previousState` bookkeeping; schema mismatch for unsupported break types intentionally guarded but still sensitive to settings definitions.
- **Study notes:** Key architectural split is state computation (`BreakManager`) vs effect dispatch (`BreakDispatcher`/notification source), which makes testing and future break types easier.

### `sources/desktop/gnome-shell/js/misc/brightnessManager.js`
- **Purpose:** Multi-monitor brightness control with per-monitor and global scaling, keybindings, dimming mode, and optional auto-brightness target bias.
- **Important symbols/config:** `BrightnessManager`, `BrightnessScale`, `MonitorBrightnessScale`; constants `SCALE_VALUE_N_STEPS`, `POWER_SCHEMA` idle dimming target, keybinding schema/actions.
- **Dependencies:** `Meta` keybinding registration, `Shell.ActionMode`, monitor/backlight APIs from backend logical monitors, OSD via `Main.osdWindowManager`.
- **Integration role:** Normalizes user/system brightness changes across heterogeneous backlight ranges and exposes signals `changed`/`user-update`.
- **Risks:** Uses first backlight as representative in some sync paths; `_inhibitUpdates` guard is crucial to avoid feedback loops; behavior depends on backlight granularity and active monitor set changes.
- **Study notes:** Global scale tracks max monitor value; per-monitor scale factors preserve relative differences after group/global updates.

### `sources/desktop/gnome-shell/js/misc/config.js.in`
- **Purpose:** Template for build-time generated JS constants (`config.js`) used across shell runtime.
- **Important symbols/config:** package/version, feature toggles (`HAVE_NETWORKMANAGER`, `HAVE_PORTAL_HELPER`), directories, `LIBMUTTER_API_VERSION`, app-folder defaults.
- **Dependencies:** Meson substitution tokens; `imports.package.checkSymbol` for Bluetooth capability probe.
- **Integration role:** Single source for compile-time/runtime feature gating and path/version wiring.
- **Risks:** Incorrect meson substitution or schema mismatch can break feature detection early at startup.
- **Study notes:** This file is not runtime-final; inspect generated `config.js` for actual values in a build.

### `sources/desktop/gnome-shell/js/misc/dateUtils.js`
- **Purpose:** Date/time formatting helpers with GNOME-specific locale, 12/24h preference, and relative timespan rendering.
- **Important symbols/config:** `_convertJSDateToGLibDateTime()`, `formatTimeSpan()`, `formatTime()`, `clearCachedLocalTimeZone()`; `clock-format` from `org.gnome.desktop.interface`.
- **Dependencies:** `GLib.DateTime/TimeZone`, `Gio.Settings`, gettext pluralization, `Shell.util_translate_time_string`, `System.clearDateCaches`.
- **Integration role:** Shared formatter utilities for UI labels/notifications that need human-readable relative or contextual time.
- **Risks:** Relative threshold math uses approximate month/year conversions; mixed JS `Date` and `GLib.DateTime` handling can be subtle.
- **Study notes:** `clearCachedLocalTimeZone()` exists specifically for timezone-change correctness in SpiderMonkey runtime.

### `sources/desktop/gnome-shell/js/misc/dbusErrors.js`
- **Purpose:** Defines and registers D-Bus error domains/enums for shell services.
- **Important symbols/config:** `registerErrorDomain()`, enum maps (`ModalDialogError`, `NotificationError`, `ExtensionError`, `ScreencastError`) and exported quarks.
- **Dependencies:** `GLib.quark_from_string`, `Gio.dbus_error_register_error`.
- **Integration role:** Standardizes stable D-Bus error names (`org.gnome.Shell.*.Error.*`, plus gtk prefix for notifications).
- **Risks:** Enum code changes can break external clients relying on numeric mappings/name strings.
- **Study notes:** `camelcase()`/`decamelcase()` generate canonical bus error identifiers from JS enum keys/domains.

### `sources/desktop/gnome-shell/js/misc/dbusUtils.js`
- **Purpose:** Loads D-Bus introspection XML from a bundled gresource, including sub-interface extraction.
- **Important symbols/config:** `_ensureIfaceResource()`, `loadInterfaceXML()`, `loadSubInterfaceXML()`, env override `GNOME_SHELL_DATADIR`.
- **Dependencies:** `Gio.Resource`, `Gio.File` URI reads, `Config.PKGDATADIR`.
- **Integration role:** Foundational helper used by many proxy wrappers throughout `misc/`.
- **Risks:** Missing/corrupt `gnome-shell-dbus-interfaces.gresource` causes runtime lookup failures; `loadSubInterfaceXML()` uses string slicing (brittle if XML shape changes unexpectedly).
- **Study notes:** Environment override is intentional for tests/tools outside normal install layout.

### `sources/desktop/gnome-shell/js/misc/dependencies.js`
- **Purpose:** Eagerly asserts GI dependencies and required versions at startup.
- **Important symbols/config:** Hard imports for required libraries; `gi.require` for mutter-family using `Config.LIBMUTTER_API_VERSION`; optional `GnomeBluetooth`, `NM/NMA4`, runtime `Malcontent`.
- **Dependencies:** `gi` module loader and build config feature flags.
- **Integration role:** Early fail-fast dependency verification and optional capability enabling.
- **Risks:** Version skew (especially mutter API version) is startup-critical; optional modules silently disable related features.
- **Study notes:** Compile-time optional vs runtime optional dependency handling is clearly separated.

### `sources/desktop/gnome-shell/js/misc/errorUtils.js`
- **Purpose:** Error formatting/logging utilities with stack/cause handling and cancellation-aware logging.
- **Important symbols/config:** `formatError()`, `logErrorUnlessCancelled()`, syntax-location formatting, recursive cause formatting with cycle guard.
- **Dependencies:** `Gio`/`GLib` error types, remote D-Bus error conversion helpers.
- **Integration role:** Shared diagnostic and noise-reduction utility (especially for cancelled async operations).
- **Risks:** `logErrorUnlessCancelled()` assumes `error.matches` exists on converted errors; malformed non-error throws still handled defensively in `formatError()`.
- **Study notes:** Good model for preserving remote D-Bus context while filtering expected cancellation paths.

### `sources/desktop/gnome-shell/js/misc/extensionUtils.js`
- **Purpose:** Common extension-system helpers: state/type enums, metadata validation/loading, and variant serialization.
- **Important symbols/config:** `ExtensionState`, `serializeExtension()`, `deserializeExtension()`, `loadExtensionMetadata()`, `SERIALIZED_PROPERTIES`.
- **Dependencies:** `GLib.Variant`, `Gio.File`, JSON metadata contract (`metadata.json`).
- **Integration role:** Bridges internal extension objects with D-Bus/app-facing representations.
- **Risks:** Serializer maps JS numbers to variant type `'d'` (double), which may differ from strict integer expectations; metadata validation is strict and throws.
- **Study notes:** Loader enforces directory name == UUID and mandatory properties, preventing many malformed extension cases early.

### `sources/desktop/gnome-shell/js/misc/fileUtils.js`
- **Purpose:** Generic filesystem helpers and re-export of interface XML loader.
- **Important symbols/config:** `collectFromDatadirs()`, `recursivelyDeleteDir()`, `recursivelyMoveDir()`.
- **Dependencies:** `GLib` data dir APIs, `Gio.File` enumeration/move/delete.
- **Integration role:** Used by modules needing directory discovery and recursive file operations.
- **Risks:** Recursive delete/move have no explicit rollback; symlinks treated as files (deleted/moved directly), which is intentional but should be understood.
- **Study notes:** `collectFromDatadirs()` yields generator of `{file, info}` across system/user data dirs.

### `sources/desktop/gnome-shell/js/misc/gnomeSession.js`
- **Purpose:** Lightweight D-Bus proxy constructors and enums for GNOME SessionManager interfaces.
- **Important symbols/config:** `Presence()`, `Inhibitor()`, `SessionManager()`, `PresenceStatus`, `InhibitFlags`, `ActionAvailability`.
- **Dependencies:** `Gio.DBusProxy.makeProxyWrapper`, interface XML from `fileUtils`.
- **Integration role:** Shared session/logind-style action availability/inhibition primitives for shell features.
- **Risks:** Thin wrappers defer most errors to callers; incomplete interface usage is intentional (“only methods we use”).
- **Study notes:** Keeps D-Bus object path/service constants centralized and consistent.

### `sources/desktop/gnome-shell/js/misc/history.js`
- **Purpose:** Command/input history manager with optional GSettings persistence and Up/Down key navigation.
- **Important symbols/config:** `HistoryManager`, `DEFAULT_LIMIT`, `addItem()`, `lastItem()`, `_historyIndex`, optional `gsettingsKey` and `entry`.
- **Dependencies:** local `Signals.EventEmitter`, `Params.parse`, `Clutter` key symbols, `global.settings`.
- **Integration role:** Reusable typed-history behavior for shell text entries.
- **Risks:** In-memory + settings change race is possible if multiple writers share same key; dedup logic keeps newest entry only.
- **Study notes:** Emits `'changed'` with current item and can directly drive attached entry widget text.

### `sources/desktop/gnome-shell/js/misc/ibusManager.js`
- **Purpose:** Shell-side IBus daemon/session manager: engine inventory, panel service bridge, property updates, engine switching, preload, OSK completion mode.
- **Important symbols/config:** singleton `getIBusManager()`, version checks, fallback engine `xkb:us::eng`, typing booster integration, activation timeout and preload delay constants.
- **Dependencies:** `IBus` bus/panel APIs, `Shell.util_systemd_unit_exists`, async promisified methods, candidate popup UI, `logErrorUnlessCancelled`.
- **Integration role:** Central input-engine backend for keyboard/input-source UI and IME property plumbing.
- **Risks:** Service lifecycle complexity (systemd vs spawned daemon); readiness depends on both engine list and panel service; engine-switch fallback logic is safety-critical.
- **Study notes:** Good example of robust async reconnection flow with `_clear()` reset and cancellable teardown.

### `sources/desktop/gnome-shell/js/misc/inputMethod.js`
- **Purpose:** `Clutter.InputMethod` implementation backed by IBus input context, handling preedit, surrounding text, content hints/purpose, key filtering/forwarding.
- **Important symbols/config:** `InputMethod` class, `HIDE_PANEL_TIME`, `vfunc_*` overrides, `HAVE_REQUIRE_SURROUNDING_TEXT`.
- **Dependencies:** `IBus` async APIs, `Clutter` IM APIs/events, `Main.keyboard` visibility, input source manager from `Keyboard` UI module.
- **Integration role:** Core IME bridge between shell/mutter text input pipeline and IBus engines.
- **Risks:** Async key processing callback must ignore stale contexts; surrounding-text capability toggling order matters (`set_capabilities` before `set_surrounding_text`).
- **Study notes:** Handles compatibility with older mutter/IBus behavior (delete-surrounding fallback, optional signal presence).

### `sources/desktop/gnome-shell/js/misc/introspect.js`
- **Purpose:** Exposes shell introspection D-Bus service (`org.gnome.Shell.Introspect`) for running apps/windows plus properties (animations enabled, screen size).
- **Important symbols/config:** allowlist checker (`DBusSenderChecker`), API version `INTROSPECT_DBUS_API_VERSION = 3`, methods `GetRunningApplicationsAsync`, `GetWindowsAsync`.
- **Dependencies:** `Shell.AppSystem`, `Shell.WindowTracker`, `Meta.WindowType`, `St.Settings`, D-Bus exported object wrapper.
- **Integration role:** Controlled external introspection endpoint for trusted portal backends.
- **Risks:** Privacy/security relies on sender allowlist enforcement; eligibility filtering excludes certain window classes by design.
- **Study notes:** Emits change signals/properties on app focus/state, window tracking changes, animation setting changes, monitor changes.

### `sources/desktop/gnome-shell/js/misc/jsParse.js`
- **Purpose:** JS expression parsing/autocomplete helpers with safety heuristics to avoid unsafe evaluation.
- **Important symbols/config:** `getCompletions()`, `getPropertyNamesFromExpression()`, brace/quote/regex matching helpers, `isUnsafeExpression()`, `getDeclaredConstants()`.
- **Dependencies:** dynamic evaluation via `AsyncFunction`, regex/string parsing only (no AST parser).
- **Integration role:** Supports shell developer console/completion workflows.
- **Risks:** Safety detection is heuristic, not a full parser; malicious/complex expressions may bypass intended assumptions or fail unexpectedly.
- **Study notes:** Prototype-chain property collection (`getAllProps`) plus valid identifier filtering enables dot-notation completion.

### `sources/desktop/gnome-shell/js/misc/keyboardManager.js`
- **Purpose:** Keyboard layout/keymap orchestration across user layouts, locale fallback layout, and backend keymap application.
- **Important symbols/config:** singleton `getKeyboardManager()`, `MAX_LAYOUTS_PER_GROUP = 4`, locale defaults, `_buildGroupStrings()`, `apply()/reapply()`.
- **Dependencies:** `GnomeDesktop.XkbInfo`, `Meta.KeymapDescription`, backend keymap async APIs/signals.
- **Integration role:** Converts configured layouts/options/model into mutter keymap descriptions while preserving toolkit mnemonic compatibility.
- **Risks:** Group packing intentionally leaves one slot for locale layout; external keymap changes (`isExternal()`) can force recreation and may surprise callers.
- **Study notes:** Handles X11 protocol layout group constraints even in Wayland sessions for compatibility.

### `sources/desktop/gnome-shell/js/misc/loginManager.js`
- **Purpose:** Abstraction over login/session management with systemd implementation and dummy fallback.
- **Important symbols/config:** `canLock()`, GDM registration helpers, singleton `getLoginManager()`, `LoginManagerSystemd` methods (`getCurrentSessionProxy`, inhibit, reboot menu support).
- **Dependencies:** logind D-Bus interfaces, `GioUnix.InputStream` for inhibitor fd, GDM D-Bus methods, shell uid helpers.
- **Integration role:** Provides session/sleep/inhibit/session-list primitives to shell components without hardcoding backend details.
- **Risks:** Non-systemd fallback returns unresolved promises for some methods by design; callers must tolerate that model.
- **Study notes:** `preparingForSleep` tracks paired `PrepareForSleep` transitions; XDG session fallback logic handles nonstandard launch contexts.

### `sources/desktop/gnome-shell/js/misc/meson.build`
- **Purpose:** Build rules generating `config.js` from `config.js.in` via Meson configuration data.
- **Important symbols/config:** sets package/version/gettext/mutter API flags and feature toggles; runs `generate_app_list` for utility/system folder app lists.
- **Dependencies:** Meson `configuration_data()`, `configure_file()`, helper script command execution.
- **Integration role:** Compile-time bridge from build environment/options into runtime JS constants.
- **Risks:** Failures in `generate_app_list` or wrong build options propagate into runtime behavior.
- **Study notes:** This is the authoritative source of `@...@` substitution values used by config template.

### `sources/desktop/gnome-shell/js/misc/modemManager.js`
- **Purpose:** Modem status abstraction for old ModemManager API and ModemManager1 API, exposing operator name and signal quality.
- **Important symbols/config:** provider DB lookup helpers (`_findProviderForMccMnc`, `_findProviderForSid`), abstract `ModemBase`, concrete `ModemGsm`, `ModemCdma`, `BroadbandModem`.
- **Dependencies:** D-Bus proxies from interface XML, `NMA4.MobileProvidersDatabase`, `NM.DeviceModemCapabilities`.
- **Integration role:** Normalizes modem info for network UI regardless of MM generation and radio family (3GPP/CDMA).
- **Risks:** Operator-name heuristics may misclassify edge-case strings; mixed API generations increase maintenance burden.
- **Study notes:** Newer `BroadbandModem` listens to `g-properties-changed` and merges 3GPP/CDMA names.

### `sources/desktop/gnome-shell/js/misc/objectManager.js`
- **Purpose:** Generic client-side D-Bus ObjectManager helper that tracks per-object interface proxies and emits add/remove events.
- **Important symbols/config:** constructor params (`connection`, `name`, `objectPath`, `knownInterfaces`, `onLoaded`), signals `object-added/removed`, `interface-added/removed`.
- **Dependencies:** `Gio.DBusProxy`, explicit `org.freedesktop.DBus.ObjectManager` introspection XML, local `Params`, `Signals`.
- **Integration role:** Shared infrastructure for modules like smartcard manager to monitor dynamic D-Bus object trees.
- **Risks:** Partial load/add failures are logged and skipped, which may leave incomplete object views; name-owner vanish clears all tracked proxies.
- **Study notes:** Uses `GetManagedObjectsAsync()` + signal updates; interface XML registration determines which proxies get instantiated.

### `sources/desktop/gnome-shell/js/misc/params.js`
- **Purpose:** Minimal parameter merge/validation helper.
- **Important symbols/config:** `parse(params, defaults, allowExtras)`.
- **Dependencies:** none beyond JS object spread/iteration.
- **Integration role:** Common utility across modules for options defaults and strict unknown-parameter rejection.
- **Risks:** Throws on unknown keys unless `allowExtras` is true; callers must intentionally choose strictness.
- **Study notes:** Frequently used to keep callsites concise and argument contracts explicit.

### `sources/desktop/gnome-shell/js/misc/parentalControlsManager.js`
- **Purpose:** Cached manager for parental controls via Malcontent (app filtering and session limits), with runtime change handling.
- **Important symbols/config:** feature gates `HAVE_MALCONTENT`, `HAVE_MALCONTENT_0_14`; singleton `getDefault()`; signals `app-filter-changed`, `session-limits-changed`; property `any-parental-controls-enabled`.
- **Dependencies:** optional `Malcontent` GI, system bus, `Shell.util_get_uid`, async promisified manager methods.
- **Integration role:** Central policy query point for whether apps should be shown and whether restrictions are active.
- **Risks:** If not initialized yet, `shouldShowApp()` intentionally hides apps (conservative fail-closed); runtime disable/error paths can keep stale cached state.
- **Study notes:** Distinguishes compile/runtime availability from per-user enabled status.

### `sources/desktop/gnome-shell/js/misc/permissionStore.js`
- **Purpose:** Thin constructor wrapper for xdg-desktop-portal PermissionStore D-Bus proxy.
- **Important symbols/config:** `PermissionStore()` bound to bus name/path/interface constants.
- **Dependencies:** interface XML from `fileUtils`, `Gio.DBusProxy.makeProxyWrapper`.
- **Integration role:** Reusable access point for portal permission data operations elsewhere in shell.
- **Risks:** Pure wrapper; errors and method semantics are entirely delegated to callers/remote service.
- **Study notes:** Minimal module mainly for consistent wiring and shared XML loading.

### `sources/desktop/gnome-shell/js/misc/signalTracker.js`
- **Purpose:** Lifecycle-aware signal connection tracking and bulk disconnection utilities (`connectObject`/`disconnectObject` behavior).
- **Important symbols/config:** `TransientSignalHolder`, `SignalManager` singleton, per-owner `SignalTracker`, `registerDestroyableType()`.
- **Dependencies:** `GObject` signal APIs, global shutdown hook.
- **Integration role:** Underpins safer signal management across shell code to avoid leaks and stale callbacks.
- **Risks:** Custom/non-GObject emitters rely on prototype `connect`/`disconnect` semantics matching expectations; incorrect tracked object usage can disconnect owner handlers unexpectedly.
- **Study notes:** Supports optional `GObject.ConnectFlags.AFTER` but rejects `SWAPPED`; auto-untracks destroyable tracked objects.

### `sources/desktop/gnome-shell/js/misc/signals.js`
- **Purpose:** Small event-emitter base integrating legacy `imports.signals` with object-tracked connect/disconnect helpers.
- **Important symbols/config:** `EventEmitter` class methods (`connectObject`, `disconnectObject`, aliases with snake_case).
- **Dependencies:** local `signalTracker.js`, `imports.signals.addSignalMethods`.
- **Integration role:** Base class used widely in `misc/` for uniform signal API and tracked disconnection support.
- **Risks:** Relies on legacy signals mixin behavior; mixing with GObject signals requires understanding differences.
- **Study notes:** Central convenience layer rather than complex logic.

### `sources/desktop/gnome-shell/js/misc/smartcardManager.js`
- **Purpose:** Tracks smartcard token insertion/removal state via gnome-settings-daemon smartcard ObjectManager interface.
- **Important symbols/config:** singleton `getSmartcardManager()`, token interface XML, `_insertedTokens`, `_loginToken`, signals `smartcard-inserted`/`smartcard-removed`.
- **Dependencies:** `ObjectManager.ObjectManager`, session D-Bus, token proxy property change monitoring.
- **Integration role:** Provides shell-level smartcard presence status (including login token detection) for auth/session behaviors.
- **Risks:** Depends on g-s-d service/object stability; `_loginToken` state is updated from properties and can lag on abrupt service changes.
- **Study notes:** Emits synthetic insertion events for already-inserted tokens at startup.

### `sources/desktop/gnome-shell/js/misc/systemActions.js`
- **Purpose:** Central registry and executor for system actions (power, reboot, suspend, lock, logout, switch user, orientation lock, screenshot UI), including availability logic and search matching.
- **Important symbols/config:** action IDs, lockdown/login/screensaver settings keys, GObject readable properties (`can-*`), `forceUpdate()`, `activateAction()`.
- **Dependencies:** `GnomeSession` D-Bus action availability, `LoginManager.canLock()`, `AccountsService` user state, `Gdm`, `Main.sessionMode/overview/screenShield`, screenshot UI module.
- **Integration role:** One source of truth for whether actions should be visible/usable and for invoking them safely.
- **Risks:** Availability depends on async policy checks + multiple settings/session modes; stale state possible until `forceUpdate()`/callbacks run; action activation throws when unavailable (callers must guard).
- **Study notes:** Search integration tokenizes localized keywords and matches prefix-wise across terms; orientation action dynamically changes label/icon by lock state.

