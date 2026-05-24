# Research: sources/desktop/gnome-control-center/global-shortcuts-provider/org.gnome.Settings.GlobalShortcutsProvider.service.in

Source group: `group-010015-878d2273fe5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/global-shortcuts-provider/cc-global-shortcut-dialog.blp`
- Purpose: Blueprint UI template for the “Add Keyboard Shortcuts” modal dialog.
- Important symbols/configuration: `template $CcGlobalShortcutDialog: Adw.Window`, `cancel_button` (`action-name: "window.close"`), `add_button` (`clicked => $on_add_button_clicked_cb(template)`), `shortcut_list` (`Adw.PreferencesPage`), `SizeGroup accelerator_size_group`.
- Dependencies: GTK4 + Libadwaita (`using Gtk 4.0; using Adw 1;`), gettext `_()`.
- Integration role: Declares template children/callbacks bound in C via `gtk_widget_class_bind_template_*`; compiled to `.ui` and packed into GResource.
- Risks/study notes: UX text says shortcuts can later be changed in Settings app page; this dialog is explicitly an “offer” flow, not a full editor.

### `sources/desktop/gnome-control-center/global-shortcuts-provider/cc-global-shortcut-dialog.c`
- Purpose: Implements dialog lifecycle, shortcut data transformation, model population, and completion signaling.
- Important symbols/configuration: `CcGlobalShortcutDialog` fields (`manager`, `shortcuts`, `app_shortcuts`, `app_id`, `parent_window_handle`, `has_new_shortcuts`), signal `done(GVariant*)`, construct-only properties `app-id`, `parent-window-handle`, `shortcuts`.
- Dependencies: `CcKeyboardManager`, `CcKeyboardItem`, `cc_keyboard_shortcut_group_new`, `cc_util_app_id_to_display_name`, `gxdp` (`GxdpExternalWindow`), Adwaita/GTK/GIO/GVariant.
- Integration role: Converts portal-provided `a(sa{sv})` shortcut proposals into settings-compatible entries, loads them through keyboard manager, emits `done` with updated shortcuts on success or `NULL` on cancel/close.
- Risks: `preferred_trigger` is read only as `G_VARIANT_TYPE_STRING`, while XML docs mention `s` or `as`; list form may be ignored. New shortcut insertion requires `description`; entries without it are skipped. Output key written is `"shortcuts"` array, while XML comment mentions `"shortcut"` (singular) for results.
- Study notes: `cc_global_shortcut_dialog_present()` auto-accepts without UI if `has_new_shortcuts == FALSE`; this is an optimization and affects caller expectations.

### `sources/desktop/gnome-control-center/global-shortcuts-provider/cc-global-shortcut-dialog.h`
- Purpose: Public API/type declaration for the shortcut dialog.
- Important symbols/configuration: `CC_TYPE_GLOBAL_SHORTCUT_DIALOG`, `cc_global_shortcut_dialog_new(app_id, parent_window, shortcuts)`, `cc_global_shortcut_dialog_present()`.
- Dependencies: `cc-keyboard-manager.h`, Adwaita, GIO.
- Integration role: Used by provider to instantiate/present dialog per incoming D-Bus `BindShortcuts` request.
- Risks/study notes: API is intentionally narrow; completion is signal-based (`done`) rather than synchronous return.

### `sources/desktop/gnome-control-center/global-shortcuts-provider/cc-global-shortcuts-provider.c`
- Purpose: D-Bus-facing provider object that handles shortcut-binding requests and manages dialog-to-invocation mapping.
- Important symbols/configuration: `CcGlobalShortcutsProvider` (`skeleton`, `app`, `dialogs`), `handle_bind_shortcuts`, `handle_dialog_done`, D-Bus register/unregister helpers.
- Dependencies: Generated skeleton `CcSettingsGlobalShortcutsProvider`, GTK application window management, dialog module.
- Integration role: Receives `handle-bind-shortcuts` signal from skeleton, opens dialog, stores pending `GDBusMethodInvocation`, completes or errors invocation when dialog emits `done`.
- Risks: Invalid `app_id` path returns `G_DBUS_METHOD_INVOCATION_UNHANDLED` instead of explicit error reply; behavior depends on skeleton/framework handling. Dialog hash table key destroy uses `gtk_window_destroy`, so lifecycle is tightly coupled to map removal.
- Study notes: `dialogs` maps `dialog -> invocation` to support concurrent requests; completion is asynchronous and one-shot.

### `sources/desktop/gnome-control-center/global-shortcuts-provider/cc-global-shortcuts-provider.h`
- Purpose: Provider object API declaration.
- Important symbols/configuration: `cc_global_shortcuts_provider_new(GtkApplication*)`, `cc_global_shortcuts_provider_dbus_register()`, `..._dbus_unregister()`.
- Dependencies: GIO/GObject, generated D-Bus header include, shell model headers.
- Integration role: Consumed by service app wrapper (`control-center-global-shortcuts-provider.c`).
- Risks/study notes: Header includes shell model but this file’s visible API does not expose it directly; likely historical/common include pattern.

### `sources/desktop/gnome-control-center/global-shortcuts-provider/control-center-global-shortcuts-provider.c`
- Purpose: Executable entrypoint (`main`) and `AdwApplication` wrapper for running provider as a D-Bus service.
- Important symbols/configuration: `CcGlobalShortcutsProviderApp`, `INACTIVITY_TIMEOUT` (60s), `application-id` `org.gnome.Settings.GlobalShortcutsProvider`, `G_APPLICATION_IS_SERVICE`.
- Dependencies: `libgxdp` init (`gxdp_init_gtk`), provider object, GLib application/D-Bus lifecycle.
- Integration role: Bridges `GApplication` D-Bus register/unregister hooks to provider skeleton export/unexport; runs as auto-activatable D-Bus service.
- Risks: Startup failure of `gxdp_init_gtk` hard-fails process. Inactivity timeout hack (`hold/release`) is intentional but brittle-looking if GLib behavior changes.
- Study notes: Singleton app instance (`cc_global_shortcuts_provider_app_get`) avoids multiple service objects in-process.

### `sources/desktop/gnome-control-center/global-shortcuts-provider/control-center-global-shortcuts-provider.h`
- Purpose: App-wrapper type declaration.
- Important symbols/configuration: `CC_TYPE_GLOBAL_SHORTCUTS_PROVIDER_APP`, `cc_global_shortcuts_provider_app_get()`.
- Dependencies: GTK, provider header, shell model include.
- Integration role: Enables typed construction/access of service application object.
- Risks/study notes: Minimal surface; service behavior is mostly in `.c`.

### `sources/desktop/gnome-control-center/global-shortcuts-provider/global-shortcuts-provider.gresource.xml`
- Purpose: Declares runtime resource bundle for this subcomponent.
- Important symbols/configuration: Prefix `/org/gnome/control-center/global-shortcuts-provider`, includes `cc-global-shortcut-dialog.ui` with `xml-stripblanks`.
- Dependencies: Meson `gnome.compile_resources`.
- Integration role: Lets dialog template load via `gtk_widget_class_set_template_from_resource(...)`.
- Risks/study notes: Resource path must stay in sync with hardcoded template path in dialog class init.

### `sources/desktop/gnome-control-center/global-shortcuts-provider/meson.build`
- Purpose: Build/install script for this service binary, UI compilation, resources, and D-Bus code generation.
- Important symbols/configuration: Service file templating (`@libexecdir@`), Blueprint batch compile to `.ui`, `gnome.compile_resources`, `gnome.gdbus_codegen` from `org.gnome.GlobalShortcutsProvider.xml`, executable `gnome-control-center-global-shortcuts-provider`.
- Dependencies: `shell_deps`, `keyboard_panel_dep`, `dependency('libgxdp')`, blueprint compiler, gresource, gdbus-codegen.
- Integration role: Produces deployable D-Bus service in `libexec` and installs `.service` activator in `share/dbus-1/services`.
- Risks/study notes: Any interface XML signature change requires coordinated C updates against generated code and dialog variant handling.

### `sources/desktop/gnome-control-center/global-shortcuts-provider/org.gnome.GlobalShortcutsProvider.xml`
- Purpose: D-Bus introspection contract for `org.gnome.Settings.GlobalShortcutsProvider`.
- Important symbols/configuration: Method `BindShortcuts(in s app_id, in s parent_window, in a(sa{sv}) shortcuts, out a(sa{sv}) results)`.
- Dependencies: Used by `gnome.gdbus_codegen` to generate provider skeleton/stub code.
- Integration role: Defines IPC boundary between portal/caller and this UI service.
- Risks: Doc comments indicate `preferred_trigger` may be `s` or `as`; implementation currently appears string-oriented. Doc comment says result key `shortcut` (`as`), but implementation appears to emit `shortcuts`; verify true expected contract in consumers.
- Study notes: Schema is flexible (`a{sv}`), so key naming/type consistency is critical for interoperability.

### `sources/desktop/gnome-control-center/global-shortcuts-provider/org.gnome.Settings.GlobalShortcutsProvider.service.in`
- Purpose: D-Bus auto-activation descriptor template.
- Important symbols/configuration: `Name=org.gnome.Settings.GlobalShortcutsProvider`, `Exec=@libexecdir@/gnome-control-center-global-shortcuts-provider`.
- Dependencies: Configured by Meson `configure_file`.
- Integration role: Enables session bus to launch the provider on first method call.
- Risks/study notes: Correct `libexecdir` substitution is required; mismatch breaks service activation.

