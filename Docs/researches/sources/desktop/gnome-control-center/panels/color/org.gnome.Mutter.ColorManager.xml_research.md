# Research: sources/desktop/gnome-control-center/panels/color/org.gnome.Mutter.ColorManager.xml

Source group: `group-010029-8377ae489bd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/color/cc-color-calibrate.blp`
- Purpose: Blueprint UI for the fullscreen calibration progress/dialog window used during active measurement.
- Important symbols/config: `Window dialog_calibrate`, action buttons (`button_cancel`, `button_start`, `button_resume`, `button_done`), status area (`image_status`, `label_status`, `progressbar_status`), style class `cc-color-calibrate-window`.
- Dependencies: GTK4 Blueprint; translated strings via `_()`.
- Integration role: Loaded by `CcColorCalibrate` builder resource (`cc-color-calibrate.ui`) and manipulated by signal handlers in `cc-color-calibrate.c`.
- Risks: UI behavior depends on exact object IDs; renames break runtime lookups.
- Study notes: `sizegroup_sample` is defined but not used in this file; check if legacy artifact.

### `sources/desktop/gnome-control-center/panels/color/cc-color-calibrate.c`
- Purpose: Core calibration session controller (`CcColorCalibrate`) handling D-Bus calibration flow, window state, gamma LUT updates, and system inhibition.
- Important symbols/config:
  - Type/state: `struct _CcColorCalibrate`, `CC_TYPE_COLOR_CALIBRATE`.
  - Setup/start APIs: `cc_color_calibrate_setup()`, `cc_color_calibrate_start()`.
  - Session D-Bus paths: helper (`cd-session`), Mutter color manager (`org.gnome.Mutter.ColorManager`).
  - Defaults from `org.freedesktop.ColorHelper` (`display-whitepoint`, `display-gamma`).
  - Gamma pipeline: `UpdateGamma` signal -> `cc_color_calibrate_calib_set_output_gamma()` -> `SetCrtcGammaLut`.
- Dependencies: `colord`, `colord-gtk`, `colord-session`, generated `cc-dbus-color-manager`, GTK4, GIO D-Bus, logind inhibit API.
- Integration role: Invoked by panel assistant apply flow; returns resulting `CdProfile` for post-calibration export/usage.
- Risks:
  - Blocking sync D-Bus calls in UI-threaded flow (`*_sync`) can stall UX on slow services.
  - Error propagation is coarse at end (`failed to calibrate`) despite richer internal errors.
  - Hard dependency on monitor connector metadata (`CD_DEVICE_METADATA_XRANDR_NAME`).
- Study notes: Contains GTK3-era disabled alpha-window code (`#if 0`), useful only as migration/history reference.

### `sources/desktop/gnome-control-center/panels/color/cc-color-calibrate.h`
- Purpose: Public interface for calibration object lifecycle and configuration.
- Important symbols/config: setters (`set_kind`, `set_temperature`, `set_quality`, `set_device`, `set_sensor`, `set_title`), run methods (`setup`, `start`), result getter (`get_profile`).
- Dependencies: `colord`, `gtk`, `glib-object`.
- Integration role: Used by `cc-color-panel.c` assistant workflow.
- Risks: Caller must provide valid device/sensor/kind before `start`; API does not enforce full completeness at compile-time.
- Study notes: `G_DECLARE_FINAL_TYPE` keeps implementation private; behavior is driven through setters + start call sequence.

### `sources/desktop/gnome-control-center/panels/color/cc-color-cell-renderer-text.c`
- Purpose: Custom `GtkCellRendererText` variant with toggled dim-label styling.
- Important symbols/config: property `is-dim-label`; override `snapshot` to add/remove CSS class `dim-label`.
- Dependencies: GTK4 cell renderer/style context APIs.
- Integration role: Used in calibration quality tree column for right-side approximate-time dimmed text.
- Risks: Style context class mutation during render is stateful; relies on save/restore correctness (implemented).
- Study notes: Small utility class to avoid duplicating dim style logic across tree columns.

### `sources/desktop/gnome-control-center/panels/color/cc-color-cell-renderer-text.h`
- Purpose: Header exposing `CcColorCellRendererText` type and constructor.
- Important symbols/config: `CC_COLOR_TYPE_CELL_RENDERER_TEXT`, `cc_color_cell_renderer_text_new()`.
- Dependencies: GTK.
- Integration role: Included by panel code for tree view construction.
- Risks: None notable.
- Study notes: Minimal wrapper API.

### `sources/desktop/gnome-control-center/panels/color/cc-color-common.c`
- Purpose: Shared helpers for device display titles and sorting base keys.
- Important symbols/config:
  - `cc_color_device_get_title()`: localized friendly names by device kind/embedded status.
  - `cc_color_device_get_sortable_base()`: `"kind-order-device-id-title"` composite sort key.
- Dependencies: `colord` device metadata, gettext.
- Integration role: Consumed by device/profile row objects for consistent labels and ordering.
- Risks: Sorting depends on string prefixes (`"4".."0"`); changing mapping alters list order semantics.
- Study notes: Embedded display/webcam get special “Built-In …” strings.

### `sources/desktop/gnome-control-center/panels/color/cc-color-common.h`
- Purpose: Declaration of shared color-panel helpers and settings schema macro.
- Important symbols/config: `GCM_SETTINGS_SCHEMA`, function declarations for title/sortable base.
- Dependencies: `colord`.
- Integration role: Included by multiple panel-row components.
- Risks: Macro/schema drift if not aligned with schema installation.
- Study notes: Central place for cross-file helper contract.

### `sources/desktop/gnome-control-center/panels/color/cc-color-device.blp`
- Purpose: Blueprint template for a device row (`Adw.ActionRow`) in main list.
- Important symbols/config: suffix widgets `widget_nocalib`, `widget_switch`, `widget_button`; expander callback `cc_color_device_clicked_expander_cb`.
- Dependencies: GTK4 + libadwaita Blueprint.
- Integration role: Backing template for `CcColorDevice` class.
- Risks: Behavior depends on bound child names matching C struct fields.
- Study notes: Uses dim-label for “Not Calibrated” fallback when no profiles exist.

### `sources/desktop/gnome-control-center/panels/color/cc-color-device.c`
- Purpose: Device row view-model/controller for enable toggle, expand state, and accessibility labels.
- Important symbols/config:
  - Type `CcColorDevice` (`AdwActionRow`) with construct-only `device` property.
  - Signal `expanded-changed`.
  - `cc_color_device_refresh()` updates title, switch/button visibility/sensitivity, icon, accessible labels.
  - `cc_color_device_notify_enable_device_cb()` writes enabled state via `cd_device_set_enabled_sync`.
- Dependencies: libadwaita, colord, shared common helpers.
- Integration role: Inserted into panel list; drives filter state and profile-row visibility via expand signal.
- Risks:
  - Synchronous enable/disable call on switch change may block UI briefly.
  - Manual sortable-key hack (`"%sXX"`) reflects legacy ordering workaround.
- Study notes: Row listens to `CdDevice::changed` to auto-refresh state.

### `sources/desktop/gnome-control-center/panels/color/cc-color-device.h`
- Purpose: Public API for device row widget.
- Important symbols/config: constructor, getters (`get_device`, `get_sortable`), `set_expanded`.
- Dependencies: adwaita, colord.
- Integration role: Used by panel list management and sorting/filtering logic.
- Risks: `set_expanded` impacts global list filtering behavior in panel.
- Study notes: Type is final, designed as concrete UI row.

### `sources/desktop/gnome-control-center/panels/color/cc-color-panel.c`
- Purpose: Main GNOME Control Center Color panel implementation: device/profile list, profile assignment/removal/defaulting, sensor discovery, and calibration wizard orchestration.
- Important symbols/config:
  - Main type `CcColorPanel` (`CcPanel`).
  - Core backends: `CdClient`, device/profile/sensor arrays, `CcColorCalibrate`.
  - Settings schemas: `org.gnome.settings-daemon.plugins.color`, `org.freedesktop.ColorHelper`.
  - Key flows: profile import (`GtkFileDialog` + `cd_client_import_profile_sync`), assign/add/remove/default, calibrate assistant -> `CcColorCalibrate`.
  - List behavior: unified `GtkListBox` with mixed row types (`CcColorDevice`, `CcColorProfile`), custom sort/filter funcs.
- Dependencies: GTK4, libadwaita, colord, generated resources, `gcm-viewer` external tool, calibration helper services.
- Integration role: Entry point panel class registered via `CC_PANEL_REGISTER`; binds UI template and drives all runtime interactions.
- Risks:
  - Heavy use of synchronous colord operations (`*_sync`) on interactive paths.
  - Correctness relies on row type assumptions in mixed list model.
  - LiveCD branching changes calibration close/export UX.
  - Possible logic bug in warning thresholds: printer branch check repeats `CD_DEVICE_KIND_DISPLAY`.
- Study notes: Good map file for end-to-end behavior; calibration assistant pages and profile operations are both managed here.

### `sources/desktop/gnome-control-center/panels/color/cc-color-panel.h`
- Purpose: Declares `CcColorPanel` final type.
- Important symbols/config: `CC_TYPE_COLOR_PANEL`.
- Dependencies: Control-center shell panel base.
- Integration role: Compile-time registration/interface surface for panel module.
- Risks: None notable.
- Study notes: Implementation details intentionally private in `.c`.

### `sources/desktop/gnome-control-center/panels/color/cc-color-panel.ui`
- Purpose: Main UI definition for calibration assistant, profile assignment dialog, panel stack pages, toolbars, list stores.
- Important symbols/config:
  - `GtkAssistant assistant_calib` with pages: quality, sensor, kind, temp, brightness, title, summary.
  - `AdwDialog dialog_assign` and `GtkListView listview_assign` with inline factory closures (`get_warning_icon`, `get_profile_description`).
  - `CcColorPanel` template with `AdwViewStack` pages (`color-page`, `no-devices-page`).
  - Data models: `liststore_calib_kind/quality/sensor/temp`.
- Dependencies: GTK XML templates, libadwaita widgets, callback closures bound in class init.
- Integration role: Structural backbone consumed by `cc-color-panel.c` for all child bindings/signals.
- Risks:
  - Legacy widgets (`GtkAssistant`, `GtkTreeView`) increase migration complexity.
  - Hardcoded calibration durations/labels may drift from actual runtime behavior.
- Study notes: Encodes most wizard defaults; C code mainly wires behavior and service calls.

### `sources/desktop/gnome-control-center/panels/color/cc-color-profile.blp`
- Purpose: Blueprint template for profile row (`Adw.ActionRow`) with default marker and warning/info button.
- Important symbols/config: `widget_image` prefix icon, `widget_info` (`CcListRowInfoButton`) suffix.
- Dependencies: GTK4, Adwaita, custom `CcListRowInfoButton`.
- Integration role: Backing template for `CcColorProfile`.
- Risks: Template-child naming must stay aligned with class bindings.
- Study notes: Minimal structure; content/title computed in C.

### `sources/desktop/gnome-control-center/panels/color/cc-color-profile.c`
- Purpose: Profile row controller for title formatting, warning generation, default-state marker, and sortable key generation.
- Important symbols/config:
  - Construct-only props: `device`, `profile`, `is-default`.
  - Title builder `gcm_prefs_get_profile_title()` (data source, quality, date, fallbacks).
  - Warning logic `cc_color_profile_get_warnings()` (factory profile, missing vcgt, stale age thresholds).
  - Sort key: device sortable + data source rank + creation time + title.
- Dependencies: libadwaita, colord, `GSettings` (`GCM_SETTINGS_SCHEMA`), common helpers, info button widget.
- Integration role: Represents each profile row in main list and updates on `device/profile changed`.
- Risks:
  - Warning threshold branch appears duplicated for display kind, likely preventing printer threshold use.
  - Uses locale date format `%x`, which is user-friendly but unstable for lexicographic comparisons (only used for display, not sorting).
- Study notes: Good reference for user-facing profile labeling policy and metadata interpretation.

### `sources/desktop/gnome-control-center/panels/color/cc-color-profile.h`
- Purpose: Public API for profile row widget.
- Important symbols/config: constructor, default-state getter/setter, device/profile/sortable getters.
- Dependencies: adwaita, colord.
- Integration role: Used by panel list management/actions.
- Risks: None notable.
- Study notes: API reflects panel’s mixed-row list architecture.

### `sources/desktop/gnome-control-center/panels/color/color.gresource.xml`
- Purpose: Declares bundled UI resource files for color panel.
- Important symbols/config: resource prefix `/org/gnome/control-center/color`; includes generated `.ui` files.
- Dependencies: GLib resource compiler; blueprint outputs must exist.
- Integration role: Enables runtime `gtk_builder_add_from_resource()` and template loading.
- Risks: Missing/renamed UI files break runtime resource lookups.
- Study notes: Build pipeline ties this file to blueprint compilation target.

### `sources/desktop/gnome-control-center/panels/color/gnome-color-panel.desktop.in`
- Purpose: Desktop entry metadata for the Color panel integration/searchability.
- Important symbols/config: `Exec=gnome-control-center color`, icon `org.gnome.Settings-color-symbolic`, keywords for settings search, hidden from app launcher (`NoDisplay=true`).
- Dependencies: i18n merge in Meson.
- Integration role: Installs panel desktop metadata used by shell/settings discovery.
- Risks: Keyword quality impacts discoverability; `OnlyShowIn` scopes environments.
- Study notes: Notification usage delegated to gnome-settings-daemon.

### `sources/desktop/gnome-control-center/panels/color/meson.build`
- Purpose: Build definition for color panel sources, UI blueprint compilation, resources, and D-Bus codegen.
- Important symbols/config:
  - Blueprint compile batch from `.blp` -> `.ui`.
  - `gnome.compile_resources` for `color.gresource.xml`.
  - `gnome.gdbus_codegen` from `org.gnome.Mutter.ColorManager.xml` (namespace `CcDBus`).
  - Deps include `colord`, `colord-gtk4 >= 0.1.24`, `m`.
- Dependencies: Meson, GNOME build modules, blueprint compiler.
- Integration role: Produces static panel library and generated D-Bus/resource code used by runtime C files.
- Risks: Build breaks if blueprint compiler or D-Bus XML mismatch APIs used in C.
- Study notes: Clear mapping from source artifacts to generated interfaces.

### `sources/desktop/gnome-control-center/panels/color/org.gnome.Mutter.ColorManager.xml`
- Purpose: Introspection spec for Mutter color manager D-Bus interfaces used by calibration.
- Important symbols/config:
  - Interface `org.gnome.Mutter.ColorManager`: `CalibrateMonitor(connector)->session`.
  - Interface `...Calibration`: `SetCrtcGammaLut(aq,aq,aq)`, `Stop()`, property `GammaLutSize`.
- Dependencies: GDBus codegen consumer in Meson.
- Integration role: Generates typed proxy calls used in `cc-color-calibrate.c` to drive monitor-specific calibration session.
- Risks: API drift against running Mutter service can break calibration startup or gamma updates.
- Study notes: Defines only monitor-calibration subset; broader session lifecycle comes from separate colord-session helper API.

