# Research: sources/desktop/gnome-control-center/panels/privacy/usage/cc-usage-page.blp

Source group: `group-010087-83aae818e113`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gnome-control-center/panels/privacy/usage/cc-usage-page.blp`
- **Purpose:** Declares the Usage privacy page UI (File History, Trash, Temporary Files) using Blueprint/Libadwaita template syntax.
- **Important symbols/config:**
  - `template $CcUsagePage: Adw.NavigationPage` with `tag: "usage"` and title.
  - Rows bound later in C by ID: `recently_used_row`, `retain_history_row`, `purge_trash_row`, `purge_temp_row`, `purge_after_row`.
  - `CcNumberRow` value presets:
    - History duration: `[1, 7, 30]` plus special `value: -1` => `"Forever"`.
    - Deletion period: `[1,2,3,4,5,6,7,14,30]` plus special `value: 0` => `"1 hour"`.
  - Destructive actions use `Adw.ButtonRow` + `Adw.AlertDialog` and template callbacks.
- **Dependencies:** `Gtk 4.0`, `Adw 1`, custom `CcNumberRow`/`CcNumberObject`, gettext `_()`.
- **Integration role:** View layer for `CcUsagePage`; callback names and child IDs are matched by `gtk_widget_class_bind_template_*` in `cc-usage-page.c`.
- **Risks/edge cases:**
  - Sentinel values (`-1`, `0`) must stay semantically aligned with GSettings keys and backend behavior.
  - UI text says “1 hour” while `value-type: days`; special-case handling must remain consistent.
  - Destructive operations rely on callback wiring; broken IDs/callback names silently break UX.
- **Study notes:** Compare this `.blp` with generated `.ui` and confirm bindings against schema keys in C (`org.gnome.desktop.privacy`).

### FILE: `sources/desktop/gnome-control-center/panels/privacy/usage/cc-usage-page.c`
- **Purpose:** Implements `CcUsagePage` behavior: settings bindings, dialog callbacks, and housekeeping actions.
- **Important symbols/config:**
  - Type: `G_DEFINE_FINAL_TYPE (CcUsagePage, ..., ADW_TYPE_NAVIGATION_PAGE)`.
  - Settings schema: `org.gnome.desktop.privacy`.
  - Key bindings:
    - `remember-recent-files` ↔ `recently_used_row.active`.
    - `recent-files-max-age` ↔ `retain_history_row` (via `cc_number_row_bind_settings`).
    - `remember-recent-files` → `retain_history_row.sensitive` (`G_SETTINGS_BIND_GET`).
    - `remove-old-trash-files` ↔ `purge_trash_row.active`.
    - `remove-old-temp-files` ↔ `purge_temp_row.active`.
    - `old-files-age` ↔ `purge_after_row`.
  - Callbacks:
    - `on_clear_history_response_cb()` uses `gtk_recent_manager_purge_items`.
    - `on_empty_trash_response_cb()` D-Bus call to `...Housekeeping.EmptyTrash`.
    - `on_purge_temp_response_cb()` D-Bus call to `...Housekeeping.RemoveTempFiles`.
- **Dependencies:** GLib/GObject, GTK, Libadwaita, GSettings, session D-Bus, GNOME Settings Daemon Housekeeping interface.
- **Integration role:** Controller glue between UI template and system privacy/cleanup mechanisms.
- **Risks/edge cases:**
  - No explicit error handling for `g_bus_get_sync` or `g_dbus_connection_call`; failures are silent to user.
  - Assumes `org.gnome.SettingsDaemon.Housekeeping` is available on session bus.
  - Async D-Bus calls provide no completion/feedback path.
- **Study notes:** Verify runtime behavior with `dconf`/`gsettings monitor` and `dbus-monitor` to confirm key updates and method calls.

### FILE: `sources/desktop/gnome-control-center/panels/privacy/usage/cc-usage-page.h`
- **Purpose:** Public type declaration for the Usage page widget.
- **Important symbols/config:**
  - `CC_TYPE_USAGE_PAGE`
  - `G_DECLARE_FINAL_TYPE (CcUsagePage, ..., AdwNavigationPage)`
- **Dependencies:** `<adwaita.h>`, GObject type system macros.
- **Integration role:** Header consumed by privacy panel code to instantiate/register this page type.
- **Risks/edge cases:** Minimal; final type prevents subclass extension by design.
- **Study notes:** API surface is intentionally tiny; behavior is fully in template + `.c`.

### FILE: `sources/desktop/gnome-control-center/panels/privacy/usage/meson.build`
- **Purpose:** Build rule to compile Blueprint UI source into `.ui`.
- **Important symbols/config:**
  - `ui_sources = files('cc-usage-page.blp')`
  - Derives output name by replacing suffix with `.ui`.
  - `custom_target(... blueprint_compiler batch-compile ...)` appended to `blueprints`.
- **Dependencies:** Meson `fs` module helpers, `blueprint_compiler`.
- **Integration role:** Ensures generated `.ui` exists for resource/template loading in C (`.../cc-usage-page.ui`).
- **Risks/edge cases:**
  - Build fails if `blueprint_compiler` missing/misconfigured.
  - Resource path in C must stay synchronized with generated UI packaging elsewhere in the build.
- **Study notes:** Track where `blueprints` is consumed to confirm inclusion in GResource bundle and install artifacts.

