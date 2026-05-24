# Research: sources/desktop/gnome-control-center/panels/privacy/camera/cc-camera-page.blp

Source group: `group-010080-222ba6f8cd41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/privacy/camera/cc-camera-page.blp`
- **Purpose**: Blueprint UI template for the Privacy → Camera page (`CcCameraPage`) in GNOME Control Center.
- **Important symbols/config**:
  - `template $CcCameraPage: Adw.NavigationPage` with `title: _("Cameras")`, `tag: "camera"`.
  - Global toggle row: `Adw.SwitchRow camera_row` (`_Camera Access`).
  - App list container: `ListBox camera_apps_list_box` inside a “Permitted Apps” group.
  - Placeholder label shown when no sandboxed apps requested access.
- **Dependencies**: GTK4 (`Gtk`), libadwaita (`Adw`), gettext `_()` for i18n.
- **Integration role**: Defines template children later bound in C (`camera_row`, `camera_apps_list_box`); compiled to `.ui` and loaded as a resource.
- **Risks**:
  - UI text explicitly says unsandboxed apps bypass this list; users may overestimate scope.
  - Placeholder visibility relies on list population logic in C.
- **Study notes**: This file is presentation-only; behavior (permissions fetch/update, switch interactions) is entirely in `cc-camera-page.c`.

### `sources/desktop/gnome-control-center/panels/privacy/camera/cc-camera-page.c`
- **Purpose**: Implements camera privacy controls and per-app camera permissions management via GSettings + xdg-desktop-portal PermissionStore D-Bus API.
- **Important symbols/config**:
  - `APP_PERMISSIONS_TABLE "devices"`, `APP_PERMISSIONS_ID "camera"`.
  - Core struct members: `privacy_settings`, `perm_store`, `camera_apps_perms`, `camera_apps_data`, hash tables for switches/rows.
  - Global camera toggle binding:
    - `g_settings_bind(... "disable-camera" ... "active", G_SETTINGS_BIND_INVERT_BOOLEAN)` to `camera_row`.
  - Per-app toggle flow:
    - `on_camera_app_state_set` mutates permission map (`yes`/`no`) and calls PermissionStore `Set`.
    - `on_perm_store_set_done` updates widget state after async completion.
  - Permission sync flow:
    - `on_perm_store_ready` → `Lookup` → `on_perm_store_lookup_done` → `update_perm_store`.
    - Live updates handled via `on_perm_store_signal` on `Changed`.
  - UI row creation in `add_camera_app` uses `GDesktopAppInfo` (`<app_id>.desktop`) for icon/name.
- **Dependencies**:
  - GLib/GObject/GIO (`GSettings`, `GVariant`, `GDBusProxy`, `GCancellable`).
  - GTK/libadwaita widgets.
  - Portal service: `org.freedesktop.impl.portal.PermissionStore` on session bus.
- **Integration role**:
  - Connects settings backend and portal permissions backend to the template UI.
  - Keeps list UI synchronized with permission store, including additions/removals and realtime changes.
- **Risks**:
  - Assumes permission value format is exactly one string (`^a&s` length 1); malformed entries are dropped/ignored.
  - If PermissionStore is unavailable, page degrades to warnings and no per-app management.
  - Per-app switch state is constrained by global disable setting (`disable-camera`), which may confuse if user toggles app while camera globally off.
  - Relies on `.desktop` app id resolution; missing desktop files silently skip row creation.
- **Study notes**:
  - Key pattern: optimistic UI guarded by `changing_state`, then reconcile on async callback.
  - `update_perm_store` both garbage-collects stale rows and upserts current entries.
  - Memory/lifecycle is explicit: cancellation + unrefs in `finalize`.

### `sources/desktop/gnome-control-center/panels/privacy/camera/cc-camera-page.h`
- **Purpose**: Public type declaration for `CcCameraPage`.
- **Important symbols/config**:
  - `CC_TYPE_CAMERA_PAGE`
  - `G_DECLARE_FINAL_TYPE (CcCameraPage, ..., AdwNavigationPage)`.
- **Dependencies**: libadwaita headers (`<adwaita.h>`), GObject macros.
- **Integration role**: Enables type registration/use across panel code; paired with C implementation and template resource.
- **Risks**: Minimal; standard final-type declaration.
- **Study notes**: No API beyond type exposure; behavior is private to `.c`.

### `sources/desktop/gnome-control-center/panels/privacy/camera/meson.build`
- **Purpose**: Build rule to compile Blueprint UI source (`.blp`) into GTK `.ui`.
- **Important symbols/config**:
  - `ui_sources = files('cc-camera-page.blp')`
  - `custom_target(... blueprint_compiler, 'batch-compile', ...)`
  - Appends generated target to `blueprints`.
- **Dependencies**: Meson `fs` module helpers, external `blueprint_compiler`.
- **Integration role**: Produces UI artifact consumed by resource path in `cc_camera_page_class_init`.
- **Risks**:
  - Build depends on `blueprint_compiler` availability/version compatibility.
  - Output naming relies on suffix replacement; mismatch would break template resource loading.
- **Study notes**: Confirms this panel follows GNOME’s Blueprint-to-UI generation pipeline rather than hand-written `.ui`.

