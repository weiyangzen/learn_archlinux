# Research: sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.GlobalShortcuts.xml

Source group: `group-017743-580cdd35f360`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal/data/meson.build`
- **Purpose:** Build/installation manifest for D-Bus interface XMLs used by xdg-desktop-portal.
- **Important symbols/config:** `portal_sources`, `portal_host_sources`, `portal_impl_sources`, `background_monitor_sources`, optional `flatpak_intf_sources` from `flatpak_intf_dir`.
- **Dependencies:** Meson `files()`/`install_data()`; optional Flatpak XML source path.
- **Integration role:** Defines which XMLs are installed into `datadir/dbus-1/interfaces` and which are only codegen inputs.
- **Risks:** Missing list updates when adding/removing portal interfaces; mismatch between generated sources and installed introspection files.
- **Study notes:** `background_monitor_sources` is defined separately and not installed by this `install_data()` call here.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.background.Monitor.xml`
- **Purpose:** Read-only monitor interface for background apps status.
- **Important symbols/config:** `BackgroundApps` (`aa{sv}` with `app_id`, `instance`, optional `message`), `version`.
- **Dependencies:** D-Bus consumers parsing nested vardicts; Qt type annotation for `QList<QVariantMap>`.
- **Integration role:** Telemetry-style interface for desktop components tracking background activity.
- **Risks:** Weak schema enforcement inside `a{sv}` can cause interoperability bugs.
- **Study notes:** Interface is versioned and intentionally minimal (properties only, no methods/signals here).

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.host.portal.Registry.xml`
- **Purpose:** Let unsandboxed apps register D-Bus peer → app-id mapping for portal attribution.
- **Important symbols/config:** `Register(app_id, options)`, `version`; one-time registration and must occur before portal calls.
- **Dependencies:** Desktop-file-compatible `app_id`; D-Bus name lifecycle handling by clients.
- **Integration role:** Bridges non-sandboxed callers into portal identity model.
- **Risks:** Incorrect/reused registration timing causes errors; spoofing risk handled by implementation policy.
- **Study notes:** Explicitly not intended for callers detected as sandboxed.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Access.xml`
- **Purpose:** Backend API for generic allow/deny permission dialogs.
- **Important symbols/config:** `AccessDialog(...) -> (response, results)` with `modal`, labels, `icon`, `choices`.
- **Dependencies:** Shared Request response semantics; references FileChooser choice serialization.
- **Integration role:** Reusable backend primitive used by higher-level portals needing one-shot consent UI.
- **Risks:** Choice serialization compatibility; inconsistent response code handling across backends.
- **Study notes:** Returns choices in `results`, not as direct typed args.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Account.xml`
- **Purpose:** Backend for user-info sharing flow.
- **Important symbols/config:** `GetUserInformation(handle, app_id, window, options) -> (response, results)`; option `reason`.
- **Dependencies:** Shared Request lifecycle; user profile source in backend.
- **Integration role:** Implementation counterpart of frontend Account portal.
- **Risks:** Privacy leakage if backend ignores consent granularity.
- **Study notes:** Result keys are `id`, `name`, `image` URI.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.AppChooser.xml`
- **Purpose:** Backend for “choose an application” interactions.
- **Important symbols/config:** `ChooseApplication`, `UpdateChoices`; version 2 adds activation-token behavior.
- **Dependencies:** Request object lifecycle; window identifier semantics.
- **Integration role:** Used by portals needing resolver/chooser UX.
- **Risks:** Race between `UpdateChoices` and response completion; stale activation tokens.
- **Study notes:** `choices`/`results` use structured vardicts and app-id arrays.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Background.xml`
- **Purpose:** Backend for app background-state and background permission UX.
- **Important symbols/config:** `GetAppState`, `NotifyBackground`, deprecated `EnableAutostart`, `RunningApplicationsChanged`.
- **Dependencies:** Session/app state provider; Request semantics for `NotifyBackground`.
- **Integration role:** Supports frontend Background portal and status surfaces.
- **Risks:** Deprecated method still present; clients must not depend on `EnableAutostart`.
- **Study notes:** App state codes `0/1/2` map to background/running/active.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Clipboard.xml`
- **Purpose:** Backend clipboard access bound to existing portal sessions.
- **Important symbols/config:** `RequestClipboard`, `SetSelection`, `SelectionRead/Write/WriteDone`, signals `SelectionOwnerChanged`/`SelectionTransfer`, `version`.
- **Dependencies:** Existing Session from RemoteDesktop/InputCapture; UnixFD passing.
- **Integration role:** Cross-portal clipboard transport channel with explicit ownership/transfer protocol.
- **Risks:** Ordering constraints (request before start; access granted after start) and FD lifecycle bugs.
- **Study notes:** This portal does not create sessions itself.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.DynamicLauncher.xml`
- **Purpose:** Backend approval/token workflow for launcher installation.
- **Important symbols/config:** `PrepareInstall`, `RequestInstallToken`, `SupportedLauncherTypes`, `version`.
- **Dependencies:** Serialized icon (`GBytesIcon` variant), Request response channel.
- **Integration role:** Backend half of DynamicLauncher frontend APIs.
- **Risks:** Non-interactive token issuance policy is security-sensitive.
- **Study notes:** Launcher types use bitmask (`1` Application, `2` Webapp).

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Email.xml`
- **Purpose:** Backend for composing email with optional metadata.
- **Important symbols/config:** `ComposeEmail(handle, app_id, parent_window, options)`.
- **Dependencies:** Mail client integration done by backend implementation.
- **Integration role:** Receives normalized options from frontend Email portal.
- **Risks:** Attachment URI handling and activation-token propagation errors.
- **Study notes:** Returns generic `(response, results)` via request model.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.FileChooser.xml`
- **Purpose:** Backend file open/save dialogs with rich options.
- **Important symbols/config:** `OpenFile`, `SaveFile`, `SaveFiles`; complex `filters`, `choices`, `current_*`.
- **Dependencies:** Request lifecycle; URI normalization to `file://` required by docs.
- **Integration role:** Core backend for frontend FileChooser portal.
- **Risks:** Incorrect URI normalization or malformed serialized filter/choice tuples.
- **Study notes:** `SaveFiles` models multi-file naming conflict resolution by backend.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.GlobalShortcuts.xml`
- **Purpose:** Backend global shortcut session/binding/events API.
- **Important symbols/config:** `CreateSession`, `BindShortcuts`, `ListShortcuts`, `ConfigureShortcuts`; signals `Activated`, `Deactivated`, `ShortcutsChanged`; `version=2`.
- **Dependencies:** Session + Request objects; shortcut tuple format `a(sa{sv})`.
- **Integration role:** Implementation side for frontend GlobalShortcuts.
- **Risks:** UX/state divergence between bound and listed shortcuts; doc typo around duplicate `@shortcuts` labels.
- **Study notes:** Activation tokens may accompany signals for focus handoff.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Inhibit.xml`
- **Purpose:** Backend inhibition and session-state monitoring.
- **Important symbols/config:** `Inhibit`, `CreateMonitor`, `QueryEndResponse`; signal `StateChanged`.
- **Dependencies:** Request and Session shared interfaces; tight timeout expectation for Query End ack.
- **Integration role:** Backend for session transition control and lifecycle notifications.
- **Risks:** Missing `QueryEndResponse` within ~1s can break logout/suspend flow.
- **Study notes:** Inhibit ends by closing the corresponding Request object.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.InputCapture.xml`
- **Purpose:** Backend for capturing local input devices and connecting to EIS.
- **Important symbols/config:** v2 API (`CreateSession2`, `Start`, `GetZones`, `SetPointerBarriers`, `Enable/Disable/Release`, `ConnectToEIS`), signals (`Activated`, `Deactivated`, `Disabled`, `ZonesChanged`), `SupportedCapabilities`.
- **Dependencies:** Session/Request patterns, clipboard portal integration, UnixFD for EIS.
- **Integration role:** Low-level input capture backend used by frontend InputCapture and remote workflows.
- **Risks:** Complex state machine; deprecated `CreateSession` coexistence; barrier/zone mismatch bugs.
- **Study notes:** `persist_mode` + `restore_data` are key for permission/session restoration.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Lockdown.xml`
- **Purpose:** Backend toggles to disable whole capability classes.
- **Important symbols/config:** readwrite bool properties: `disable-printing`, `disable-save-to-disk`, `disable-location`, etc.
- **Dependencies:** Consumer frontends/toolkits interpreting lockdown flags.
- **Integration role:** Central policy gate affecting multiple portals.
- **Risks:** Policy drift across frontends if not consistently consulted.
- **Study notes:** No methods/signals; property-only control surface.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Notification.xml`
- **Purpose:** Backend notification send/remove plus action callbacks.
- **Important symbols/config:** `AddNotification`, `RemoveNotification`, `SupportedOptions`, signal `ActionInvoked`, `version=2`.
- **Dependencies:** Notification serialization format shared with frontend portal; activation-token platform data.
- **Integration role:** Delivery bridge to desktop notification server semantics.
- **Risks:** ID reuse semantics (update vs replace) and action routing correctness.
- **Study notes:** Version 2 notes icon no longer uses `bytes` variant option.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.PermissionStore.xml`
- **Purpose:** Generic permission DB for portal resources.
- **Important symbols/config:** CRUD-like methods (`Lookup`, `Set`, `SetPermission`, `DeletePermission`, `GetPermission`, `List`), signal `Changed`, `version=2`.
- **Dependencies:** Clients define table/id/app/permission string conventions; variant payload storage.
- **Integration role:** Shared persistence substrate for many portals.
- **Risks:** Schema-free design can cause inconsistent table contracts; race handling around `Changed`.
- **Study notes:** Interface intentionally does not interpret permission strings.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Print.xml`
- **Purpose:** Backend print preparation and print execution.
- **Important symbols/config:** `PreparePrint` (returns settings/page-setup/token), `Print` (FD input, optional token reuse).
- **Dependencies:** UnixFD transfer; print settings schema from frontend docs.
- **Integration role:** Maps portal requests to host print UX and backend stack.
- **Risks:** Token lifetime ambiguity; format support mismatches (`pdf/ps/svg`).
- **Study notes:** Two-step flow allows skipping dialog on second call via token.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.RemoteDesktop.xml`
- **Purpose:** Backend remote control sessions (optionally with screencast).
- **Important symbols/config:** `CreateSession`, `SelectDevices`, `Start`, many `Notify*` input injection methods, `ConnectToEIS`, `AvailableDeviceTypes`, `version=2`.
- **Dependencies:** Session/Request objects; ScreenCast stream semantics; EIS FD channel.
- **Integration role:** Core backend for remote-control use cases.
- **Risks:** Strong security surface (input injection); capability gating must be strict.
- **Study notes:** `persist_mode`/`restore_data` mirror ScreenCast/InputCapture patterns.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Request.xml`
- **Purpose:** Shared backend-side request object contract.
- **Important symbols/config:** single method `Close`.
- **Dependencies:** All impl portal methods that take `handle`.
- **Integration role:** Unified cancellation/teardown primitive for in-progress interactions.
- **Risks:** Backends must honor `Close` promptly to avoid stuck UI/resources.
- **Study notes:** Lifecycle anchor for async request-response model.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.ScreenCast.xml`
- **Purpose:** Backend screen capture session API.
- **Important symbols/config:** `CreateSession`, `SelectSources`, `Start`, properties `AvailableSourceTypes`, `AvailableCursorModes`, `version=6`.
- **Dependencies:** Request/Session models; PipeWire stream metadata; restore/persist support v4+.
- **Integration role:** Supplies stream descriptors to frontend ScreenCast/RemoteDesktop flows.
- **Risks:** Deprecated stream node ID targeting; consumers should use `pipewire-serial`.
- **Study notes:** Version history is important (`cursor_mode` v2, restore/persist v4, mapping_id v5, pipewire-serial v6).

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Screenshot.xml`
- **Purpose:** Backend screenshot and color-picker interface.
- **Important symbols/config:** `Screenshot`, `PickColor`, `AvailableTargets`, `version=3`.
- **Dependencies:** Request semantics; target bitmask advertised by backend.
- **Integration role:** Backend for frontend Screenshot portal, including target selection evolution.
- **Risks:** Ambiguity if `target` omitted (legacy behavior preservation).
- **Study notes:** `permission_store_checked` hint allows frontend/backend permission coordination.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Secret.xml`
- **Purpose:** Backend per-app master secret retrieval.
- **Important symbols/config:** `RetrieveSecret(handle, app_id, fd, options) -> (response, results)`, `version`.
- **Dependencies:** Writable UnixFD transport for secret payload.
- **Integration role:** Secret delivery primitive for sandboxed apps.
- **Risks:** FD misuse or leakage of secret bytes; token option handling policy-sensitive.
- **Study notes:** Uses C annotation name override `retrieve_secret`.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Session.xml`
- **Purpose:** Shared backend-side session object contract.
- **Important symbols/config:** method `Close`, signal `Closed`, property `version`.
- **Dependencies:** All session-based impl portals.
- **Integration role:** Common lifecycle endpoint for long-lived sessions.
- **Risks:** If session closure signaling is inconsistent, clients can leak state.
- **Study notes:** Mirrors frontend `org.freedesktop.portal.Session` semantics.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Settings.xml`
- **Purpose:** Backend read-only host setting exposure for toolkit-level needs.
- **Important symbols/config:** `ReadAll`, `Read`, signal `SettingChanged`, appearance keys (`color-scheme`, `accent-color`, `contrast`, `reduced-motion`), `version`.
- **Dependencies:** Namespace/key contracts; glob filtering in `ReadAll`.
- **Integration role:** Optional backend for Settings frontend.
- **Risks:** Unknown values must degrade safely to defaults per docs.
- **Study notes:** Explicitly not a general settings API.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Usb.xml`
- **Purpose:** Backend user-mediated USB device acquisition.
- **Important symbols/config:** `AcquireDevices(handle, parent_window, app_id, devices, options) -> (response, results)`, `version=1`.
- **Dependencies:** Device metadata schema aligned with frontend `Usb.EnumerateDevices`.
- **Integration role:** Approval stage before sandbox can open selected devices.
- **Risks:** Per-device option parsing (`writable`) and subset-return semantics.
- **Study notes:** `devices` arg is triple tuple `(id, info, access-options)`.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.impl.portal.Wallpaper.xml`
- **Purpose:** Backend method to set desktop/lockscreen wallpaper.
- **Important symbols/config:** `SetWallpaperURI(handle, app_id, parent_window, uri, options) -> response`; options `show-preview`, `set-on`.
- **Dependencies:** URI validity and desktop environment wallpaper APIs.
- **Integration role:** Implementation side of wallpaper-setting portal.
- **Risks:** Option values (`background`/`lockscreen`/`both`) require strict validation.
- **Study notes:** Request-style flow without explicit results vardict.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Account.xml`
- **Purpose:** Frontend portal API for user information access.
- **Important symbols/config:** `GetUserInformation(window, options) -> handle`, `version=1`.
- **Dependencies:** Request response signal carries `id/name/image`; backend Account impl.
- **Integration role:** Public app-facing façade over backend user-info consent.
- **Risks:** Client must listen to Request::Response rather than expecting direct result.
- **Study notes:** `handle_token` provides deterministic request object suffixing.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Background.xml`
- **Purpose:** Frontend API for background/autostart permission + status messaging.
- **Important symbols/config:** `RequestBackground(...) -> handle`, `SetStatus(options)`, `version=2`.
- **Dependencies:** Backend Background and policy layers.
- **Integration role:** Public contract for sandbox apps requesting ongoing/background presence.
- **Risks:** `commandline`/`dbus-activatable` misuse could create unexpected startup behavior.
- **Study notes:** `SetStatus.message` constrained (single line, <96 chars).

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Camera.xml`
- **Purpose:** Frontend camera access and PipeWire remote acquisition.
- **Important symbols/config:** `AccessCamera(options) -> handle`, `OpenPipeWireRemote(options) -> fd`, properties `IsCameraPresent`, `version`.
- **Dependencies:** PipeWire availability; prior permission grant requirement.
- **Integration role:** App-facing secure gate to camera nodes.
- **Risks:** Call ordering (`OpenPipeWireRemote` before permission) must fail reliably.
- **Study notes:** No documented options for `OpenPipeWireRemote` currently.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Clipboard.xml`
- **Purpose:** Frontend clipboard access for existing sessions.
- **Important symbols/config:** Same method/signal surface as impl Clipboard (`RequestClipboard`, selection transfer/read/write, signals), `version=1`.
- **Dependencies:** Session from other portals; UnixFD transport.
- **Integration role:** Public clipboard protocol shared with remote/control sessions.
- **Risks:** Serial correlation and transfer completion (`SelectionWriteDone`) are easy failure points.
- **Study notes:** Documentation explicitly calls out MIME type handling and session ownership.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Documents.xml`
- **Purpose:** Frontend document portal for controlled file export/access via FUSE mount.
- **Important symbols/config:** `Add/AddNamed/AddFull/AddNamedFull`, permission grant/revoke/delete, lookup/info/list, `GetHostPaths`, `version=5`.
- **Dependencies:** Document store daemon + FUSE mount; UnixFD-heavy API.
- **Integration role:** Core file access broker used by FileChooser/FileTransfer and apps.
- **Risks:** Permission model complexity (`read/write/grant-permissions/delete`) and per-method sandbox availability differences.
- **Study notes:** Mount path typically `/run/user/$UID/doc/`; v4 adds directory export, v5 adds `GetHostPaths`.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.DynamicLauncher.xml`
- **Purpose:** Frontend API for installing/uninstalling/launching dynamic `.desktop` launchers.
- **Important symbols/config:** `PrepareInstall`, `Install`, `RequestInstallToken`, `Uninstall`, `GetDesktopEntry`, `GetIcon`, `Launch`, `SupportedLauncherTypes`, `version=1`.
- **Dependencies:** Backend token policy, desktop entry/icon storage conventions.
- **Integration role:** Public launcher lifecycle with explicit user-consent token flow.
- **Risks:** Token single-use/expiry handling, app-id prefix constraints, desktop-entry rewriting expectations.
- **Study notes:** Install token valid up to five minutes per docs.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Email.xml`
- **Purpose:** Frontend compose-email portal with attachment FD support.
- **Important symbols/config:** `ComposeEmail(parent_window, options) -> handle`, `version=4`; options include `addresses/cc/bcc`, `attachment_fds`, `activation_token`.
- **Dependencies:** Host mail client `mailto:` support; UnixFD attachments.
- **Integration role:** App-facing request-to-compose UI abstraction.
- **Risks:** Email address validation and large attachment FD handling.
- **Study notes:** Versioned option growth (v3 multi-recipient fields, v4 activation token).

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.FileChooser.xml`
- **Purpose:** Frontend file chooser contract for open/save/save-multiple workflows.
- **Important symbols/config:** `OpenFile`, `SaveFile`, `SaveFiles`, `version=4`; rich `filters`, `choices`, `current_*` options.
- **Dependencies:** Request response flow; potential Documents portal export step.
- **Integration role:** Primary app-facing file access UX surface.
- **Risks:** Complex tuple encodings and path byte-array/null-termination expectations.
- **Study notes:** Selected URIs are always `file://`; docs detail filter semantics and caveats.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.FileTransfer.xml`
- **Purpose:** Middle-man portal for clipboard/drag-drop file transfer between apps.
- **Important symbols/config:** `StartTransfer`, `AddFiles`, `RetrieveFiles`, `StopTransfer`, signal `TransferClosed`, `version=1`.
- **Dependencies:** Documents portal export-as-needed; UnixFD lists.
- **Integration role:** Transient key-based transfer channel (`application/vnd.portal.filetransfer`).
- **Risks:** FD-per-message bus limits; forgetting `StopTransfer` when `autostop=false`.
- **Study notes:** Key is the transferable token; default `autostop=true`.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.GameMode.xml`
- **Purpose:** Sandbox-safe proxy to GameMode with PID namespace translation.
- **Important symbols/config:** Register/query/unregister methods across PID, PID-by-PID, and PIDFd variants; property `Active`; `version=4`.
- **Dependencies:** Host GameMode service (`com.feralinteractive.GameMode`), pidfd support.
- **Integration role:** Allows performance mode toggling/status from sandboxed apps.
- **Risks:** PID mapping correctness and lifecycle cleanup on client crash.
- **Study notes:** Return codes are integer status (not request-handle async model).

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.GlobalShortcuts.xml`
- **Purpose:** Frontend global shortcut session/binding API.
- **Important symbols/config:** `CreateSession`, `BindShortcuts`, `ListShortcuts`, `ConfigureShortcuts`, signals `Activated/Deactivated/ShortcutsChanged`, `version=2`.
- **Dependencies:** Session + Request shared interfaces; shortcuts spec trigger strings.
- **Integration role:** App-facing global accelerator registration and event feed.
- **Risks:** One-time bind semantics per session can surprise clients.
- **Study notes:** `session_handle` typed as string for historical compatibility despite being object path.

## `sources/desktop/xdg-desktop-portal/data/org.freedesktop.portal.Inhibit.xml`
- **Purpose:** Frontend inhibition and monitor-session API for logout/suspend/idle transitions.
- **Important symbols/config:** `Inhibit`, `CreateMonitor`, signal `StateChanged`, `QueryEndResponse`, `version=3`.
- **Dependencies:** Shared Request/Session objects; backend Inhibit implementation.
- **Integration role:** Public interface for apps to block or observe session transitions.
- **Risks:** Strict response timing on Query End; misuse may delay system transitions.
- **Study notes:** `session-state` field introduced in v3 (`Running/Query End/Ending`).

