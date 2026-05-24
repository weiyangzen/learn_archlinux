# Research: sources/desktop/xdg-desktop-portal-gtk/src/externalwindow-wayland.h

Source group: `group-017672-8e614a7a25cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/xdg-desktop-portal-gtk/src/access.c`
- Purpose: Implements `org.freedesktop.impl.portal.Access` dialog flow and returns allow/deny/cancel plus optional choice values.
- Important symbols/configuration: `AccessDialogHandle`, `handle_access_dialog()`, `send_response()`, `add_choice()`, response mapping (`0` grant, `1` cancel, `2` closed/error); parses options like `modal`, `deny_label`, `grant_label`, `icon`, `choices`.
- Dependencies: GTK dialog widgets, GDBus skeleton `XdpImplAccess`, `Request`, `ExternalWindow`, GLib `GVariant`.
- Integration role: Exports a request object, parents dialog to external app window (X11/Wayland abstraction), completes portal D-Bus method with response/options.
- Risks and study notes: Uses `GtkMessageDialog` with alignment hacks; choice serialization depends on string keys (`id:option`); ensure request unexport paths are always hit to avoid leaked exported objects.

### `sources/desktop/xdg-desktop-portal-gtk/src/access.h`
- Purpose: Public init entrypoint declaration for Access portal backend.
- Important symbols/configuration: `gboolean access_init (GDBusConnection *bus, GError **error);`.
- Dependencies: `gio/gio.h`.
- Integration role: Called by main service startup to register Access interface.
- Risks and study notes: Minimal header; behavior entirely in `access.c`.

### `sources/desktop/xdg-desktop-portal-gtk/src/account.c`
- Purpose: Implements account information sharing portal (`GetUserInformation`) with confirmation dialog.
- Important symbols/configuration: `AccountDialogHandle`, `handle_get_user_information()`, `account_dialog_done()`, async close path via `handle-close`; static `OrgFreedesktopAccountsUser *user` proxy.
- Dependencies: AccountsService D-Bus proxy, custom `AccountDialog`, `Request`, `ExternalWindow`, GTK.
- Integration role: Reads current user fields from AccountsService, shows editable/confirm UI, returns `id/name/image` variant fields.
- Risks and study notes: Global `user` proxy assumes successful `account_init()`; icon URI conversion may return `NULL`; response-code semantics match other portals (`0/1/2`).

### `sources/desktop/xdg-desktop-portal-gtk/src/account.h`
- Purpose: Declares account portal initializer.
- Important symbols/configuration: `account_init(...)`.
- Dependencies: `gio/gio.h`.
- Integration role: Startup registration hook.
- Risks and study notes: No local policy surface in header.

### `sources/desktop/xdg-desktop-portal-gtk/src/accountdialog.c`
- Purpose: Defines `AccountDialog` GTK template-backed window for reviewing/editing shared account data.
- Important symbols/configuration: GObject type `AccountDialog`; custom signal `done(response, user_name, real_name, icon_file)`; callbacks `button_clicked`, `image_button_clicked`, `override_button_clicked`.
- Dependencies: GTK template resource, `GDesktopAppInfo` for app display name, GdkPixbuf for avatar loading.
- Integration role: Used by `account.c` to collect final user-approved values.
- Risks and study notes: `g_desktop_app_info_new()` may fail yet code calls `g_app_info_get_display_name(info)`; image loading errors are warning-only; edit-vs-readonly state managed by stacks.

### `sources/desktop/xdg-desktop-portal-gtk/src/accountdialog.h`
- Purpose: Public type/macros and constructor for `AccountDialog`.
- Important symbols/configuration: `ACCOUNT_TYPE_DIALOG`, `account_dialog_new(...)`; declares getters that are not implemented/used here.
- Dependencies: GTK.
- Integration role: Consumed by account backend.
- Risks and study notes: Header/API drift risk because declared getters are absent in provided source.

### `sources/desktop/xdg-desktop-portal-gtk/src/accountdialog.ui`
- Purpose: GTK template defining account-share dialog layout and signals.
- Important symbols/configuration: Template class `AccountDialog`; stacks `name_stack/fullname_stack/image_stack`; `override_button` switches to edit mode; titlebar actions `_Cancel`/`_Share`.
- Dependencies: GTK 3.22 template system, translated strings.
- Integration role: Bound in `account_dialog_class_init()` and used at runtime via template children/callbacks.
- Risks and study notes: UX/state logic depends on widget IDs matching C bindings; no validation constraints in UI itself.

### `sources/desktop/xdg-desktop-portal-gtk/src/appchooser.c`
- Purpose: Implements app chooser portal (`ChooseApplication`, `UpdateChoices`).
- Important symbols/configuration: `AppDialogHandle`, global `handles` map by request id, `handle_choose_application()`, `handle_update_choices()`.
- Dependencies: `AppChooserDialog`, `Request`, `ExternalWindow`, D-Bus skeleton `XdpImplAppChooser`.
- Integration role: Creates chooser dialog from app IDs and options (`last_choice`, `content_type`, `filename/uri`), returns selected desktop-id stem.
- Risks and study notes: Strips `.desktop` suffix by length subtraction; assumes chosen `GAppInfo` has valid id ending with `.desktop`.

### `sources/desktop/xdg-desktop-portal-gtk/src/appchooser.h`
- Purpose: Declares app chooser portal init.
- Important symbols/configuration: `app_chooser_init(...)`.
- Dependencies: GIO.
- Integration role: Service startup hook.
- Risks and study notes: None beyond init failure handling in caller.

### `sources/desktop/xdg-desktop-portal-gtk/src/appchooserdialog.c`
- Purpose: Implements chooser UI behavior for app selection, “more” expansion, empty state, and “find in software”.
- Important symbols/configuration: `AppChooserDialog` type, `CLOSE` action signal, constants `LOCATION_MAX_LENGTH`, `INITIAL_LIST_SIZE`, `ensure_default_in_initial_list()`, `app_chooser_dialog_update_choices()`.
- Dependencies: GTK template, `AppChooserRow`, `GDesktopAppInfo`, launches `gnome-software`.
- Integration role: UI component used by portal method handlers; encapsulates selection and dynamic updates.
- Risks and study notes: Potential null `GAppInfo` rows if desktop file missing; “find software” hard-depends on `gnome-software` binary; mutable `choices` ordering side-effect in default selection helper.

### `sources/desktop/xdg-desktop-portal-gtk/src/appchooserdialog.h`
- Purpose: API for app chooser dialog object.
- Important symbols/configuration: constructor, update function, getter for selected `GAppInfo`.
- Dependencies: GTK/GIO types.
- Integration role: Used by `appchooser.c` and test app.
- Risks and study notes: No ownership annotations; callers must follow GTK ref semantics.

### `sources/desktop/xdg-desktop-portal-gtk/src/appchooserdialog.ui`
- Purpose: Template for app chooser window with list and empty-state stack pages.
- Important symbols/configuration: IDs `list`, `open_button`, `find_software_button`, `stack`, signal hookups (`row_activated`, `row_selected`, etc.).
- Dependencies: GTK template, translatable labels.
- Integration role: Visual structure backing `AppChooserDialog`.
- Risks and study notes: Static text and layout control fallback behavior; correctness depends on template-child binding IDs.

### `sources/desktop/xdg-desktop-portal-gtk/src/appchooserrow.c`
- Purpose: Implements one app row widget in chooser list.
- Important symbols/configuration: `AppChooserRow` type, stored `GAppInfo *info`, `app_chooser_row_new()`, `app_chooser_row_get_info()`.
- Dependencies: GTK template, `GAppInfo`/`GIcon`.
- Integration role: Created by `appchooserdialog.c` for each candidate app.
- Risks and study notes: `app_chooser_row_set_selected()` toggles check icon opacity but selection UI currently mostly relies on list selection state.

### `sources/desktop/xdg-desktop-portal-gtk/src/appchooserrow.h`
- Purpose: Row widget API declarations and type macros.
- Important symbols/configuration: `APP_TYPE_CHOOSER_ROW`, ctor/getter/set_selected.
- Dependencies: GTK.
- Integration role: Consumed by chooser dialog.
- Risks and study notes: Straightforward wrapper API.

### `sources/desktop/xdg-desktop-portal-gtk/src/appchooserrow.ui`
- Purpose: Template for single app row (icon, name, selected checkmark).
- Important symbols/configuration: IDs `icon`, `name`, `check`; ellipsized name width.
- Dependencies: GTK template.
- Integration role: Bound by `appchooserrow.c`.
- Risks and study notes: Fixed width-chars may truncate long localized names.

### `sources/desktop/xdg-desktop-portal-gtk/src/dynamic-launcher.c`
- Purpose: Implements DynamicLauncher portal (`PrepareInstall`, `RequestInstallToken`) for app/webapp launcher creation prompts.
- Important symbols/configuration: `InstallDialogHandle`, launcher type enum (`APPLICATION`, `WEBAPP`), `handle_prepare_install()`, allowlist in `handle_request_install_token()`.
- Dependencies: GTK dialog primitives, GIO icon deserialize/load pipeline (`GBytesIcon` path), `Request`, `ExternalWindow`.
- Integration role: Validates icon payload and user-provided name; returns chosen name/icon variant when approved.
- Risks and study notes: `editable_icon` option is TODO/not implemented; strict requirement for bytes-backed icon can reject other icon kinds; allowlist is hardcoded fallback policy.

### `sources/desktop/xdg-desktop-portal-gtk/src/dynamic-launcher.h`
- Purpose: Declares dynamic launcher init entrypoint.
- Important symbols/configuration: `dynamic_launcher_init(...)`.
- Dependencies: GIO.
- Integration role: startup interface registration.
- Risks and study notes: None in header.

### `sources/desktop/xdg-desktop-portal-gtk/src/email.c`
- Purpose: Implements ComposeEmail portal by building `mailto:` URI and launching default mail handler.
- Important symbols/configuration: `compose_mail_mailto()`, `compose_mail()`, `handle_compose_email()`; supports `address/addresses`, `cc`, `bcc`, `subject`, `body`, `attachments`.
- Dependencies: GIO `GAppInfo` URI launching, `Request` creation (not exported/async).
- Integration role: Thin adapter from portal options to system mailto handler behavior.
- Risks and study notes: Attachments passed as repeated `attachment=` query items (client compatibility varies); no robust URI encoding for addresses/attachments; method ignores `arg_parent_window`.

### `sources/desktop/xdg-desktop-portal-gtk/src/email.h`
- Purpose: Declares email portal init.
- Important symbols/configuration: `email_init(...)`.
- Dependencies: GIO.
- Integration role: startup registration hook.
- Risks and study notes: Minimal.

### `sources/desktop/xdg-desktop-portal-gtk/src/externalwindow-wayland.c`
- Purpose: Wayland-specific `ExternalWindow` subclass for transient parenting using exported handle strings.
- Important symbols/configuration: `ExternalWindowWayland`, `get_wayland_display()`, `external_window_wayland_set_parent_of()` using `gdk_wayland_window_set_transient_for_exported`.
- Dependencies: GDK Wayland backend.
- Integration role: Allows portal dialogs to be transient for sandbox app windows on Wayland.
- Risks and study notes: Global display opened with temporary backend restriction; failure path logs and degrades to unparented dialogs.

### `sources/desktop/xdg-desktop-portal-gtk/src/externalwindow-wayland.h`
- Purpose: Type/API declarations for Wayland external window wrapper.
- Important symbols/configuration: type macros and `external_window_wayland_new(handle_str)`.
- Dependencies: base `externalwindow.h`.
- Integration role: Selected indirectly by handle prefix parser.
- Risks and study notes: None beyond runtime backend availability.

### `sources/desktop/xdg-desktop-portal-gtk/src/externalwindow-x11.c`
- Purpose: X11-specific `ExternalWindow` subclass for transient parenting to foreign XID.
- Important symbols/configuration: `ExternalWindowX11`, `external_window_x11_new()`, parses hex XID with `strtol`, sets transient via `gdk_window_set_transient_for`.
- Dependencies: GDK X11 backend.
- Integration role: Parenting portal dialogs to requester window on X11.
- Risks and study notes: Converts XID to `int`; possible truncation on some platforms; invalid handles log and skip parenting.

### `sources/desktop/xdg-desktop-portal-gtk/src/externalwindow-x11.h`
- Purpose: X11 external window declarations.
- Important symbols/configuration: type macros, constructor; declares `external_window_get_type()` (likely intended base type ref).
- Dependencies: base externalwindow API.
- Integration role: included by `externalwindow.c` when X11 enabled.
- Risks and study notes: Header has slightly odd declaration naming overlap; verify compile warnings in strict modes.

### `sources/desktop/xdg-desktop-portal-gtk/src/externalwindow.c`
- Purpose: Base `ExternalWindow` abstraction and parser for parent-handle strings.
- Important symbols/configuration: `create_external_window_from_handle()` recognizes `x11:` and `wayland:` prefixes; virtual `set_parent_of`; construct-only `display` property.
- Dependencies: Optional backend subclasses via `HAVE_GTK_X11` / `HAVE_GTK_WAYLAND`.
- Integration role: Shared helper used by most dialog portals for cross-backend parent association.
- Risks and study notes: Unknown/unsupported handle prefixes only warn; calling code must handle `NULL` parent object safely.

### `sources/desktop/xdg-desktop-portal-gtk/src/externalwindow.h`
- Purpose: Base class declaration for external parent window abstraction.
- Important symbols/configuration: class vfunc `set_parent_of`, factory `create_external_window_from_handle`, display getter.
- Dependencies: GTK/GObject.
- Integration role: Cross-module interface consumed by dialog-producing portals.
- Risks and study notes: Uses legacy `G_TYPE_INSTANCE_GET_CLASS` macro style.

### `sources/desktop/xdg-desktop-portal-gtk/src/fc-monitor.c`
- Purpose: Monitors fontconfig inputs and emits `updated` when cache reinit is needed/completed.
- Important symbols/configuration: `FcMonitor` state machine (`UPDATE_*`), 1s debounce timeout, async thread `fontconfig_cache_update_thread()`.
- Dependencies: Fontconfig (`FcConfig*`), GIO file monitors, GLib tasks.
- Integration role: Used by Settings portal to expose `org.gnome.fontconfig` serial changes.
- Risks and study notes: Copied from gnome-settings-daemon; sync drift risk; monitor restarts on successful updates to track path set changes.

### `sources/desktop/xdg-desktop-portal-gtk/src/fc-monitor.h`
- Purpose: Public final-type declaration for fontconfig monitor utility.
- Important symbols/configuration: `FcMonitor`, `fc_monitor_start/stop`.
- Dependencies: GObject.
- Integration role: Consumed by `settings.c`.
- Risks and study notes: File explicitly marked “keep in sync” with upstream source.

### `sources/desktop/xdg-desktop-portal-gtk/src/fdonotification.c`
- Purpose: Adapter to `org.freedesktop.Notifications` backend for portal notifications, action dispatch, and removal.
- Important symbols/configuration: `FdoNotification` struct/list, signal subscriber `notify_signal()`, `call_notify()`, `urgency_from_priority()`.
- Dependencies: D-Bus, GIO actions detailed-name parsing, GIcon deserialization, GdkPixbuf conversion for image-data hint.
- Integration role: Backend used by `notification.c`; tracks mapping between portal IDs and backend numeric IDs.
- Risks and study notes: Global list lifecycle is stateful; action name rewriting for `"default"` avoids collision; first backend failure logs once then drops notification.

### `sources/desktop/xdg-desktop-portal-gtk/src/fdonotification.h`
- Purpose: API for adding/removing fdo notifications and action callback signature.
- Important symbols/configuration: `ActivateAction` typedef, `fdo_add_notification()`, `fdo_remove_notification()`.
- Dependencies: GIO/GVariant.
- Integration role: called by portal notification interface implementation.
- Risks and study notes: Caller is responsible for stable callback/data contract.

### `sources/desktop/xdg-desktop-portal-gtk/src/filechooser.c`
- Purpose: Implements OpenFile/SaveFile/SaveFiles portals with GTK file chooser dialogs and option/result marshalling.
- Important symbols/configuration: `FileDialogHandle`; `handle_open()` multiplexer by method name; choice serialization (`a(ssa(ss)s)`), filter conversion helpers, read-only toggle (`writable` result inversion).
- Dependencies: GTK file chooser, `Request`, `ExternalWindow`, `gtkbackports` for filter variant conversions.
- Integration role: Central user file-selection portal backend; returns URIs, current filter, choices, writable flag.
- Risks and study notes: `SaveFiles` unique-name logic is simplistic (split on first dot); current-filter matching by filter name is heuristic; many mode branches require careful regression testing.

### `sources/desktop/xdg-desktop-portal-gtk/src/filechooser.h`
- Purpose: Declares file chooser portal init.
- Important symbols/configuration: `file_chooser_init(...)`.
- Dependencies: GIO.
- Integration role: startup registration.
- Risks and study notes: none in header.

### `sources/desktop/xdg-desktop-portal-gtk/src/gtkbackports.c`
- Purpose: Backports GTK APIs for older GTK (<3.22), mostly variant serialization helpers for print/file-filter data.
- Important symbols/configuration: guarded by `#if !GTK_CHECK_VERSION(3,22,0)`; functions `gtk_file_filter_to_gvariant/new_from_gvariant`, print settings/page setup conversion, `gtk_print_job_set_source_fd`.
- Dependencies: Internal GTK struct layout assumptions for old versions, GVariant, gtkunixprint.
- Integration role: Lets newer portal protocol fields work against older GTK runtime/dev headers.
- Risks and study notes: High fragility due to private-struct replication; keep only for legacy build targets; behavior diverges if upstream GTK internals change.

### `sources/desktop/xdg-desktop-portal-gtk/src/gtkbackports.h`
- Purpose: Declarations for optional backport helpers.
- Important symbols/configuration: same API guarded under GTK version check.
- Dependencies: GTK + `gtkunixprint.h`.
- Integration role: included where variant conversion/FD print source is needed.
- Risks and study notes: Callers must compile under same version guard expectations.

### `sources/desktop/xdg-desktop-portal-gtk/src/inhibit.c`
- Purpose: Implements inhibit portal plus monitor sessions for screen/session state notifications.
- Important symbols/configuration: GNOME path (`org.gnome.SessionManager` + ScreenSaver) and fallback fdo screensaver path; `InhibitSession` subtype; session state machine (`RUNNING/QUERY_END/ENDING`) and query-end timeout logic.
- Dependencies: Generated shell D-Bus proxies, `Session` base class, `Request`.
- Integration role: Handles inhibit/uninhibit request lifecycles and emits `StateChanged` for monitor sessions.
- Risks and study notes: Many globals and dual-backend branches increase complexity; close-before-cookie race handled via deferred flag; fallback only supports `INHIBIT_IDLE`.

### `sources/desktop/xdg-desktop-portal-gtk/src/inhibit.h`
- Purpose: Declares inhibit portal init.
- Important symbols/configuration: `inhibit_init(...)`.
- Dependencies: GIO.
- Integration role: startup registration.
- Risks and study notes: behavior defined entirely in `inhibit.c`.

### `sources/desktop/xdg-desktop-portal-gtk/src/lockdown.c`
- Purpose: Exposes lockdown/privacy policy values via portal properties bound to GSettings.
- Important symbols/configuration: GSettings objects for `org.gnome.desktop.lockdown`, `org.gnome.system.location`, `org.gnome.desktop.privacy`; schema key existence checks for optional privacy toggles.
- Dependencies: GSettings schemas, D-Bus skeleton `XdpImplLockdown`.
- Integration role: Read-only policy reflection service for clients.
- Risks and study notes: Assumes privacy schema lookup succeeds before key checks; key availability varies by platform/schema version.

### `sources/desktop/xdg-desktop-portal-gtk/src/lockdown.h`
- Purpose: Declares lockdown portal init.
- Important symbols/configuration: `lockdown_init(...)`.
- Dependencies: GIO.
- Integration role: startup hook.
- Risks and study notes: none.

### `sources/desktop/xdg-desktop-portal-gtk/src/meson.build`
- Purpose: Build graph for portal executable, optional feature sources, generated DBus code/resources, and test app chooser binary.
- Important symbols/configuration: feature toggles (`wallpaper`, `settings`, `appchooser`, `lockdown`), compile defines (`BUILD_*`, `LOCALEDIR`), conditional backend sources (`externalwindow-x11/wayland`), `gnome.gdbus_codegen`.
- Dependencies: GTK, GIO, optional `fontconfig`, `gsettings-desktop-schemas`, `gnome-desktop-3.0`.
- Integration role: Controls which portal modules are compiled and exported in final binary.
- Risks and study notes: Feature-option combinations can change available D-Bus interfaces at build time; keep source lists aligned with init calls in main program.

### `sources/desktop/xdg-desktop-portal-gtk/src/notification.c`
- Purpose: Implements portal Notification interface entrypoints and action activation bridge.
- Important symbols/configuration: `handle_add_notification()`, `handle_remove_notification()`, `activate_action()`; `app_path_for_id()` object-path mapping.
- Dependencies: `fdonotification` backend, D-Bus calls to app `org.freedesktop.Application`.
- Integration role: Front door for portal notifications; relays clicks/actions to application D-Bus methods and emits `ActionInvoked` in non-`app.` case.
- Risks and study notes: Object-path transformation must match app bus-object conventions; activation token compatibility handled for both `desktop-startup-id` and `activation-token`.

### `sources/desktop/xdg-desktop-portal-gtk/src/notification.h`
- Purpose: Declares notification portal init.
- Important symbols/configuration: `notification_init(...)`.
- Dependencies: GIO.
- Integration role: startup registration.
- Risks and study notes: none.

### `sources/desktop/xdg-desktop-portal-gtk/src/print.c`
- Purpose: Implements PreparePrint and Print portals with GTK print dialog, tokenized two-step print params, and optional preview.
- Important symbols/configuration: `PrintParams` cache keyed by random token (5-min timeout), `PrintDialogHandle`, `handle_prepare_print()`, `handle_print()`, `print_capabilities_from_options()`.
- Dependencies: GTK Unix print APIs, FD passing (`GUnixFDList`), `gtkbackports`, `Request`, `ExternalWindow`, external `evince-previewer`.
- Integration role: Supports both immediate print and deferred print using tokenized settings/page-setup roundtrip.
- Risks and study notes: Relies on external previewer command availability; token cache is in-memory/global; must carefully manage FD lifetime and request unexport on every exit path.

### `sources/desktop/xdg-desktop-portal-gtk/src/print.h`
- Purpose: Declares print portal init.
- Important symbols/configuration: `print_init(...)`.
- Dependencies: GIO.
- Integration role: startup registration.
- Risks and study notes: none.

### `sources/desktop/xdg-desktop-portal-gtk/src/request.c`
- Purpose: Implements generic per-operation `Request` D-Bus skeleton wrapper with close handling and export lifecycle.
- Important symbols/configuration: `Request` type implementing `XdpImplRequest`; `request_export()`, `request_unexport()`, default `handle_close()`.
- Dependencies: generated `xdg-desktop-portal-dbus` types, GDBus interface skeleton APIs.
- Integration role: Shared across multiple portal implementations for cancellable async dialogs/operations.
- Risks and study notes: Manual ref/unref tied to export state; callers must avoid double-unexport/dangling refs.

### `sources/desktop/xdg-desktop-portal-gtk/src/request.h`
- Purpose: Struct/type declarations and API for request object.
- Important symbols/configuration: fields `exported/sender/app_id/id`; constructors/export helpers; autoptr cleanup macro.
- Dependencies: generated portal DBus header.
- Integration role: common contract used by portal modules.
- Risks and study notes: Direct struct field access across modules couples implementations tightly.

### `sources/desktop/xdg-desktop-portal-gtk/src/session.c`
- Purpose: Implements reusable `Session` D-Bus skeleton with global lookup table and close lifecycle.
- Important symbols/configuration: `sessions` hash table keyed by id, `session_export/unexport/close`, interface `handle_close`.
- Dependencies: generated `XdpImplSession` skeleton.
- Integration role: Base for portal monitor-style sessions (e.g., inhibit monitor).
- Risks and study notes: Global table created in class init; API declares `session_new` in header but not implemented here (likely created by subclasses only).

### `sources/desktop/xdg-desktop-portal-gtk/src/session.h`
- Purpose: Session base type declaration with virtual `close` hook.
- Important symbols/configuration: `Session` fields (`exported`, `closed`, `id`), `SessionClass.close`, lookup/export APIs.
- Dependencies: generated DBus skeletons.
- Integration role: inherited by specialized session types.
- Risks and study notes: Exposes internals publicly; subclass correctness depends on honoring base close semantics.

### `sources/desktop/xdg-desktop-portal-gtk/src/settings.c`
- Purpose: Implements Settings portal read/read-all APIs backed by GSettings, plus synthetic namespaces (`org.gnome.fontconfig`, `org.freedesktop.appearance`).
- Important symbols/configuration: `settings` hash of `SettingsBundle`, `namespace_matches()`, `settings_handle_read/_read_all`, change emission callback, `enable_animations` shadow state, `fontconfig_serial`.
- Dependencies: GSettings schemas, `FcMonitor`, D-Bus skeleton `XdpImplSettings`.
- Integration role: Exposes desktop settings and emits `SettingChanged` signals for client reactivity.
- Risks and study notes: Schema/key availability varies across environments; wildcard namespace filtering logic is custom; maintains derived keys (`color-scheme`, `contrast`) from GNOME settings.

### `sources/desktop/xdg-desktop-portal-gtk/src/settings.h`
- Purpose: Declares settings portal initializer.
- Important symbols/configuration: `settings_init(...)`.
- Dependencies: GIO.
- Integration role: startup registration hook.
- Risks and study notes: none.

