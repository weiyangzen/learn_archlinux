# Research: sources/desktop/xdg-desktop-portal/tests/templates/dynamiclauncher.py

Source group: `group-017764-b87c9ba395fd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/xdg-desktop-portal/tests/templates/access.py`
- **Purpose:** Mock `org.freedesktop.impl.portal.Access` backend for access dialog tests.
- **Key symbols/config:** `AccessParameters(delay,response,expect_close)`, `load()`, `AccessDialog(...)` (`in_signature="osssssa{sv}"`, async `ua{sv}` reply).
- **Dependencies:** `dbus.service`; shared helpers `Response`, `ImplRequest`, `init_logger` from `tests.templates.xdp_utils`.
- **Integration role:** Creates an `ImplRequest` per handle and either waits for `Close` or replies with configurable code after delay.
- **Risks:** Minimal validation of input/options; behavior is intentionally coarse (always empty result map).
- **Study notes:** Good reference for the “standard portal request lifecycle” pattern used by many templates.

### `sources/desktop/xdg-desktop-portal/tests/templates/account.py`
- **Purpose:** Mock account portal `GetUserInformation`.
- **Key symbols/config:** `AccountParameters` adds `results`; `GetUserInformation(...)` returns configured response/result dict.
- **Dependencies:** `dbus.service`, `dbus`; shared `ImplRequest` flow.
- **Integration role:** Drives tests that assert returned account payload and close-vs-respond behavior.
- **Risks:** No schema checks for `results`; tests can pass with structurally invalid payloads.
- **Study notes:** Same async request machinery as `access.py`, but with data-bearing result content.

### `sources/desktop/xdg-desktop-portal/tests/templates/appchooser.py`
- **Purpose:** Mock AppChooser portal (`ChooseApplication`, `UpdateChoices`).
- **Key symbols/config:** `VERSION=2` property exported via `AddProperties`; `AppchooserParameters`; `UpdateChoices` is log-only.
- **Dependencies:** `dbus.service` (and `dbus` package namespace), shared request helpers.
- **Integration role:** Supports tests for chooser response handling and portal version gating.
- **Risks:** `UpdateChoices` has no state effect, so tests cannot verify backend persistence/update semantics.
- **Study notes:** Demonstrates adding portal interface properties (`version`) in template init.

### `sources/desktop/xdg-desktop-portal/tests/templates/background.py`
- **Purpose:** Mock Background portal methods (`GetAppState`, `NotifyBackground`, deprecated `EnableAutostart`).
- **Key symbols/config:** `BackgroundParameters(delay)`; uses GLib timers for async callbacks.
- **Dependencies:** `gi.repository.GLib`, `dbus.service`, `dbus`.
- **Integration role:** Simulates delayed callback behavior and deprecation error path.
- **Risks:** `GetAppState` hardcoded empty dict (`FIXME`), so no realistic state modeling.
- **Study notes:** Example of async callback without `ImplRequest`, directly scheduling callback functions.

### `sources/desktop/xdg-desktop-portal/tests/templates/clipboard.py`
- **Purpose:** Mock Clipboard portal session operations and fd-based read/write paths.
- **Key symbols/config:** `ClipboardParameters`; methods `RequestClipboard`, `SetSelection`, `SelectionWrite`, `SelectionWriteDone`, `SelectionRead`; exports `version`.
- **Dependencies:** `tempfile`, `dbus.types.UnixFd`, `GLib`, `dbus.service`.
- **Integration role:** Exercises async completion and Unix FD passing in portal tests.
- **Risks:** Temporary files are not explicitly managed after fd export; broad `except Exception` may hide failure detail.
- **Study notes:** Useful for understanding D-Bus Unix FD handling and delayed callback branches.

### `sources/desktop/xdg-desktop-portal/tests/templates/dynamiclauncher.py`
- **Purpose:** Mock DynamicLauncher `PrepareInstall`.
- **Key symbols/config:** `DynamiclauncherParameters` includes overrideable `launcher_name`; builds reply with `name` and variant-level `icon` struct; `VERSION=1`.
- **Dependencies:** `dbus.service` + `dbus` namespace usage, shared request helpers.
- **Integration role:** Tests launcher metadata transformation/echo in prepare phase.
- **Risks:** Assumes incoming `icon_v` shape is valid; no defensive checks.
- **Study notes:** Shows preserving variant typing via `dbus.Struct(..., variant_level=2)`.

### `sources/desktop/xdg-desktop-portal/tests/templates/email.py`
- **Purpose:** Mock Email portal `ComposeEmail`.
- **Key symbols/config:** `EmailParameters`; `VERSION=3`; standard async `ImplRequest` handling.
- **Dependencies:** `dbus.service`, shared helpers.
- **Integration role:** Validates request-close and response-code handling for email flow.
- **Risks:** Ignores options semantics and always returns empty result dict.
- **Study notes:** Another canonical minimal request/reply template.

### `sources/desktop/xdg-desktop-portal/tests/templates/filechooser.py`
- **Purpose:** Mock FileChooser `OpenFile` and `SaveFile`.
- **Key symbols/config:** `FilechooserParameters(results,...)`; `VERSION=4`; both methods share same behavior.
- **Dependencies:** `dbus.service`, shared `ImplRequest`/`Response`.
- **Integration role:** Supplies configurable result payloads for chooser tests (URIs, choices, etc. supplied by tests).
- **Risks:** No differentiation between open/save semantics; relies entirely on injected `results`.
- **Study notes:** Good file for tests that need deterministic chooser outputs.

### `sources/desktop/xdg-desktop-portal/tests/templates/geoclue2.py`
- **Purpose:** Mock GeoClue2 manager/client/location services on **system bus**.
- **Key symbols/config:** `GeoClueClient` class (`Start`, `Stop`, `ChangeLocation`), emits `LocationUpdated`; `load()` adds `GetClient` and creates client object.
- **Dependencies:** `dbusmock.mockobject`, `dbus.service`, `dbus`.
- **Integration role:** Simulates location stream lifecycle for portal location tests.
- **Risks:** Data dict keys (`Latitude`, `Longitude`, `Accuracy`) assumed present; object removal/addition sequencing is simplistic.
- **Study notes:** Most stateful object-oriented mock in this group; models dynamic object paths and signals.

### `sources/desktop/xdg-desktop-portal/tests/templates/globalshortcuts.py`
- **Purpose:** Mock GlobalShortcuts session creation, binding, listing, and activation signals.
- **Key symbols/config:** `GlobalshortcutsParameters(force_close,...)`; `mock.sessions`; `CreateSession`, `BindShortcuts`, `ListShortcuts`, `Trigger`.
- **Dependencies:** `ImplSession`, `ImplRequest`, `GLib`, `time`, `dbusmock.MOCK_IFACE`.
- **Integration role:** Enables end-to-end tests around shortcut registration and emitted `Activated`/`Deactivated`.
- **Risks:** `time.sleep(0.2)` in D-Bus method may block test loop; asserts can hard-fail instead of returning structured D-Bus errors.
- **Study notes:** Demonstrates combining request objects with long-lived session objects.

### `sources/desktop/xdg-desktop-portal/tests/templates/inhibit.py`
- **Purpose:** Mock Inhibit portal, including monitor session and state-change timing.
- **Key symbols/config:** `SessionState` enum; `InhibitParameters`; `ArmTimer` emits `StateChanged` then closes session; `CreateMonitor` returns only `u` (irregular).
- **Dependencies:** `ImplRequest`, `ImplSession`, `GLib`, `dbusmock.MOCK_IFACE`.
- **Integration role:** Tests query-end flows and forced session shutdown timing.
- **Risks:** Session map entries set to `None` after close; repeated access could cause `None` dereference if not guarded.
- **Study notes:** Captures non-standard backend behavior (no results vardict) explicitly.

### `sources/desktop/xdg-desktop-portal/tests/templates/inputcapture.py`
- **Purpose:** Rich mock for InputCapture session, capabilities negotiation, barriers, signals, persistence, and EIS fd handoff.
- **Key symbols/config:** `InputcaptureParameters`; `CreateSession2`, `Start`, `GetZones`, `SetPointerBarriers`, `Enable/Disable/Release`, `ConnectToEIS`; `make_restore_data`; `serials`.
- **Dependencies:** `ImplSession`, `SessionPersistenceMode` (`tests.xdp_utils`), `dbus`, `GLib`, `socket`.
- **Integration role:** Central test backend for complex input-capture behavior and signal choreography.
- **Risks:** Heavy use of `assert` for protocol checks; `Enable` assumes at least one barrier (`self.current_barriers[0]`); broad exception fallback returns generic `(2,{})`.
- **Study notes:** Most feature-complete template; key file for understanding portal state machine expectations.

### `sources/desktop/xdg-desktop-portal/tests/templates/lockdown.py`
- **Purpose:** Mock Lockdown portal properties only (policy flags).
- **Key symbols/config:** `load()` sets booleans like `disable-printing`, `disable-location`, `disable-camera`, etc.
- **Dependencies:** `dbus.service` (with package namespace access), logger helper.
- **Integration role:** Feeds policy-state tests through static interface properties.
- **Risks:** No methods/signals; runtime policy change behavior is unmodeled.
- **Study notes:** Pure configuration template, useful for property-read tests.

### `sources/desktop/xdg-desktop-portal/tests/templates/notification.py`
- **Purpose:** Mock Notification portal add/remove and action-invoked signaling.
- **Key symbols/config:** `VERSION=2`, `SupportedOptions` property; in-memory `mock.notifications`; `EmitActionInvoked`.
- **Dependencies:** `dbus.service`, `dbusmock.MOCK_IFACE`.
- **Integration role:** Supports tests for portal notification bookkeeping and signal delivery.
- **Risks:** `RemoveNotification` blindly deletes keys; no validation that action exists (`FIXME` comment notes this).
- **Study notes:** Simple state store + signal emitter pattern.

### `sources/desktop/xdg-desktop-portal/tests/templates/print.py`
- **Purpose:** Mock Print portal `PreparePrint` and `Print`.
- **Key symbols/config:** `PrintParameters(results,prepare_results,...)`; `VERSION=3`; async request handling.
- **Dependencies:** `dbus.service`, shared request helpers.
- **Integration role:** Lets tests independently control preflight print settings response and final print response.
- **Risks:** Ignores `fd` content/validity and option semantics.
- **Study notes:** Mirrors common pattern but with two distinct result payload channels.

### `sources/desktop/xdg-desktop-portal/tests/templates/remotedesktop.py`
- **Purpose:** Mock RemoteDesktop session/device/start/eis operations.
- **Key symbols/config:** `RemotedesktopParameters(force_close,force_clipboard_enabled,fail_connect_to_eis,...)`; `CreateSession`, `SelectDevices`, `Start`, `ConnectToEIS`, `GetSessionAppId`.
- **Dependencies:** `ImplSession`, `ImplRequest`, `GLib`, `socket`, `dbusmock.MOCK_IFACE`.
- **Integration role:** Drives remote-desktop flow tests including optional injected EIS failure.
- **Risks:** Uses assertions for session existence; raises raw exception in `ConnectToEIS` after logging.
- **Study notes:** Closely related to `inputcapture.py` but request-driven and simpler capability model.

### `sources/desktop/xdg-desktop-portal/tests/templates/screenshot.py`
- **Purpose:** Mock Screenshot and PickColor portal calls.
- **Key symbols/config:** `ScreenshotParameters(results,...)`; properties `version` and `AvailableTargets`; methods share identical flow.
- **Dependencies:** `dbus.service`, shared request helpers.
- **Integration role:** Enables tests to verify target capability handling and returned screenshot/color payloads.
- **Risks:** No option validation; same result map used for two semantically different methods.
- **Study notes:** Good minimal example with extra advertised capability bitmask.

### `sources/desktop/xdg-desktop-portal/tests/templates/settings.py`
- **Purpose:** Mock Settings portal reads and runtime setting changes.
- **Key symbols/config:** `SettingsParameters(settings)`; `ReadAll` namespace matching (exact + `.*` prefix form), `Read`, mock method `SetSetting` emits `SettingChanged`; `VERSION=2`.
- **Dependencies:** `dbus.service`, `dbusmock.MOCK_IFACE`, `dataclass`.
- **Integration role:** Backing store for settings query/watch tests.
- **Risks:** `Read` raises if namespace/key absent; wildcard matching is prefix-only and simplistic.
- **Study notes:** Most direct model of namespace/key settings semantics in this test set.

### `sources/desktop/xdg-desktop-portal/tests/templates/usb.py`
- **Purpose:** Mock USB portal device acquisition with filter logic.
- **Key symbols/config:** `UsbParameters(filters,...)`; `AcquireDevices` filters by writable/vendor/model; `SetSelectionFilters` updates filters at runtime.
- **Dependencies:** `dbus.service`, `dbus`, `dbusmock.MOCK_IFACE`, shared request helpers.
- **Integration role:** Simulates backend-side selection filtering and returns accepted devices list.
- **Risks:** Assumes hex-string filter/property formats; malformed values will throw in `int(...,16)`.
- **Study notes:** Contains meaningful domain logic (filtering) beyond simple static replies.

### `sources/desktop/xdg-desktop-portal/tests/templates/wallpaper.py`
- **Purpose:** Mock Wallpaper `SetWallpaperURI`.
- **Key symbols/config:** `WallpaperParameters`; method returns only `u` (no result dict) via internal success adapter.
- **Dependencies:** `dbus.service`, `dbus`, shared `ImplRequest`.
- **Integration role:** Tests irregular backend signature behavior and close/reply timing.
- **Risks:** Option and URI semantics not validated.
- **Study notes:** Another explicit “irregular backend” template similar to `inhibit.CreateMonitor`.

### `sources/desktop/xdg-desktop-portal/tests/templates/xdp_utils.py`
- **Purpose:** Shared infrastructure for template logging, async request handling, and session object lifecycle.
- **Key symbols/config:** `init_logger`, `Response(NamedTuple)`, `ImplRequest.respond()/wait_for_close()`, `ImplSession.export()/close()`.
- **Dependencies:** `GLib`, `dbus`, `dbusmock`, `logging`, typing primitives.
- **Integration role:** Core abstraction layer used by nearly all portal templates to avoid duplicated D-Bus mock boilerplate.
- **Risks:** Uses mock side-channel signals (`MethodCalled`) and manual object add/remove; ordering issues can cause flaky tests if callbacks race.
- **Study notes:** This is the key file to master first; understanding it explains almost all templates’ control flow and close semantics.

