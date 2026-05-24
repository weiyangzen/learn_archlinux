# Research: sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.ModemManager.Modem.Gsm.Network.xml

Source group: `group-010206-7b750df536fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-shell/data/dbus-interfaces/meson.build`
- Purpose: Declares which GNOME Shell D-Bus XML introspection files are installed.
- Important symbols/configuration: `dbus_interfaces` array (9 GNOME Shell-facing XMLs), `install_data(..., install_dir: ifacedir)`.
- Dependencies: Meson build system; `ifacedir` from higher-level build config.
- Integration role: Packaging/distribution glue so runtime/components can access interface specs.
- Risks: List drift (new XML files not added here) causes missing installed interface descriptors.
- Study notes: Cross-check this list against actual `data/dbus-interfaces/*.xml` usage and install layout.

### `sources/desktop/gnome-shell/data/dbus-interfaces/net.hadess.SwitcherooControl.xml`
- Purpose: Introspection contract for dual-GPU detection/selection metadata.
- Important symbols/configuration: `HasDualGpu` (obsolete), `NumGPUs`, `GPUs` (`aa{sv}` with keys like `Name`, `Environment`, `Default`, `Discrete`).
- Dependencies: `switcheroo-control` daemon on object path `/net/hadess/SwitcherooControl`.
- Integration role: Lets Shell decide whether to expose “Launch on discrete GPU” style UX.
- Risks: Consumer assumptions about `HasDualGpu`; fragile parsing of `Environment` string-pair arrays.
- Study notes: Prefer `NumGPUs`/`GPUs`; validate unknown/zero-GPU behavior.

### `sources/desktop/gnome-shell/data/dbus-interfaces/net.reactivated.Fprint.Device.xml`
- Purpose: Fingerprint device operations (enroll, verify, claim/release).
- Important symbols/configuration: Methods `Claim`, `VerifyStart/Stop`, `EnrollStart/Stop`, `List/DeleteEnrolledFingers`; signals `VerifyStatus`, `EnrollStatus`; properties `name`, `num-enroll-stages`, `scan-type`.
- Dependencies: `fprintd` (`net.reactivated.Fprint` service).
- Integration role: Shell/auth UI can drive fingerprint flows and status updates.
- Risks: Session ownership (`Claim`/`Release`) and signal sequencing; ambiguous old/new delete methods.
- Study notes: Confirm lifecycle expectations and error handling around concurrent clients.

### `sources/desktop/gnome-shell/data/dbus-interfaces/net.reactivated.Fprint.Manager.xml`
- Purpose: Enumerate available fingerprint devices.
- Important symbols/configuration: `GetDevices` (`ao`), `GetDefaultDevice` (`o`).
- Dependencies: `fprintd` manager interface.
- Integration role: Entry point before binding to per-device API.
- Risks: Empty device set; default-device assumptions.
- Study notes: Verify Shell fallback when no default device exists.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.Gtk.MountOperationHandler.xml`
- Purpose: Dialog broker interface for mount/auth questions.
- Important symbols/configuration: Methods `AskPassword`, `AskQuestion`, `ShowProcesses`, `Close`; outputs `response` + `response_details` (`a{sv}`).
- Dependencies: GTK/GVfs mount operation flows.
- Integration role: Shell/desktop UI can render mount prompts outside app process.
- Risks: `flags`/choice semantics mismatch; security sensitivity of password handling details.
- Study notes: Map enum/flag values from GTK headers when implementing consumers.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.Application.xml`
- Purpose: Minimal app activation/actions interface.
- Important symbols/configuration: `ActivateAction(s,av,a{sv})`, `Activate(a{sv})`.
- Dependencies: `GApplication`-style D-Bus activation.
- Integration role: Shell can trigger app launch/action invocation.
- Risks: Variant payload schema is app-defined; weak compile-time guarantees.
- Study notes: Track how Shell populates platform-data dictionary.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.DBus.xml`
- Purpose: Core bus daemon interface subset used by Shell.
- Important symbols/configuration: `ListNames`, `GetConnectionUnixProcessID`, signal `NameOwnerChanged`.
- Dependencies: D-Bus daemon itself.
- Integration role: Service discovery, ownership tracking, PID resolution.
- Risks: Race windows around owner changes; PID-based trust assumptions.
- Study notes: Ensure signal subscriptions happen before state-dependent calls.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.GeoClue2.Agent.xml`
- Purpose: Authorization callback API for geolocation requests.
- Important symbols/configuration: `MaxAccuracyLevel` property, `AuthorizeApp(desktop_id, req_accuracy_level)`.
- Dependencies: GeoClue2 manager/agent registration.
- Integration role: Shell can act as policy UI/decision point for location permission.
- Risks: Accuracy-level interpretation drift; privacy impact of permissive defaults.
- Study notes: Confirm expected desktop ID normalization and denial behavior.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.GeoClue2.Manager.xml`
- Purpose: GeoClue manager state and agent registration.
- Important symbols/configuration: `InUse`, `AvailableAccuracyLevel`, `AddAgent(id)`.
- Dependencies: `geoclue` daemon.
- Integration role: Shell registers its agent and monitors location subsystem status.
- Risks: Missing agent registration leads to request failures/prompt gaps.
- Study notes: Check startup ordering between Shell and geoclue service.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.MalcontentTimer1.Child.xml`
- Purpose: Child-account screen-time/app-usage tracking and extension requests.
- Important symbols/configuration: `RecordUsage(a(ttss))`, `GetEstimatedTimes(record_type)`, `RequestExtension(...) -> cookie`; signals `EstimatedTimesChanged`, `ExtensionResponse`.
- Dependencies: Malcontent timer daemon and parent approval agent.
- Integration role: Shell-side trusted component reports usage and renders break/limit UX.
- Risks: Strict record validation, async request-response model, privacy boundaries (stateless signal design).
- Study notes: Pay attention to record type/identifier validity and pre-subscribe-to-signal requirement.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.ModemManager.Modem.Cdma.xml`
- Purpose: Legacy ModemManager CDMA status interface.
- Important symbols/configuration: `GetSignalQuality`, `GetServingSystem`, `SignalQuality` signal.
- Dependencies: Older ModemManager API.
- Integration role: Backward-compatible mobile network indicators.
- Risks: Coexistence with ModemManager1 APIs; tuple parsing correctness.
- Study notes: Identify fallback precedence between legacy and MM1 interfaces.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.ModemManager.Modem.Gsm.Network.xml`
- Purpose: Legacy GSM network registration/signal API.
- Important symbols/configuration: `GetRegistrationInfo`, `GetSignalQuality`, `AccessTechnology`; signals `SignalQuality`, `RegistrationInfo`.
- Dependencies: Older ModemManager GSM interface.
- Integration role: Telephony/network status integration for older stacks.
- Risks: Deprecated API behavior divergence vs MM1.
- Study notes: Check whether this remains active or just compatibility scaffolding.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.ModemManager1.Modem.Modem3gpp.xml`
- Purpose: MM1 3GPP operator metadata.
- Important symbols/configuration: `OperatorCode`, `OperatorName`.
- Dependencies: ModemManager1 modern interface set.
- Integration role: User-visible carrier labeling.
- Risks: Missing/empty operator fields on transient registration.
- Study notes: Confirm update trigger path (property-changed monitoring).

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.ModemManager1.Modem.ModemCdma.xml`
- Purpose: MM1 CDMA system identification.
- Important symbols/configuration: `Sid` (system ID).
- Dependencies: ModemManager1.
- Integration role: Minimal CDMA status enrichment.
- Risks: Limited data may be insufficient for UI decisions alone.
- Study notes: Combine with base modem properties when deriving display state.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.ModemManager1.Modem.xml`
- Purpose: MM1 modem-level signal quality exposure.
- Important symbols/configuration: `SignalQuality` type `(ub)` (value + recentness flag).
- Dependencies: ModemManager1 core modem object.
- Integration role: Primary signal indicator in shell/network UI.
- Risks: Misreading tuple second boolean leads to stale-quality display.
- Study notes: Verify semantics of freshness flag before UI mapping.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.Notifications.xml`
- Purpose: Freedesktop notification server contract.
- Important symbols/configuration: `Notify`, `CloseNotification`, `GetCapabilities`, `GetServerInformation`; signals `NotificationClosed`, `ActionInvoked`, `ActivationToken`.
- Dependencies: Notification clients and Shell notification daemon role.
- Integration role: Core app-to-shell notification transport.
- Risks: Action routing correctness; ID lifecycle; capability mismatches.
- Study notes: Confirm ActivationToken handling path for focus/startup integration.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.UPower.Device.xml`
- Purpose: Per-device power/battery status.
- Important symbols/configuration: `Type`, `State`, `Percentage`, `TimeToEmpty/Full`, `IsPresent`, `IconName`, `ChargeThresholdEnabled`.
- Dependencies: UPower daemon device objects.
- Integration role: Battery and power UI data source.
- Risks: Incomplete values on hardware quirks; signed 64-bit time interpretation.
- Study notes: Map enum values to Shell indicators and fallback icons.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.UPower.PowerProfiles.xml`
- Purpose: Power profile control/monitoring API.
- Important symbols/configuration: `HoldProfile/ReleaseProfile`, `ProfileReleased`; properties `ActiveProfile`, `Profiles`, `PerformanceDegraded`, `Actions`, `ActiveProfileHolds`, `Version`.
- Dependencies: `power-profiles-daemon`.
- Integration role: Shell power mode chooser and automatic policy integration.
- Risks: Hold cookie lifecycle; deprecated `PerformanceInhibited`; conflict resolution rules (`power-saver` precedence).
- Study notes: Validate signal scoping guarantees and profile list ordering assumptions.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.UPower.xml`
- Purpose: Global UPower state subset.
- Important symbols/configuration: `OnBattery` boolean.
- Dependencies: UPower root object.
- Integration role: Quick power-source state for session behavior decisions.
- Risks: Over-reliance without per-device context.
- Study notes: Track with profile/brightness policies to avoid contradictory UI.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.background.Monitor.xml`
- Purpose: Reports apps considered “running in background.”
- Important symbols/configuration: `BackgroundApps` (`aa{sv}` with keys like `app_id`, `instance`, optional `message`), `version`.
- Dependencies: `org.freedesktop.background` monitoring service.
- Integration role: Shell can surface background-activity indicators/controls.
- Risks: Optional keys and schema evolution; Flatpak instance assumptions.
- Study notes: Gate parsing by `version` and tolerate unknown keys.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.bolt1.Device.xml`
- Purpose: Thunderbolt device metadata/authorization state.
- Important symbols/configuration: Properties like `Uid`, `Status`, `Policy`, `Stored`, time fields (`ConnectTime`, etc.).
- Dependencies: `boltd` daemon.
- Integration role: Security/device trust UI in shell settings flows.
- Risks: Time fields and status strings are policy-critical; stale cache can mislead users.
- Study notes: Correlate device status with manager `AuthMode` and signal updates.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.bolt1.Manager.xml`
- Purpose: Thunderbolt manager controls and device-add notifications.
- Important symbols/configuration: `Probing`, `AuthMode` (readwrite), `EnrollDevice(uid, policy, flags)`, `DeviceAdded` signal.
- Dependencies: `boltd`.
- Integration role: Shell/admin UI can approve/enroll newly attached devices.
- Risks: Authorization mode mutation has security impact.
- Study notes: Confirm allowed `policy`/`flags` values and privilege boundaries.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.impl.portal.Access.xml`
- Purpose: Backend API for xdg-desktop-portal access dialogs.
- Important symbols/configuration: `AccessDialog(handle, app_id, parent_window, title/subtitle/body, options) -> response/results`.
- Dependencies: Portal backend implementation.
- Integration role: Shell acts as UI backend for sandboxed-app permission prompts.
- Risks: Trust of `app_id`/parent handle; options schema variability.
- Study notes: Audit response codes and result keys used by callers.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.impl.portal.PermissionStore.xml`
- Purpose: Permission persistence backend API for portals.
- Important symbols/configuration: `Lookup`, `Set`, `SetPermission`; `Changed` signal with table/id/deleted/data/permissions.
- Dependencies: Portal permission store service.
- Integration role: Shell/portal backend reads and updates app permission grants.
- Risks: Concurrent updates and signal ordering; variant `data` schema ambiguity.
- Study notes: Verify table naming conventions and create-vs-update behavior.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.impl.portal.Request.xml`
- Purpose: Generic long-running portal request object control.
- Important symbols/configuration: single `Close` method.
- Dependencies: Portal request object lifecycle.
- Integration role: Allows cancellation/cleanup of in-progress portal prompts.
- Risks: Missing close handling may leak UI state/resources.
- Study notes: Trace how Shell maps request object paths to dialogs.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.login1.Manager.xml`
- Purpose: Session/system power management via systemd-logind.
- Important symbols/configuration: `Inhibit(...) -> fd`, `GetSession`, `GetUser`, `ListSessions`, reboot-to-bootloader methods, `PrepareForSleep` signal.
- Dependencies: `systemd-logind`.
- Integration role: Shell power actions, inhibitors, sleep preparation handling.
- Risks: FD inhibitor leak; privilege/authorization failures; sleep race handling.
- Study notes: Confirm inhibitor mode strings and cleanup on Shell crash/exit.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.login1.Session.xml`
- Purpose: Per-session lock/state interface.
- Important symbols/configuration: signals `Lock`/`Unlock`; properties `Active`, `Remote`, `State`, etc.; method `SetLockedHint`.
- Dependencies: logind session objects.
- Integration role: Sync Shell lock UI and session metadata.
- Risks: Lock hint misuse vs actual lock state; remote session edge cases.
- Study notes: Compare `State` transitions with Shell lockscreen workflow.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.login1.User.xml`
- Purpose: User-centric session/activity data from logind.
- Important symbols/configuration: `Display`, `IdleHint`, `Sessions`, `State`.
- Dependencies: logind user objects.
- Integration role: Multi-session/user switching and idle logic.
- Risks: Multiple sessions per user complicate single-state assumptions.
- Study notes: Evaluate which session Shell treats as primary for indicators.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.realmd.Provider.xml`
- Purpose: Realm discovery provider interface.
- Important symbols/configuration: `Name`, `Version`, `Realms`; `Discover(string, options) -> relevance, realm`.
- Dependencies: `realmd` providers.
- Integration role: Enterprise/domain join discovery in desktop flows.
- Risks: Multiple returned realms and relevance ranking ambiguity.
- Study notes: Check option keys and discovery timeout/error behavior.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.realmd.Realm.xml`
- Purpose: Realm configuration and login policy management.
- Important symbols/configuration: properties `Configured`, `Details`, `LoginPolicy`, `PermittedLogins`; methods `ChangeLoginPolicy`, `Deconfigure`.
- Dependencies: `realmd` realm objects.
- Integration role: Shell/settings UI for domain account access policy.
- Risks: Policy mutation side effects; unsupported interface subsets.
- Study notes: Validate `SupportedInterfaces` before invoking optional behavior.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.freedesktop.realmd.Service.xml`
- Purpose: Service-level control/diagnostics for realm operations.
- Important symbols/configuration: `Cancel(operation)`, `Release`, `SetLocale`; `Diagnostics(data, operation)` signal.
- Dependencies: `realmd` service.
- Integration role: Operation cancellation and localized diagnostics in UI.
- Risks: Operation ID tracking errors could cancel wrong task.
- Study notes: Capture diagnostics stream for user-facing troubleshooting.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Mutter.ScreenCast.xml`
- Purpose: Mutter private screencast/session/stream API (low-level, unstable).
- Important symbols/configuration: `CreateSession`, session methods `Start/Stop/Record*`, stream signal `PipeWireStreamAdded(node_id)`, property `Version`, stream `Parameters`.
- Dependencies: Mutter compositor and PipeWire.
- Integration role: Backend used by shell/portal screencast and remote desktop features.
- Risks: Explicitly private/no compatibility guarantees; version-gated properties (`cursor-mode`, `is-recording`).
- Study notes: Always gate features by `Version`; handle async stream creation robustly.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.ScreenSaver.xml`
- Purpose: Screen lock/activity interface.
- Important symbols/configuration: `Lock`, `GetActive`, `SetActive`, `GetActiveTime`; signals `ActiveChanged`, `WakeUpScreen`.
- Dependencies: GNOME screensaver/session components.
- Integration role: External components can trigger/query lock state.
- Risks: `SetActive` semantics can be abused if access control is weak.
- Study notes: Verify policy on who may invoke lock/unlock-affecting calls.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.SessionManager.EndSessionDialog.xml`
- Purpose: Session manager end-session confirmation dialog control.
- Important symbols/configuration: `Open(type, timeout?, inhibitors?, clients?)`, `Close`; signals for confirmed logout/reboot/shutdown/cancel/closed.
- Dependencies: GNOME Session Manager.
- Integration role: Shell/SM coordinate shutdown flow and user confirmation.
- Risks: Signal race when dialog closes quickly; unclear argument semantics without enum docs.
- Study notes: Locate caller-side enum/constants for the three `u` arguments.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.SessionManager.Inhibitor.xml`
- Purpose: Read details about a session inhibitor entry.
- Important symbols/configuration: `GetAppId`, `GetFlags`, `GetReason`.
- Dependencies: GNOME Session Manager inhibitor objects.
- Integration role: Shell can present why logout/suspend is blocked.
- Risks: Flag decoding mismatch.
- Study notes: Map flags to user-readable reasons in UI code.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.SessionManager.Presence.xml`
- Purpose: Presence/availability status interface.
- Important symbols/configuration: `SetStatus`, `status` property, `StatusChanged` signal.
- Dependencies: GNOME Session Manager presence service.
- Integration role: Legacy presence sync for session components.
- Risks: Numeric status enum not self-describing in XML.
- Study notes: Find enum definitions in session manager headers/code.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.SessionManager.xml`
- Purpose: High-level session control (logout/reboot/shutdown/suspend/inhibitors).
- Important symbols/configuration: methods `Logout`, `Shutdown`, `Reboot`, `Suspend`, `Can*`, `IsInhibited`; property `SessionIsActive`; inhibitor add/remove signals.
- Dependencies: GNOME Session Manager daemon.
- Integration role: Main shell entry points for user power/session actions.
- Risks: Permission policy differences across environments; inhibitor-state races.
- Study notes: Compare this API with logind capabilities to avoid contradictory UX.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.SettingsDaemon.Color.xml`
- Purpose: Night Light/color management state.
- Important symbols/configuration: `DisabledUntilTomorrow` (rw), `NightLightActive` (ro).
- Dependencies: `gnome-settings-daemon` color plugin.
- Integration role: Shell quick settings toggle/state display.
- Risks: Temporary-disable semantics can be misrepresented across day boundaries.
- Study notes: Track timezone/day rollover behavior for “until tomorrow”.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.SettingsDaemon.Power.Keyboard.xml`
- Purpose: Keyboard backlight brightness control.
- Important symbols/configuration: `Brightness` (rw), `Steps` (ro).
- Dependencies: `gnome-settings-daemon` power plugin.
- Integration role: Shell OSD/shortcut handling for keyboard backlight.
- Risks: Hardware with non-linear or missing step support.
- Study notes: Clamp brightness writes based on `Steps`.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.SettingsDaemon.Rfkill.xml`
- Purpose: Airplane mode and Bluetooth rfkill state/control.
- Important symbols/configuration: `AirplaneMode`, hardware flags, Bluetooth-specific mode/support properties.
- Dependencies: `gnome-settings-daemon` rfkill plugin and kernel rfkill stack.
- Integration role: Shell airplane-mode toggle logic and visibility.
- Risks: Hardware and software mode desync; writable `BluetoothHardwareAirplaneMode` is surprising and needs validation.
- Study notes: Confirm property mutability expectations against daemon implementation.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.AudioDeviceSelection.xml`
- Purpose: Shell dialog for selecting audio device category.
- Important symbols/configuration: `Open(devices)`, `Close`, signal `DeviceSelected(device)`.
- Dependencies: GNOME Shell internal service.
- Integration role: Supports hotplug headset/mic routing prompts.
- Risks: Device token string contract not documented here.
- Study notes: Identify allowed `devices` values in caller code.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.Brightness.xml`
- Purpose: Shell-facing brightness coordination API.
- Important symbols/configuration: methods `SetDimming`, `SetAutoBrightnessTarget`; property `HasBrightnessControl`; signal `BrightnessChanged`.
- Dependencies: GNOME Shell brightness subsystem and power management components.
- Integration role: Cross-component synchronization of dimming and auto-brightness targets.
- Risks: Target value range assumptions (`[0,1]`) must be enforced by callers.
- Study notes: Check signal trigger source (user-only vs any change) before analytics/UX logic.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.CalendarServer.xml`
- Purpose: Calendar event feed between calendar backend and Shell UI.
- Important symbols/configuration: `SetTimeRange(since, until, force_reload)`, signals for add/update/remove and `ClientDisappeared`; property `HasCalendars`.
- Dependencies: GNOME calendar service component.
- Integration role: Drives Shell calendar popover event data.
- Risks: Complex event tuple type `a(ssxxa{sv})`; incremental sync correctness.
- Study notes: Verify timestamp units and event ID stability across updates.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.ClocksIntegration.xml`
- Purpose: Exposes world-clock location settings to Shell.
- Important symbols/configuration: `Locations` (`av`) property.
- Dependencies: GNOME Clocks/settings integration.
- Integration role: Populates Shell date-time menu world clock entries.
- Risks: Variant list schema undocumented in this file.
- Study notes: Find concrete variant payload format in producer code.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.Extensions.xml`
- Purpose: Full extension management API for GNOME Shell.
- Important symbols/configuration: methods for listing/info/errors/install/uninstall/enable/disable/reload/prefs/update; signals `ExtensionStateChanged` and deprecated `ExtensionStatusChanged`; properties `ShellVersion`, `UserExtensionsEnabled`.
- Dependencies: GNOME Shell extension subsystem and remote extension service path.
- Integration role: Settings app and tools manage extensions through this contract.
- Risks: Mixed deprecated/current methods, rich `a{sv}` schemas, remote install trust path.
- Study notes: Treat `ExtensionStateChanged` as canonical; carefully parse numeric state/type enums.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.HotplugSniffer.xml`
- Purpose: Determine content types/actions for hotplugged URIs.
- Important symbols/configuration: `SniffURI(string) -> as`.
- Dependencies: Shell hotplug/media handling logic.
- Integration role: Helps decide prompt/actions for inserted media/devices.
- Risks: URI sanitization and blocking I/O concerns if implementation probes remote paths.
- Study notes: Trace output string meanings to action dispatch logic.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.Introspect.xml`
- Purpose: Runtime introspection of running apps/windows and shell state.
- Important symbols/configuration: signals `RunningApplicationsChanged`, `WindowsChanged`; methods `GetRunningApplications`, `GetWindows`; properties `AnimationsEnabled`, `ScreenSize`, `version`.
- Dependencies: Shell window tracker/app system.
- Integration role: External tooling, accessibility, automation, integration services.
- Risks: Potential privacy/surface exposure of window titles and app IDs.
- Study notes: Respect `version` for feature gating and property availability.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.PadOsd.xml`
- Purpose: Pad OSD API (filename suggests generic; interface name is Wacom-specific).
- Important symbols/configuration: interface `org.gnome.Shell.Wacom.PadOsd`; method `Show(device_node, edition_mode)`.
- Dependencies: Wacom tablet integration and shell OSD UI.
- Integration role: Opens pad button mapping on-screen display.
- Risks: Filename/interface-name mismatch can confuse maintainers; object type `o` for device node is unusual.
- Study notes: Compare with duplicate `org.gnome.Shell.Wacom.PadOsd.xml` and check if one is legacy alias.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.PerfHelper.xml`
- Purpose: Test/performance helper control API.
- Important symbols/configuration: `CreateWindow(...)`, `WaitWindows`, `DestroyWindows`, `Exit`.
- Dependencies: GNOME Shell perf testing harness.
- Integration role: Automated benchmarking or stress scenarios.
- Risks: Non-production API exposure if not restricted.
- Study notes: Identify expected argument semantics for `CreateWindow` in perf scripts.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.PortalHelper.xml`
- Purpose: Captive portal auth helper orchestration.
- Important symbols/configuration: `Authenticate(connection,url,timestamp)`, `Close`, `Refresh`; signal `StatusChanged(connection,result)`.
- Dependencies: Shell portal-helper component and network stack.
- Integration role: Drives captive portal login window/state updates.
- Risks: Connection object-path tracking and stale status transitions.
- Study notes: Map numeric `result` codes to UX outcomes.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.ScreenTime.xml`
- Purpose: Shell access to break-reminder/screen-time state.
- Important symbols/configuration: properties `State` enum (0..3) and `LastBreakEndTime` (`t` epoch seconds).
- Dependencies: Shell break manager / screen-time subsystem.
- Integration role: UI indicators and reminder behavior.
- Risks: Enum interpretation errors and zero-value handling for no-break history.
- Study notes: Confirm update cadence for property changes (poll vs signals elsewhere).

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.Screencast.xml`
- Purpose: User-facing Shell screencast API.
- Important symbols/configuration: `Screencast`, `ScreencastArea`, `StopScreencast`; property `ScreencastSupported`; signal `Error(name,message)`; options include `draw-cursor`, `framerate`, `pipeline`.
- Dependencies: Shell recorder/GStreamer stack.
- Integration role: External clients trigger screen recording via shell service.
- Risks: Custom `pipeline` option has compatibility/security implications; filename template handling.
- Study notes: Validate default behaviors and path resolution (`$XDG_VIDEOS_DIR` fallback).

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.Screenshot.xml`
- Purpose: Screenshot and color-pick API surface.
- Important symbols/configuration: interactive and non-interactive capture methods, `PickColor`, `FlashArea`, `SelectArea`.
- Dependencies: Shell screenshot UI and compositor capture path.
- Integration role: CLI/tools and UI integration for screenshots.
- Risks: File path handling, permissions, and user-interaction required methods in headless contexts.
- Study notes: Distinguish URI-returning vs filename-returning methods and cursor/frame flags.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.Wacom.PadOsd.xml`
- Purpose: Canonical Wacom Pad OSD interface.
- Important symbols/configuration: `Show(device_node, edition_mode)`.
- Dependencies: Same as Pad OSD integration.
- Integration role: Primary interface file for pad OSD consumers.
- Risks: Duplication with `org.gnome.Shell.PadOsd.xml` can drift.
- Study notes: Verify both XML files stay identical or deprecate one.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.WeatherIntegration.xml`
- Purpose: Exposes weather location settings to Shell.
- Important symbols/configuration: `AutomaticLocation` and `Locations` (`av`) properties.
- Dependencies: GNOME Weather/settings data source.
- Integration role: Weather section in Shell date-time menu.
- Risks: Variant schema opacity for `Locations`.
- Study notes: Confirm location object encoding and auto/manual precedence.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Shell.xml`
- Purpose: Core GNOME Shell control interface.
- Important symbols/configuration: methods `Eval`, search/overview/app focus, OSD/monitor labels, accelerator grab/ungrab APIs, `ScreenTransition`; signals `AcceleratorActivated/Deactivated`; properties `Mode`, `OverviewActive`, `ShellVersion`.
- Dependencies: Shell main process internals and keybinding manager.
- Integration role: Admin/dev tools and tightly-coupled components controlling shell behavior.
- Risks: `Eval` is high-risk and should be tightly access-controlled; accelerator ownership conflicts.
- Study notes: Audit callers and D-Bus policy around privileged methods.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.ShellSearchProvider.xml`
- Purpose: Deprecated v1 search provider contract.
- Important symbols/configuration: `GetInitialResultSet`, `GetSubsearchResultSet`, `GetResultMetas`, deprecated `ActivateResult`.
- Dependencies: Search provider apps/services.
- Integration role: Backward compatibility for older providers.
- Risks: Deprecated metadata fields and activation method.
- Study notes: Prefer v2 where possible; maintain fallback for legacy providers.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.ShellSearchProvider2.xml`
- Purpose: Current search provider API (v2).
- Important symbols/configuration: Adds richer `ActivateResult(identifier,terms,timestamp)` and `LaunchSearch`; `GetResultMetas` prefers serialized `icon`.
- Dependencies: Shell search framework + provider implementations.
- Integration role: Main integration point for app search in overview.
- Risks: Metadata/key compatibility (`icon` vs deprecated `gicon`/`icon-data`); timestamp handling.
- Study notes: Validate provider compliance and fallback behavior per key presence.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gnome.Software.OfflineUpdates.xml`
- Purpose: Shell-facing control for GNOME Software offline updates.
- Important symbols/configuration: `GetState` (`none|prepared|scheduled`), `Cancel`, `SetAction(reboot|shutdown)`; comments note unstable interface.
- Dependencies: GNOME Software offline update coordinator.
- Integration role: Shell update UX (schedule/cancel/reboot behavior).
- Risks: Explicit instability; action string validation required.
- Study notes: Feature-detect and fail gracefully if interface changes.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.gtk.Notifications.xml`
- Purpose: GTK notifications transport interface.
- Important symbols/configuration: `AddNotification`, `RemoveNotification`; `ActionInvoked(app_id,id,action,parameter,platform_data)` signal.
- Dependencies: GTK apps and shell notification backend.
- Integration role: Modern app notification delivery/action callbacks.
- Risks: Notification schema in `a{sv}` is app-defined; action parameter variant parsing.
- Study notes: Compare relationship with freedesktop notifications path in Shell.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.mpris.MediaPlayer2.Player.xml`
- Purpose: MPRIS player controls/status.
- Important symbols/configuration: transport methods `PlayPause/Next/Previous`; capability flags and `Metadata`, `PlaybackStatus`.
- Dependencies: Media player apps exposing MPRIS.
- Integration role: Shell media controls in panel/OSD.
- Risks: Heterogeneous player metadata quality.
- Study notes: Handle absent keys in `Metadata` defensively.

### `sources/desktop/gnome-shell/data/dbus-interfaces/org.mpris.MediaPlayer2.xml`
- Purpose: Base MPRIS identity/window-raise interface.
- Important symbols/configuration: `Raise`; properties `CanRaise`, `DesktopEntry`, `Identity`.
- Dependencies: MPRIS-enabled media players.
- Integration role: Display player identity and optionally focus app from shell UI.
- Risks: `Raise` availability differs per player; desktop entry mapping may be inconsistent.
- Study notes: Pair with Player interface and gate actions on `CanRaise`.

