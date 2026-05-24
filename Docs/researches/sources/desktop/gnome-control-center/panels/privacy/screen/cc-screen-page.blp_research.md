# Research: sources/desktop/gnome-control-center/panels/privacy/screen/cc-screen-page.blp

Source group: `group-010086-96327900b8b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/screen/cc-screen-page.blp`

- **Purpose:** Blueprint UI template for the Privacy panel’s “Screen Lock” page (`CcScreenPage`), defining rows for blanking delay, auto-lock, lock delay, lock-screen notifications, USB protection, and privacy screen angle restriction.
- **Important symbols/configuration:** `blank_screen_row`/`lock_after_row` are `CcNumberRow` with fixed second-based value lists and special `0` values (“Never”, “Screen Turns Off”); `usb_protection_row` starts `visible: false`; `screen_privacy_group` is a separate group toggled at runtime.
- **Dependencies:** GTK4 + Libadwaita widgets, custom `CcNumberRow`/`CcNumberObject`, gettext (`_()`), and template-child IDs expected by C code.
- **Integration role:** Provides the widget tree and IDs bound in `cc-screen-page.c` via template binding; runtime logic wires rows to `GSettings` and hardware/service capability checks.
- **Risks:** Hardcoded option sets may not match every policy/environment expectation; localization length pressure exists on long subtitles.
- **Study notes:** Row IDs and property names are the contract with `gtk_widget_class_bind_template_child()` and `g_settings_bind()`.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/screen/cc-screen-page.c`

- **Purpose:** Implements `CcScreenPage` behavior: binds UI controls to GNOME settings, reacts to display privacy-screen capability, and conditionally exposes USB protection based on D-Bus daemon availability.
- **Important symbols/configuration:**  
  `CcScreenPage` fields store settings objects (`org.gnome.desktop.screensaver`, `privacy`, `notifications`, `session`), `CcDisplayConfigManager`, `GCancellable`, and template children.  
  `update_display_config()` computes visibility/sensitivity from monitor privacy flags (`UNSUPPORTED`, `LOCKED`).  
  `on_usb_protection_param_ready()` + `on_usb_protection_properties_changed_cb()` manage `org.gnome.SettingsDaemon.UsbProtection` proxy and row visibility.
- **Dependencies:** GLib/GObject, GSettings, GDBus, GTK/Adwaita, custom `CcNumberRow`, and display stack types from `panels/display/cc-display-config-manager.h`.
- **Integration role:** Controller layer between the Blueprint UI and system state (desktop settings, monitor capabilities, SettingsDaemon USB protection service).
- **Risks:** `privacy_settings` is created but not cleared in `finalize`, suggesting a small object lifetime leak; async callback uses raw `self` user-data, relying on cancellation/lifecycle discipline.
- **Study notes:** Good reference for GNOME pattern: template child binding + `g_settings_bind()` + capability-driven visibility/sensitivity instead of static UI availability.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/screen/cc-screen-page.h`

- **Purpose:** Public type declaration for the screen privacy/lock page widget.
- **Important symbols/configuration:** `CC_TYPE_SCREEN_PAGE`, `G_DECLARE_FINAL_TYPE(..., AdwNavigationPage)`.
- **Dependencies:** Libadwaita (`<adwaita.h>`) and GLib type macros.
- **Integration role:** Enables construction/type checks of `CcScreenPage` from other panel code.
- **Risks:** Minimal; standard header-only type contract.
- **Study notes:** Confirms class is final and not intended for subclass extension.

## FILE: `sources/desktop/gnome-control-center/panels/privacy/screen/meson.build`

- **Purpose:** Build rule to compile Blueprint (`.blp`) into `.ui` for runtime template loading.
- **Important symbols/configuration:** `ui_sources`, derived `ui_compiled`, and `custom_target(... blueprint_compiler batch-compile ...)`; appends to shared `blueprints` list.
- **Dependencies:** Meson `fs` module helpers and `blueprint_compiler` tool.
- **Integration role:** Bridges authored Blueprint UI to the resource/template consumed by `gtk_widget_class_set_template_from_resource()`.
- **Risks:** Build-time dependency on blueprint compiler; naming/path consistency must match resource packaging done elsewhere.
- **Study notes:** This directory’s UI pipeline is declarative and centralized; check global resource manifests when tracing template load failures.

