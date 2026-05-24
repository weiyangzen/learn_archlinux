# Research: sources/desktop/gnome-control-center/panels/privacy/location/cc-location-page.blp

Source group: `group-010085-0a191f7d0dd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/location/cc-location-page.blp`

- **Purpose**
  - Blueprint UI template for the Privacy → Location page (`CcLocationPage`) in GNOME Control Center.
  - Defines top-level navigation page, global location toggle row, and a list area for per-app permissions.

- **Important symbols/config**
  - `template $CcLocationPage: Adw.NavigationPage` with `title: _("Location")`, `tag: "location"`.
  - `Adw.SwitchRow location_row` for global automatic location setting.
  - `ListBox location_apps_list_box` (non-selectable, `boxed-list`) for sandboxed app entries.
  - Placeholder label when no sandboxed app has requested location.

- **Dependencies**
  - GTK4 + libadwaita (`using Gtk 4.0; using Adw 1;`).
  - gettext/i18n strings (`_()`).

- **Integration role**
  - Serves as the UI contract that C code binds to (`location_row`, `location_apps_list_box` template children).
  - `.blp` is compiled to `.ui` and loaded by `gtk_widget_class_set_template_from_resource()`.

- **Risks**
  - If template child names change, C bindings break at runtime.
  - Static explanatory text assumes Flatpak/sandbox model; wording may drift from backend behavior.

- **Study notes**
  - Track how row IDs map directly to `gtk_widget_class_bind_template_child`.
  - Useful reference for GNOME Blueprint + Adwaita preferences layout conventions.

---

## FILE: `sources/desktop/gnome-control-center/panels/privacy/location/cc-location-page.c`

- **Purpose**
  - Implements `CcLocationPage` behavior: global location setting via GSettings and per-app location permission management via portal PermissionStore D-Bus API.

- **Important symbols/config**
  - Constants:
    - `LOCATION_ENABLED` = `"enabled"` (GSettings key, schema `org.gnome.system.location`).
    - `APP_PERMISSIONS_TABLE`/`APP_PERMISSIONS_ID` = `"location"` (PermissionStore namespace).
  - Core state in `struct _CcLocationPage`:
    - UI: `location_apps_list_box`, `location_row`
    - Backends: `location_settings`, `perm_store`, `cancellable`
    - Permission caches: `location_apps_perms`, `location_apps_data`
    - App widget maps: `location_app_switches`, `location_app_rows`
  - `LocationAppStateData`: per-switch callback context and anti-reentrancy flags (`changing_state`, `pending_state`).

- **Dependencies**
  - GLib/GObject/GIO (GSettings, GDBusProxy, GVariant, GCancellable).
  - GTK4/libadwaita widgets.
  - `GDesktopAppInfo` for resolving app metadata from `app_id.desktop`.
  - Local helper `cc_util_get_smart_date()` for last-used display formatting.

- **Integration role**
  - **Global toggle**: `g_settings_bind(..., LOCATION_ENABLED, location_row, "active", ...)`.
  - **Per-app switches**:
    - Reads permission table via D-Bus `Lookup`.
    - Reacts to backend updates via `Changed` signal (`on_perm_store_signal`).
    - Writes updates via D-Bus `Set` when user toggles app switch (`on_location_app_state_set`).
  - **UI coherence**:
    - Per-app switch visual `state` is mapped to `global_enabled && app_enabled` via `g_settings_bind_with_mapping`.
    - App rows are dynamically added/removed based on permission table contents.

- **Risks**
  - Permission entry format is assumed as at least 2 strings (`value[0]`, `value[1]`); malformed entries are skipped/dropped.
  - `last_used` parsing uses `g_ascii_strtoll`; invalid timestamps degrade date fidelity.
  - Missing `.desktop` file hides app row entirely (`g_desktop_app_info_new` failure).
  - Async race potential is mitigated but not fully eliminated; `changing_state`/`pending_state` logic prevents direct reentrancy loops.
  - If portal service unavailable, page still loads but app permission list won’t populate.

- **Study notes**
  - Good example of combining:
    - settings-backed global policy,
    - portal-backed per-app permissions,
    - optimistic UI control with async completion callback.
  - Key flow to trace: `init -> on_perm_store_ready -> Lookup -> update_perm_store -> add_location_app -> state-set -> Set -> on_perm_store_set_done`.

---

## FILE: `sources/desktop/gnome-control-center/panels/privacy/location/cc-location-page.h`

- **Purpose**
  - Public type declaration for the Location page widget class.

- **Important symbols/config**
  - `CC_TYPE_LOCATION_PAGE`
  - `G_DECLARE_FINAL_TYPE (CcLocationPage, cc_location_page, CC, LOCATION_PAGE, AdwNavigationPage)`

- **Dependencies**
  - libadwaita headers (`<adwaita.h>`) and GObject type system macros.

- **Integration role**
  - Enables type-safe construction/use of `CcLocationPage` across the privacy panel codebase.

- **Risks**
  - Minimal; mostly ABI/API surface consistency concern if renamed or reparented.

- **Study notes**
  - Standard GNOME pattern: thin header, implementation details kept private in `.c`.

---

## FILE: `sources/desktop/gnome-control-center/panels/privacy/location/meson.build`

- **Purpose**
  - Build pipeline for Blueprint UI source compilation in this panel directory.

- **Important symbols/config**
  - `ui_sources = files('cc-location-page.blp')`
  - Derives `.ui` output names via `fs.replace_suffix`.
  - `custom_target` invokes `blueprint_compiler batch-compile`.

- **Dependencies**
  - Meson build system features (`files`, `custom_target`, `fs.*`).
  - External `blueprint_compiler` tool in build environment.
  - Shared `blueprints` accumulator from parent build scripts.

- **Integration role**
  - Produces the `.ui` resource artifact consumed by C template loading (`.../cc-location-page.ui`).

- **Risks**
  - Build-time failure if Blueprint compiler missing or output/resource wiring mismatched.
  - Renaming `.blp` without updating resource references can cause runtime template load failures.

- **Study notes**
  - This file is the bridge between declarative `.blp` UI and runtime GObject template binding.

