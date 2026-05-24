# Research: sources/desktop/gnome-control-center/panels/notifications/gnome-notifications-panel.desktop.in

Source group: `group-010062-9cee02da4fe5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/gnome-control-center/panels/notifications/cc-app-notifications-page.blp](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/notifications/cc-app-notifications-page.blp)
- Purpose: Blueprint UI template for per-application notification settings subpage.
- Important symbols/config: `$CcAppNotificationsPage` template; six `Adw.SwitchRow` children (`notifications_row`, `sound_alerts_row`, banner/content, lock-screen/content); `notify::active` callbacks wired for four dependent rows.
- Dependencies: GTK4 + libadwaita (`Adw.NavigationPage`, `Adw.ToolbarView`, `Adw.PreferencesPage`).
- Integration role: Child IDs and callback names must match bindings in `cc-app-notifications-page.c`.
- Risks: UI behavior depends on C-side sensitivity/active synchronization; wrong child IDs or callback signatures would break runtime template binding.
- Study notes: Translation context (`C_("notifications", ...)`) is used for ambiguous labels.

### [sources/desktop/gnome-control-center/panels/notifications/cc-app-notifications-page.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/notifications/cc-app-notifications-page.c)
- Purpose: Implements per-app notification page behavior, settings binding, dependency gating, and portal permission sync.
- Important symbols/config: `CcAppNotificationsPage` fields (`settings`, `master_settings`, `app_id`, `perm_store`); `update_switches()` enforces enable/sensitive matrix; `set_portal_permissions_for_app()` calls PermissionStore `Lookup`/`Set`.
- Dependencies: `GSettings` keys (`enable`, `enable-sound-alerts`, `show-banners`, `force-expanded`, `show-in-lock-screen`, `details-in-lock-screen`), `GDBusProxy`, Adwaita rows, template callbacks.
- Integration role: Created by panel on app row activation; listens to per-app settings changes and pushes changes back to xdg-desktop-portal permission store.
- Risks: `cc_app_notifications_page_new()` unconditionally `g_object_ref(perm_store)`; if panel hasn’t finished async proxy init, null input could crash. `Lookup` is synchronous (`g_dbus_proxy_call_sync`) on UI path.
- Study notes: Signal blocking around `adw_switch_row_set_active()` prevents feedback loops from programmatic updates.

### [sources/desktop/gnome-control-center/panels/notifications/cc-app-notifications-page.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/notifications/cc-app-notifications-page.h)
- Purpose: Public type/API declaration for app notification subpage.
- Important symbols/config: `CC_TYPE_APP_NOTIFICATIONS_PAGE`, `G_DECLARE_FINAL_TYPE`, constructor signature with app ID/title/settings/master settings/permission store.
- Dependencies: `adwaita.h` and GObject type system.
- Integration role: Consumed by `cc-notifications-panel.c` to instantiate subpages.
- Risks: No nullability annotations; callers must enforce valid constructor inputs.
- Study notes: Minimal, stable boundary header.

### [sources/desktop/gnome-control-center/panels/notifications/cc-notifications-panel.blp](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/notifications/cc-notifications-panel.blp)
- Purpose: Main Notifications panel UI definition.
- Important symbols/config: `dnd_row`, `lock_screen_row`, `app_group`, `app_listbox`; `row-activated => select_app`; boxed-list style; accessibility label bound to group title.
- Dependencies: GTK4/libadwaita blueprint widgets plus panel callback hooks.
- Integration role: Provides top-level toggles and app list entry point into per-app subpages.
- Risks: Relies on C code for data population/sorting; empty-state behavior is not defined in template.
- Study notes: Keynav propagation callback suggests focus handling was intentionally tuned.

### [sources/desktop/gnome-control-center/panels/notifications/cc-notifications-panel.c](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/notifications/cc-notifications-panel.c)
- Purpose: Implements panel logic: global setting binds, app discovery/list building, row sorting, and subpage navigation.
- Important symbols/config: `MASTER_SCHEMA`, `APP_SCHEMA`, `APP_PREFIX`; `Application` struct; `build_app_store()`, `load_apps()`, `children_changed()`, `select_app()`.
- Dependencies: GSettings schemas/paths, `GDesktopAppInfo` metadata (`X-GNOME-UsesNotifications`, categories), `CcListRow`, portal PermissionStore async proxy creation.
- Integration role: Central coordinator between system settings, installed apps, list UI, and per-app page construction.
- Risks: `application_free()` unrefs `app->self`, but `maybe_add_app_id()` never initializes `app->self` before `add_application()` stores/free path; potential invalid unref. `process_app_info()` assumes `app_info_get_id()` non-null before `g_strcanon()`. Race with async `perm_store` init can propagate null into subpage constructor.
- Study notes: App source is merged from dynamic settings child list (`application-children`) and static desktop metadata scan.

### [sources/desktop/gnome-control-center/panels/notifications/cc-notifications-panel.h](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/notifications/cc-notifications-panel.h)
- Purpose: Public type declaration for notifications panel.
- Important symbols/config: `CC_TYPE_NOTIFICATIONS_PANEL`, final type deriving from `CcPanel`.
- Dependencies: `gio/gio.h`, `shell/cc-panel.h`.
- Integration role: Registration/instantiation entry for control-center panel framework.
- Risks: None visible in this thin header.
- Study notes: No public methods exposed beyond type identity.

### [sources/desktop/gnome-control-center/panels/notifications/gnome-notifications-panel.desktop.in](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/notifications/gnome-notifications-panel.desktop.in)
- Purpose: Desktop entry metadata for launching Notifications panel.
- Important symbols/config: `Exec=gnome-control-center notifications`, icon name, categories, search `Keywords`.
- Dependencies: Installed/translated via Meson `i18n.merge_file`.
- Integration role: Makes panel discoverable in shell/settings search and desktop integration.
- Risks: Keyword/metadata drift affects discoverability, not core functionality.
- Study notes: `NoDisplay=true` indicates panel isn’t a normal standalone app launcher target.

### [sources/desktop/gnome-control-center/panels/notifications/meson.build](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/notifications/meson.build)
- Purpose: Build/install recipe for notifications panel sources, UI resources, and desktop file.
- Important symbols/config: blueprint batch compile (`.blp` -> `.ui`), `gnome.compile_resources`, static library registration in `panels_libs`.
- Dependencies: `blueprint_compiler`, GNOME Meson modules, shared `common_deps`, `cflags`.
- Integration role: Ensures UI templates become bundled resources referenced by C template paths.
- Risks: If blueprint output/resource XML file names diverge from C resource paths, runtime template loading fails.
- Study notes: `subdir('icons')` indicates icon assets are maintained separately.

### [sources/desktop/gnome-control-center/panels/notifications/notifications.gresource.xml](/home/sansha/Github/learn_archlinux/sources/desktop/gnome-control-center/panels/notifications/notifications.gresource.xml)
- Purpose: Declares embedded UI resources for notifications panel.
- Important symbols/config: Resource prefix `/org/gnome/control-center/notifications`; includes `cc-app-notifications-page.ui` and `cc-notifications-panel.ui`.
- Dependencies: Generated `.ui` files from blueprint compilation; consumed by `gnome.compile_resources`.
- Integration role: Matches exact paths used in `gtk_widget_class_set_template_from_resource()` calls.
- Risks: Any filename/prefix mismatch breaks template init at runtime.
- Study notes: `xml-stripblanks` keeps resource XML lean and deterministic.

