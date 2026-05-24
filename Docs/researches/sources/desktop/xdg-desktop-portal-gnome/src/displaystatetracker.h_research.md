# Research: sources/desktop/xdg-desktop-portal-gnome/src/displaystatetracker.h

Source group: `group-017662-10c69680194f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/xdg-desktop-portal-gnome/src/access.c`
- **Purpose:** Implements `org.freedesktop.impl.portal.Access.AccessDialog`; shows local GTK/libadwaita access dialog when a parent window handle can be resolved, otherwise delegates to GNOME Shell over D-Bus.
- **Key symbols/config:** `AccessDialogHandle`; `create_access_dialog()`; `add_choice()` parses `choices` option type `a(ssa(ss)s)`; response mapping `"grant"=0`, `"deny"=1`, `"close"=2`; `modal`, `deny_label`, `grant_label`.
- **Dependencies:** GTK4/libadwaita, `gxdp` external window parenting, generated `xdp_impl_access_*`, `Request` lifecycle helpers.
- **Integration role:** Exports access interface in `access_init()` and completes portal method replies through `xdp_impl_access_complete_access_dialog`.
- **Risks:** Choice encoding uses string booleans (`"true"/"false"`), not variant booleans; fake transient parent window pattern can be fragile; async shell delegation path has different UX/behavior surface than local dialog path.
- **Study notes:** Track request export/unexport carefully; dialog ownership is manually managed and tied to method completion.

## `sources/desktop/xdg-desktop-portal-gnome/src/access.h`
- **Purpose:** Public init declaration for Access portal module.
- **Key symbols/config:** `gboolean access_init (GDBusConnection *bus, GError **error);`
- **Dependencies:** `gio`.
- **Integration role:** Called by daemon startup to register Access interface.
- **Risks:** None in header; behavior depends entirely on `.c`.
- **Study notes:** Minimal module boundary.

## `sources/desktop/xdg-desktop-portal-gnome/src/account.c`
- **Purpose:** Implements Account portal `GetUserInformation` flow with a custom GTK dialog.
- **Key symbols/config:** `AccountDialogHandle`; `handle_get_user_information()`; response codes (`0` allow, `1` cancel, `2` dismissed/closed); adds result keys `id`, `name`, `image` (URI).
- **Dependencies:** `org.freedesktop.Accounts` user proxy (`system_bus`), custom `AccountDialog`, `gxdp`, `Request`, generated `xdp_impl_account_*`.
- **Integration role:** Exports account interface and reads current user fields (`user_name`, `real_name`, `icon_file`) from AccountsService.
- **Risks:** Global `user` proxy and `system_bus` are process-lifetime state; assumes AccountsService properties are present/usable; icon URI conversion may fail silently.
- **Study notes:** `handle_close` path returns completion code 2 immediately and closes UI; good place to verify cancellation semantics across portals.

## `sources/desktop/xdg-desktop-portal-gnome/src/account.h`
- **Purpose:** Public init declaration for Account portal.
- **Key symbols/config:** `account_init(...)`.
- **Dependencies:** `gio`.
- **Integration role:** Startup registration hook.
- **Risks:** None in header.
- **Study notes:** Straightforward.

## `sources/desktop/xdg-desktop-portal-gnome/src/accountdialog.c`
- **Purpose:** Implements `AccountDialog` widget (`AdwWindow`) for editing/share confirmation of account name/avatar.
- **Key symbols/config:** `done` signal `(response, user_name, real_name, icon_file)`; template/resource loading; `dialog_set_icon_file()` updates avatar image and style; file chooser supports Cancel/Select/Clear.
- **Dependencies:** GTK4/libadwaita template UI/CSS, `gio` file/texture loading, desktop app info for heading text.
- **Integration role:** UI component consumed by `account.c` to gather/confirm shared account data.
- **Risks:** `g_desktop_app_info_new()` may return `NULL` but code uses `g_app_info_get_display_name(info)` without a null check; icon load failures only warn.
- **Study notes:** Close handling emits cancel-like `done`; no direct D-Bus here, only UI signal contract.

## `sources/desktop/xdg-desktop-portal-gnome/src/accountdialog.css`
- **Purpose:** Styles avatar overlay edit button container.
- **Key symbols/config:** `.cutout-button` with background, round radius, small padding.
- **Dependencies:** GTK CSS color variable `@window_bg_color`.
- **Integration role:** Referenced by dialog init via resource path.
- **Risks:** Theme-variable dependency could vary across style engines.
- **Study notes:** Tiny, presentation-only asset.

## `sources/desktop/xdg-desktop-portal-gnome/src/accountdialog.h`
- **Purpose:** Type declaration and constructor for `AccountDialog`.
- **Key symbols/config:** `G_DECLARE_FINAL_TYPE`, `account_dialog_new(...)`.
- **Dependencies:** libadwaita.
- **Integration role:** Contract between account backend and custom dialog widget.
- **Risks:** None in header.
- **Study notes:** Constructor carries all initial model data.

## `sources/desktop/xdg-desktop-portal-gnome/src/accountdialog.ui`
- **Purpose:** XML template defining account dialog layout and controls.
- **Key symbols/config:** Header buttons `_Cancel`/`_Share`; `AdwAvatar` + overlay edit button; `AdwEntryRow` fields `fullname` and `name`; Escape shortcut closes window.
- **Dependencies:** GTK4/libadwaita template system, translatable strings.
- **Integration role:** Bound to `AccountDialog` class fields/callbacks in `accountdialog.c`.
- **Risks:** Entry title order (`Name` then `Username`) may be semantically confusing if backend expects fixed mapping.
- **Study notes:** Useful for UX audits and localization checks.

## `sources/desktop/xdg-desktop-portal-gnome/src/appchooser.c`
- **Purpose:** Implements AppChooser portal methods (`ChooseApplication`, `UpdateChoices`) with custom dialog.
- **Key symbols/config:** `AppDialogHandle`; global `handles` map keyed by request id for live updates; response includes `"choice"` (desktop id sans `.desktop`).
- **Dependencies:** `AppChooserDialog`, `Request`, `gxdp`, generated `xdp_impl_app_chooser_*`.
- **Integration role:** Creates/export requests, allows incremental choice updates through second D-Bus method.
- **Risks:** `g_strndup(desktop_id, strlen(...) - strlen(".desktop"))` assumes suffix exists; global handle table lifecycle depends on proper close paths.
- **Study notes:** `handle_close` sends response `2` and also completes request close call.

## `sources/desktop/xdg-desktop-portal-gnome/src/appchooser.h`
- **Purpose:** Init declaration for app chooser portal.
- **Key symbols/config:** `app_chooser_init(...)`.
- **Dependencies:** `gio`.
- **Integration role:** Startup hook.
- **Risks:** None in header.
- **Study notes:** Minimal.

## `sources/desktop/xdg-desktop-portal-gnome/src/appchooserdialog.c`
- **Purpose:** UI logic for app selection list, empty-state fallback, and optional “more” expansion.
- **Key symbols/config:** `INITIAL_LIST_SIZE=3`; `shorten_location()` ellipsizes prefix; `ensure_default_in_initial_list()` may swap default into first slice; `"close"` signal emits selected `GAppInfo`.
- **Dependencies:** GTK4/libadwaita, `AppChooserRow`, desktop app info, subprocess launch of `gnome-software`.
- **Integration role:** Encapsulates selection UX used by `appchooser.c`.
- **Risks:** No null-check after `g_desktop_app_info_new`; gesture-based “more” handling adds input complexity; update path mutates choices array manually.
- **Study notes:** Handles both list and no-app-installed states, with content-type-aware copy.

## `sources/desktop/xdg-desktop-portal-gnome/src/appchooserdialog.h`
- **Purpose:** Declares chooser dialog type and API.
- **Key symbols/config:** `app_chooser_dialog_new`, `app_chooser_dialog_update_choices`, `app_chooser_dialog_get_info`.
- **Dependencies:** libadwaita.
- **Integration role:** Backend-dialog interface.
- **Risks:** None in header.
- **Study notes:** API exposes dynamic update entrypoint.

## `sources/desktop/xdg-desktop-portal-gnome/src/appchooserdialog.ui`
- **Purpose:** Template for “Open With” UI with list and empty stack pages.
- **Key symbols/config:** `GtkStack` pages `list`/`empty`; `find_software_button`; `_Open` disabled until selection.
- **Dependencies:** GTK4/libadwaita; translation domain.
- **Integration role:** Bound to `AppChooserDialog` class callbacks/children.
- **Risks:** Hardcoded empty description fallback string may diverge from runtime dynamic replacement.
- **Study notes:** Good reference for interaction wiring (row activated/selected signals).

## `sources/desktop/xdg-desktop-portal-gnome/src/appchooserrow.c`
- **Purpose:** Simple row widget representing one candidate app.
- **Key symbols/config:** stores `GAppInfo`; `app_chooser_row_new()` sets icon/name; fallback icon `application-x-executable`.
- **Dependencies:** GTK4, GIO `GAppInfo`.
- **Integration role:** Used by chooser dialog list.
- **Risks:** `selected` field exists but not used for state persistence; `app_chooser_row_set_selected()` only toggles opacity.
- **Study notes:** Lightweight view-model wrapper.

## `sources/desktop/xdg-desktop-portal-gnome/src/appchooserrow.h`
- **Purpose:** Declares `AppChooserRow` type and accessors.
- **Key symbols/config:** custom type macros, `app_chooser_row_get_info`.
- **Dependencies:** GTK.
- **Integration role:** Public API for dialog module.
- **Risks:** Manual macros instead of modern `G_DECLARE_*` style.
- **Study notes:** Legacy-style type declaration.

## `sources/desktop/xdg-desktop-portal-gnome/src/appchooserrow.ui`
- **Purpose:** Row template: icon, label, checkmark.
- **Key symbols/config:** fixed margins; name label ellipsize/end width chars.
- **Dependencies:** GTK4.
- **Integration role:** Presentation for `AppChooserRow`.
- **Risks:** Fixed character limits may truncate localized app names.
- **Study notes:** Visual-only template.

## `sources/desktop/xdg-desktop-portal-gnome/src/background.c`
- **Purpose:** Implements Background portal methods: app state query, background notification result, and autostart enable/disable.
- **Key symbols/config:** `AppState` enum (`BACKGROUND/RUNNING/ACTIVE`); cached `app_state`; `flatpak_quote_argv()`; autostart key `X-XDPG-Autostart`; supports `AUTOSTART_FLAGS_ACTIVATABLE`.
- **Dependencies:** GNOME Shell Introspect D-Bus proxy, `xdp_impl_background_*`, filesystem writes under `~/.config/autostart`.
- **Integration role:** Bridges shell running-app metadata to portal API and emits `RunningApplicationsChanged`.
- **Risks:** NotifyBackground always returns ALLOW-like result field but method completion response is constant `2`; autostart file write path has limited validation and no atomic temp-write.
- **Study notes:** `compare_app_states()` only treats transitions to/from BACKGROUND as meaningful change.

## `sources/desktop/xdg-desktop-portal-gnome/src/background.h`
- **Purpose:** Background portal init declaration.
- **Key symbols/config:** `background_init(...)`.
- **Dependencies:** `gio`.
- **Integration role:** Startup registration.
- **Risks:** None in header.
- **Study notes:** Minimal.

## `sources/desktop/xdg-desktop-portal-gnome/src/clipboard.c`
- **Purpose:** Implements Clipboard portal over remote desktop sessions; forwards clipboard ownership/transfer and data pipes to Mutter RemoteDesktop.
- **Key symbols/config:** handlers for `RequestClipboard`, `SetSelection`, `SelectionWrite`, `SelectionWriteDone`, `SelectionRead`; signal translation between portal keys (`mime_types`, `session_is_owner`) and mutter keys (`mime-types`, `session-is-owner`).
- **Dependencies:** session registry (`lookup_session`), `RemoteDesktopSession` helpers, Mutter RemoteDesktop D-Bus proxies, FD passing via `GUnixFDList`.
- **Integration role:** Conditionally exports clipboard portal only when `org.gnome.Mutter.RemoteDesktop` appears.
- **Risks:** Strong dependence on session type checks and runtime service availability; FD handoff paths are error-prone; many sync D-Bus calls can block.
- **Study notes:** Good example of interface-shim code translating option schemas and file-descriptor IPC.

## `sources/desktop/xdg-desktop-portal-gnome/src/clipboard.h`
- **Purpose:** Clipboard portal init declaration.
- **Key symbols/config:** `clipboard_init(...)`.
- **Dependencies:** gio/glib.
- **Integration role:** Startup entrypoint.
- **Risks:** None in header.
- **Study notes:** Minimal.

## `sources/desktop/xdg-desktop-portal-gnome/src/displaystatetracker.c`
- **Purpose:** Tracks monitor/logical monitor topology from Mutter DisplayConfig and emits local `monitors-changed`.
- **Key symbols/config:** `Monitor`, `LogicalMonitor`, `MonitorIllustration`; singleton `display_state_tracker_get()`; `layout-mode` affects scale math; connectors used as keys.
- **Dependencies:** Mutter DisplayConfig D-Bus proxy, GLib collections/variants, graphene rect.
- **Integration role:** Shared state provider for modules needing monitor geometry/labels/order.
- **Risks:** Assumes monitor lookup by connector always succeeds (`g_assert`); some list ordering logic is manual; async update races handled by cancellable but still complex.
- **Study notes:** Virtual/unknown monitor matching uses connector-only fallback to avoid non-unique vendor/product/serial triples.

## `sources/desktop/xdg-desktop-portal-gnome/src/displaystatetracker.h`
- **Purpose:** Public API for monitor/logical monitor inspection.
- **Key symbols/config:** opaque `Monitor`/`LogicalMonitor`; getters; `MonitorIllustration`.
- **Dependencies:** GTK/glib-object.
- **Integration role:** Consumer-facing read API over tracker internals.
- **Risks:** Returns internal `GList*`/pointers; caller must treat as borrowed.
- **Study notes:** Emphasizes representation APIs over mutable access.

## `sources/desktop/xdg-desktop-portal-gnome/src/dynamic-launcher.c`
- **Purpose:** Implements DynamicLauncher portal (`PrepareInstall`, `RequestInstallToken`) with a confirmation dialog for app/webapp creation.
- **Key symbols/config:** `DynamicLauncherType` enum; `InstallDialogHandle`; option handling (`modal`, `editable_name`, `editable_icon` parsed but icon editing not implemented); response code `3` used when accepted with empty name.
- **Dependencies:** GTK4, GIO icon deserialize/load, `Request`, `gxdp`, generated `xdp_impl_dynamic_launcher_*`.
- **Integration role:** Frontend gate before launcher install; token issuance allowlisted to GNOME Software app ids.
- **Risks:** Hardcoded allowlist for token requests; `editable_icon` ignored (`FIXME`); icon decode failures abort with generic failure response.
- **Study notes:** Returns icon variant back verbatim from input (`handle->icon_v`) instead of transformed data.

## `sources/desktop/xdg-desktop-portal-gnome/src/dynamic-launcher.h`
- **Purpose:** Init declaration for dynamic launcher portal.
- **Key symbols/config:** `dynamic_launcher_init(...)`.
- **Dependencies:** gio.
- **Integration role:** Startup registration.
- **Risks:** None in header.
- **Study notes:** Minimal.

## `sources/desktop/xdg-desktop-portal-gnome/src/fc-monitor.c`
- **Purpose:** Monitors fontconfig config/font dirs and triggers cache reinit with debounce/restart logic; emits `updated`.
- **Key symbols/config:** `UpdateState` (`IDLE/PENDING/RUNNING/RESTART`); timeout `1000ms`; async update via `GTask` thread and `FcInitReinitialize`.
- **Dependencies:** fontconfig, GFileMonitor, GLib async/threading.
- **Integration role:** Utility component (copied from gnome-settings-daemon) likely used to refresh font-dependent features.
- **Risks:** Threaded fontconfig reinit concurrency assumptions; many file monitor events can churn state machine.
- **Study notes:** On successful update it restarts all monitors to pick up changed path sets.

## `sources/desktop/xdg-desktop-portal-gnome/src/fc-monitor.h`
- **Purpose:** Type/API declaration for fontconfig monitor utility.
- **Key symbols/config:** `FcMonitor` final type, `start/stop`.
- **Dependencies:** glib-object.
- **Integration role:** Internal reusable watcher API.
- **Risks:** GPL-licensed copied component; keep-in-sync note matters for maintenance.
- **Study notes:** Small and self-contained.

## `sources/desktop/xdg-desktop-portal-gnome/src/filechooser.c`
- **Purpose:** Implements FileChooser portal by delegating to Nautilus’ portal backend and adding per-app last-folder persistence.
- **Key symbols/config:** `delegate` proxy to `org.gnome.Nautilus`; GSettings schema/path (`org.gnome.portal.filechooser`, `/org/gnome/portal/filechooser/<app>/`); methods `OpenFile/SaveFile/SaveFiles`.
- **Dependencies:** generated `xdp_impl_file_chooser_*`, `Request`, GSettings, GtkRecentManager, Nautilus D-Bus impl.
- **Integration role:** Acts as broker layer: restores `current_folder`, saves last native folder after success, forwards close to delegated request object path.
- **Risks:** Assumes delegated backend speaks same interface/version; close forwarding depends on request object existing on Nautilus; only native paths persisted.
- **Study notes:** `delegate_response()` always uses `call_open_file_finish` for all delegated calls, relying on generated API compatibility.

## `sources/desktop/xdg-desktop-portal-gnome/src/filechooser.h`
- **Purpose:** File chooser init declaration.
- **Key symbols/config:** `file_chooser_init(...)`.
- **Dependencies:** gio.
- **Integration role:** Startup hook.
- **Risks:** None in header.
- **Study notes:** Minimal.

## `sources/desktop/xdg-desktop-portal-gnome/src/globalshortcuts.c`
- **Purpose:** Implements GlobalShortcuts portal session lifecycle, binding/listing/rebinding, and shell accelerator event propagation.
- **Key symbols/config:** custom `GlobalShortcutsSession` subclass of `Session`; shortcut model (`Shortcut`, `Accelerator`); trigger translation `CTRL/SHIFT/ALT/NUM/LOGO -> <...>`; shell accelerator flags include `META_KEY_BINDING_TRIGGER_RELEASE`.
- **Dependencies:** GNOME Shell D-Bus (`Grab/ UngrabAccelerators` + activation signals), GNOME Settings GlobalShortcutsProvider, request/session framework, generated `xdp_impl_global_shortcuts_*`.
- **Integration role:** Broker between portal clients and GNOME stack; exports extra rebind interface at `/org/gnome/globalshortcuts`.
- **Risks:** Complex async/cancellation choreography; potential leaks (`mapped_accelerators` ptr array not explicitly freed in handle free); session-bound state mutations are delicate under rebind.
- **Study notes:** `create_session` response includes `session_id`; shortcut activation emits portal events with optional `activation_token`.

## `sources/desktop/xdg-desktop-portal-gnome/src/globalshortcuts.h`
- **Purpose:** Global shortcuts init declaration.
- **Key symbols/config:** `global_shortcuts_init(...)`.
- **Dependencies:** gio.
- **Integration role:** Startup registration.
- **Risks:** None in header.
- **Study notes:** Minimal.

## `sources/desktop/xdg-desktop-portal-gnome/src/gnomeinputcapture.c`
- **Purpose:** Wrapper over Mutter InputCapture D-Bus API, exposing session object operations and signals to higher-level portal code.
- **Key symbols/config:** `GnomeInputCapture` watches bus name; `GnomeInputCaptureSession` stores `serial`; methods for `enable/disable/get_zones/add_barrier/clear_barriers/release/connect_to_eis/close`; signals (`zones-changed`, `activated`, `deactivated`, `disabled`, `closed`).
- **Dependencies:** generated `shell-dbus` proxies for `org.gnome.Mutter.InputCapture`, GLib object/signal framework.
- **Integration role:** Backend adapter likely used by input-capture portal implementation.
- **Risks:** Name-watch lifetime cleanup not shown (no finalize unwatch in snippet); sync calls can block; barrier/zones serial coupling can desync if caller misorders operations.
- **Study notes:** `connect_to_eis` is FD-passing path for event injection/streaming integration.

## `sources/desktop/xdg-desktop-portal-gnome/src/gnomeinputcapture.h`
- **Purpose:** Public wrapper API for input-capture backend/session operations.
- **Key symbols/config:** creation/get-capabilities/session control methods and EIS connection call.
- **Dependencies:** glib/gio; includes `screencast.h` for shared types.
- **Integration role:** Interface boundary for portal modules consuming input capture.
- **Risks:** API returns raw lists/FD artifacts; caller ownership discipline required.
- **Study notes:** Mirrors mutter concepts closely.

## `sources/desktop/xdg-desktop-portal-gnome/src/gnomescreencast.c`
- **Purpose:** Wrapper over Mutter ScreenCast D-Bus API: create session, record monitor/window/virtual streams, track PipeWire node readiness, surface stream metadata.
- **Key symbols/config:** `GnomeScreenCast`, `GnomeScreenCastSession`, `GnomeScreenCastStream`; readiness signals (`stream ready`, `session ready` when all node IDs received); cursor mode mapping to mutter enum values.
- **Dependencies:** generated Mutter screencast proxies, `screencast.h` selection/source types, shell window/monitor abstractions.
- **Integration role:** Core backend used by screencast/remote-desktop portal flows to produce stream descriptors and PipeWire node IDs.
- **Risks:** Many sync D-Bus calls; stream parameter availability not guaranteed (warn-only); no explicit name-watch teardown visible in snippet.
- **Study notes:** `gnome_screen_cast_session_add_stream_properties()` builds portal-facing stream tuples `(pipewire_node_id, a{sv})` including optional position/size/mapping.

## `sources/desktop/xdg-desktop-portal-gnome/src/gnomescreencast.h`
- **Purpose:** Public API for screencast wrapper/session management.
- **Key symbols/config:** session create/start/stop/record; stream property export; API version getter.
- **Dependencies:** glib/gio, shared screencast types.
- **Integration role:** Consumed by screencast-related portal modules.
- **Risks:** Caller must handle async readiness signals vs immediate method success.
- **Study notes:** Header intentionally hides struct internals; signal-driven flow lives in `.c`.

