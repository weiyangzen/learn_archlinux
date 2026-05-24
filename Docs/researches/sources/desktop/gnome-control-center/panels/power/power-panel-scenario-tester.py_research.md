# Research: sources/desktop/gnome-control-center/panels/power/power-panel-scenario-tester.py

Source group: `group-010068-a2229821bfcb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/power/cc-battery-row.blp`
- **Purpose:** Blueprint template for a single battery/device row in the Power panel list UI.
- **Important symbols/config:** `$CcBatteryRow` template; `battery_box`, `percentage_label`, `levelbar`, `primary_bottom_box`, `details_label`, `primary_percentage_label` IDs bound from C; `LevelBar` offsets (`warning-battery-offset`, `low-battery-offset`, `high-battery-offset`) define visual thresholds.
- **Dependencies:** GTK4 Blueprint syntax; compiled to `.ui` and loaded as GResource.
- **Integration role:** Provides two display modes in one row layout: non-primary (name/icon/percent inline) and primary (details + percent in bottom box).
- **Risks:** UI logic depends on C code toggling visibility correctly between `battery_box` and `primary_bottom_box`; threshold offsets are hardcoded here (style/logic drift risk).
- **Study notes:** Good map for which template children `cc-battery-row.c` can access and mutate.

### `sources/desktop/gnome-control-center/panels/power/cc-battery-row.c`
- **Purpose:** Implements `CcBatteryRow` (`GtkListBoxRow`) to render UPower battery/device data into the row UI.
- **Important symbols/config:** `get_timestring()`, `get_details_string()`, `kind_to_description()`, `cc_battery_row_new()`, `cc_battery_row_get_primary()`, `cc_battery_row_get_kind()`. Uses `UpDevice` properties (`kind`, `state`, `percentage`, `icon-name`, `time-to-empty/full`, `battery-level`, etc.).
- **Dependencies:** GTK4, GLib i18n (`_`, `ngettext`, `C_`, `N_`), libupower-glib enums/types.
- **Integration role:** Called by `cc-power-panel.c` to populate battery and connected-device list rows; stores `kind` and `primary` used by list sorting.
- **Risks:**  
  - `percentage` displayed only when `battery_level == UP_DEVICE_LEVEL_NONE`; devices using discrete battery levels may show no percent text.  
  - Default/error states emit `"error: ..."` user-visible text if unknown UPower states appear.  
  - “Main/Extra” naming depends on external `g_object_set_data(...,"is-main-battery",...)` convention.
- **Study notes:** Primary/non-primary mode is entirely runtime visibility switching; the commented-out accessibility relation update suggests pending/disabled a11y refinement.

### `sources/desktop/gnome-control-center/panels/power/cc-battery-row.h`
- **Purpose:** Public API for `CcBatteryRow`.
- **Important symbols/config:** `CC_TYPE_BATTERY_ROW`, constructor `cc_battery_row_new(UpDevice*, gboolean primary)`, getters for `primary` and `UpDeviceKind`.
- **Dependencies:** GTK and libupower-glib headers.
- **Integration role:** Used by Power panel code for row creation and sorting behavior.
- **Risks:** Minimal; very small API surface.
- **Study notes:** Header confirms row object is intentionally lightweight and mostly immutable after construction.

### `sources/desktop/gnome-control-center/panels/power/cc-power-panel.blp`
- **Purpose:** Full UI definition for the Power settings panel, including General and Power Saving pages.
- **Important symbols/config:** Template `$CcPowerPanel`; key IDs bound in C (`battery_listbox`, `device_listbox`, `power_profile_listbox`, suspend/blank/ALS rows, etc.); signal callbacks (`als_row_changed_cb`, `blank_screen_switch_cb`, `battery_health_radio_changed_cb`, `update_suspend_notice_visibility`); responsive breakpoint at `max-width: 450sp`.
- **Dependencies:** GTK4 + Libadwaita (`Adw.ToolbarView`, `Adw.ViewStack`, `Adw.PreferencesGroup`, etc.).
- **Integration role:** Declarative UI skeleton that `cc-power-panel.c` wires to settings, D-Bus state, and dynamic visibility logic.
- **Risks:** Many sections start hidden and rely on C-side capability checks; mis-synced IDs/callback names would break runtime behavior.
- **Study notes:** Layout supports split-page vs single-page modes, with title switcher behavior controlled by C.

### `sources/desktop/gnome-control-center/panels/power/cc-power-panel.c`
- **Purpose:** Core controller for power settings: device enumeration, battery/device UI population, power profile management, suspend/blank/ALS settings, and capability gating.
- **Important symbols/config:**  
  - `CcPowerPanel` state fields (GSettings handles, UPower client/devices, D-Bus proxies, capability enums).  
  - Device flow: `up_client_changed`, `up_client_device_added`, `up_client_device_removed`, `add_battery`, `add_device`.  
  - Power-profile flow: `setup_power_profiles`, `power_profiles_properties_changed_cb`, `power_profile_button_toggled_cb`, `power_profile_update_info_boxes`.  
  - Suspend/blank/ALS flow: `setup_power_saving`, `setup_blank_screen_rows`, `setup_suspend_delay_rows`, mapping helpers `get_sleep_type`/`set_sleep_type`.  
  - Capability checks: `setup_can_power_actions`, `can_power_action`.
- **Dependencies:** GTK4/Adwaita, GSettings schemas (`org.gnome.settings-daemon.plugins.power`, `org.gnome.desktop.session`, `org.gnome.desktop.interface`, lockdown), UPower, logind D-Bus, SensorProxy, GNOME Shell brightness proxy, power-profiles-daemon.
- **Integration role:** Main integration hub between UI template, hardware/power stack (UPower/logind/ppd), and persisted desktop settings.
- **Risks:**  
  - Heavy reliance on synchronous D-Bus calls in several paths (possible UI stalls under bus/service latency).  
  - Many dynamic visibility/state branches (battery count, UPS mode, chassis type, capability levels) increase regression surface.  
  - Uses ad-hoc object data (`"is-main-battery"`) on devices; ordering assumptions matter.  
  - Unknown profile/state strings are partly warned/asserted; unexpected daemon behavior can degrade UX.
- **Study notes:** Read in phases: init/setup, device refresh path, power-profile subsystem, suspend/blank subsystem. `battery_sort_func` depends on row metadata from `CcBatteryRow`.

### `sources/desktop/gnome-control-center/panels/power/cc-power-panel.h`
- **Purpose:** Type declaration for `CcPowerPanel`.
- **Important symbols/config:** `CC_TYPE_POWER_PANEL`, `G_DECLARE_FINAL_TYPE(..., CcPanel)`.
- **Dependencies:** `shell/cc-panel.h`.
- **Integration role:** Registers this panel type into control-center panel framework.
- **Risks:** None notable in header itself.
- **Study notes:** Behavior is almost entirely in `.c`; header is intentionally minimal.

### `sources/desktop/gnome-control-center/panels/power/cc-power-profile-info-row.blp`
- **Purpose:** Template for non-interactive informational rows shown under power profile warnings/holds.
- **Important symbols/config:** `$CcPowerProfileInfoRow` (`Adw.ActionRow`), fixed prefix icon `info-outline-symbolic`, style class `power-profile-info-row`.
- **Dependencies:** GTK4 + Adwaita blueprint.
- **Integration role:** Used by `cc_power_profile_update_info_boxes()` to surface degraded/held profile messages.
- **Risks:** Purely presentational; depends on style class being themed.
- **Study notes:** No callbacks/bindings here; text injected in C constructor.

### `sources/desktop/gnome-control-center/panels/power/cc-power-profile-info-row.c`
- **Purpose:** Minimal wrapper class for info rows.
- **Important symbols/config:** `cc_power_profile_info_row_new(const char *text)` sets row title text.
- **Dependencies:** Adwaita action row, template from GResource.
- **Integration role:** Keeps info row creation typed/encapsulated for the power panel.
- **Risks:** Low; no validation on `text` beyond caller responsibility.
- **Study notes:** This class is intentionally thin; logic lives in `cc-power-panel.c`.

### `sources/desktop/gnome-control-center/panels/power/cc-power-profile-info-row.h`
- **Purpose:** Public declaration for info-row widget type and constructor.
- **Important symbols/config:** `CC_TYPE_POWER_PROFILE_INFO_ROW`, `cc_power_profile_info_row_new`.
- **Dependencies:** Adwaita header.
- **Integration role:** Allows panel code to instantiate rows without direct template coupling.
- **Risks:** None notable.
- **Study notes:** Stable tiny API.

### `sources/desktop/gnome-control-center/panels/power/cc-power-profile-row.blp`
- **Purpose:** Template for selectable power profile rows with radio-style check button.
- **Important symbols/config:** `activatable-widget: button`; callback `cc_power_profile_row_button_toggled_cb(template)`.
- **Dependencies:** GTK4 + Adwaita blueprint.
- **Integration role:** UI basis for profile choices (Performance/Balanced/Power Saver).
- **Risks:** Correct behavior relies on C-side grouping of row radio buttons.
- **Study notes:** Template exposes only one child (`button`) used by controller logic.

### `sources/desktop/gnome-control-center/panels/power/cc-power-profile-row.c`
- **Purpose:** Implements `CcPowerProfileRow` model/view behavior and profile enum↔string conversion helpers.
- **Important symbols/config:** Custom signal `"button-toggled"`; getters for profile/button/active state; `cc_power_profile_row_new()`, `cc_power_profile_from_str()`, `cc_power_profile_to_str()`.
- **Dependencies:** GTK/Adwaita, GLib i18n.
- **Integration role:** Consumed by panel to build profile list, handle toggles, and synchronize with daemon `ActiveProfile`.
- **Risks:**  
  - Unknown profile strings map to `CC_POWER_PROFILE_UNKNOWN` with warning; caller must ignore safely.  
  - Several default branches use `g_assert_not_reached()`, so unexpected enum values can crash in debug/assert builds.
- **Study notes:** Localized labels include mnemonics (`_`) and context (`C_`), so UI text is translation-aware.

### `sources/desktop/gnome-control-center/panels/power/cc-power-profile-row.h`
- **Purpose:** Declares profile enum and row API.
- **Important symbols/config:** `CcPowerProfile` enum ordering (`PERFORMANCE`, `BALANCED`, `POWER_SAVER`, `NUM_CC_POWER_PROFILES`, `UNKNOWN`), constructor/accessors, string conversion functions.
- **Dependencies:** Adwaita/GTK.
- **Integration role:** Shared contract between row implementation and panel logic; enum order also used in list sort.
- **Risks:** Enum ordinal assumptions are baked into sorting and arrays (`power_profiles_row[NUM_CC_POWER_PROFILES]`).
- **Study notes:** `UNKNOWN` intentionally excluded from counted profiles, reducing accidental UI slot allocation.

### `sources/desktop/gnome-control-center/panels/power/gnome-power-panel.desktop.in`
- **Purpose:** Desktop entry metadata for launching the Power panel.
- **Important symbols/config:** `Exec=gnome-control-center power`, icon name, panel search `Keywords`, `NoDisplay=true`, `OnlyShowIn=GNOME;Unity;`.
- **Dependencies:** Built/translated via Meson `i18n.merge_file`.
- **Integration role:** Enables panel discovery/launch integration and search indexing.
- **Risks:** Keyword/localization quality affects discoverability; `OnlyShowIn` limits environments.
- **Study notes:** Translators are explicitly warned not to translate icon filename/semicolon separators.

### `sources/desktop/gnome-control-center/panels/power/meson.build`
- **Purpose:** Build recipe for the power panel module.
- **Important symbols/config:**  
  - Blueprint compilation (`blueprint_compiler batch-compile`) from `.blp` to `.ui`.  
  - Resource compilation via `gnome.compile_resources` using `power.gresource.xml`.  
  - Static library target (`cappletname`) and deps (`gnome_settings_dep`, `upower_glib_dep`).  
  - Desktop file localization/install.
- **Dependencies:** Meson, GNOME build helpers, Blueprint compiler.
- **Integration role:** Wires source files, UI resources, icons, and desktop metadata into control-center build.
- **Risks:** Missing blueprint compiler or resource registration mismatches can break runtime template loading.
- **Study notes:** `blueprints` target is explicit dependency of resource compilation, guaranteeing `.ui` availability.

### `sources/desktop/gnome-control-center/panels/power/power-panel-scenario-tester.py`
- **Purpose:** Interactive scenario test harness for the Power panel using mocked system services/devices.
- **Important symbols/config:** `GccDBusTestCase` setup of test D-Bus, UMockdev testbed, dbusmock templates (`upower_power_profiles_daemon`, `logind`), dynamic device toggles (`battery`, `2nd-battery`, `ac`, `keyboard`, `mouse`, `ups`), degraded-performance cycling, launcher wrapper for `gnome-control-center power`.
- **Dependencies:** Python `dbus`, `dbusmock`, `gi` (Gio/GLib/UPowerGlib/UMockdev), `consolemenu`, system `upowerd`, `umockdev-wrapper`.
- **Integration role:** Developer QA utility to reproduce panel states and validate UI behavior against mocked hardware/power-profile transitions.
- **Risks:**  
  - Environment-sensitive (expects specific services/files/tools and LD_PRELOAD usage).  
  - Uses procedural setup with side effects in `__init__`; failures can be noisy/hard to isolate.  
  - Not a formal unit test; more manual/interactive regression aid.
- **Study notes:** Useful for studying runtime branches in `cc-power-panel.c` without real hardware diversity.

### `sources/desktop/gnome-control-center/panels/power/power.gresource.xml`
- **Purpose:** Declares bundled runtime resources for the power panel.
- **Important symbols/config:** Resource prefix `/org/gnome/control-center/power` for `cc-*.ui`; separate `/org/gnome/Settings` icon resource `power-saving-symbolic.svg`.
- **Dependencies:** GLib resource system (`GResource`), generated `.ui` files from blueprints.
- **Integration role:** Enables `gtk_widget_class_set_template_from_resource()` calls in C to resolve templates; provides panel icon asset.
- **Risks:** Path mismatches between XML and C template paths would cause widget init failures.
- **Study notes:** Confirms resource path contract used across all widget class initializers.

