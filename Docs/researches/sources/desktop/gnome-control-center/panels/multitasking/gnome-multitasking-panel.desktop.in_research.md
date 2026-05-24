# Research: sources/desktop/gnome-control-center/panels/multitasking/gnome-multitasking-panel.desktop.in

Source group: `group-010050-741ab235c5a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/multitasking/cc-multitasking-panel.blp`
- **Purpose:** Blueprint UI template for GNOME Control Center’s Multitasking panel.
- **Important symbols/configuration:**
  - Template type: `$CcMultitaskingPanel: $CcPanel`.
  - Key widget IDs bound in C: `hot_corner_switch`, `active_screen_edges_switch`, `dynamic_workspaces_radio`, `fixed_workspaces_radio`, `number_of_workspaces_spin_row`, workspace display radios, app-switching radios, `save_restore_row`, `system_group`.
  - `fixed_workspaces_radio.toggled` and `number_of_workspaces_spin_row.notify::value` both call `fixed_workspaces_changed_cb`.
  - `number_of_workspaces_spin_row.sensitive` bound to `fixed_workspaces_radio.active`.
  - `workspaces_adjustment` range is `1..36` (comment references Mutter max).
- **Dependencies:** GTK4 + libadwaita widgets; custom `CcIllustratedRow`; resource SVGs under `/org/gnome/control-center/multitasking/assets/...`.
- **Integration role:** Defines the UI contract consumed by `gtk_widget_class_bind_template_child()` and callback binding in C.
- **Risks:** UI behavior depends on correct signal routing to `fixed_workspaces_changed_cb`; if template IDs drift from C bindings, runtime template init will fail.
- **Study notes:** Good map for understanding feature surface before reading settings wiring in C.

## `sources/desktop/gnome-control-center/panels/multitasking/cc-multitasking-panel.c`
- **Purpose:** Implements panel behavior: GSettings bindings, initial state sync, conditional visibility/sensitivity logic, and RTL asset swap.
- **Important symbols/configuration:**
  - `struct _CcMultitaskingPanel` stores all template children plus 5 settings objects:
    - `org.gnome.desktop.interface` (`enable-hot-corners`)
    - `org.gnome.mutter` (`workspaces-only-on-primary`, `edge-tiling`, `dynamic-workspaces`)
    - `org.gnome.desktop.wm.preferences` (`num-workspaces`)
    - `org.gnome.shell.app-switcher` (`current-workspace-only`)
    - `org.gnome.desktop.session` (`save-restore`)
  - `fixed_workspaces_changed_cb()` gates `workspaces_display_group` sensitivity: disabled only when fixed mode + exactly one workspace.
  - `check_session_supports_save_restore()` async DBus `Get` on `org.gnome.SessionManager.RestoreSupported`; callback toggles `save_restore_row` + `system_group` visibility.
  - Class init binds template children/callback; init registers resources and performs initial active-state setup before/with GSettings bindings.
- **Dependencies:** GObject/GTK/libadwaita, GSettings schemas above, session DBus service (`org.gnome.SessionManager`), compiled resources (`cc_multitasking_get_resource()`), `CcIllustratedRow`.
- **Integration role:** Runtime bridge between declarative UI and desktop/system settings backends.
- **Risks:**
  - DBus failure path only logs warning and hides feature (graceful but silent to user).
  - Assumes required GSettings schemas/keys exist; missing schemas would be fatal at runtime.
  - Async callback uses `self` as user data; safety relies on panel cancellable/lifecycle behavior.
- **Study notes:** Core logic is mostly one-way `g_settings_bind`; behavior changes are schema-driven rather than custom state machines.

## `sources/desktop/gnome-control-center/panels/multitasking/cc-multitasking-panel.h`
- **Purpose:** Public type declaration for the multitasking panel class.
- **Important symbols/configuration:**
  - `CC_TYPE_MULTITASKING_PANEL`
  - `G_DECLARE_FINAL_TYPE (CcMultitaskingPanel, ... , CcPanel)`
- **Dependencies:** `shell/cc-panel.h`; GObject type system macros.
- **Integration role:** Allows panel registration/discovery and type-safe use from the control-center shell.
- **Risks:** Minimal; mostly ABI/type declaration surface.
- **Study notes:** Confirms panel is `final` and derives directly from `CcPanel`.

## `sources/desktop/gnome-control-center/panels/multitasking/gnome-multitasking-panel.desktop.in`
- **Purpose:** Desktop entry metadata for launching this specific control-center panel.
- **Important symbols/configuration:**
  - `Exec=gnome-control-center multitasking`
  - `Icon=org.gnome.Settings-multitasking-symbolic`
  - `NoDisplay=true`, `OnlyShowIn=GNOME`
  - Search `Keywords` include workspaces/hot corner/productivity terms.
- **Dependencies:** Installed/translated via Meson `i18n.merge_file`.
- **Integration role:** Makes panel discoverable to desktop shell/search and settings infrastructure.
- **Risks:** Translator comment says “Search panel” (copy/paste artifact) which may confuse maintainers but not runtime.
- **Study notes:** Search relevance is heavily influenced by `Keywords`; useful lever for UX discoverability.

## `sources/desktop/gnome-control-center/panels/multitasking/meson.build`
- **Purpose:** Build/install recipe for this panel.
- **Important symbols/configuration:**
  - Adds panel to `panels_list`.
  - Compiles `.blp` via `blueprint_compiler batch-compile` into `.ui`.
  - Compiles resources from `multitasking.gresource.xml` with exported C symbol prefix `cc_multitasking`.
  - Builds static library `cappletname` with panel C source + generated resource C.
  - Installs translated desktop file to `control_center_desktopdir`.
- **Dependencies:** Meson fs module, `blueprint_compiler`, `gnome.compile_resources`, i18n tooling, shared `common_deps`.
- **Integration role:** Connects source assets/UI/resources into linkable panel artifact consumed by overall gnome-control-center build.
- **Risks:** Build breaks if blueprint compiler unavailable or resource/UI filenames diverge from generated outputs.
- **Study notes:** Resource compilation dependency on `blueprints` ensures `.ui` exists before gresource packing.

## `sources/desktop/gnome-control-center/panels/multitasking/multitasking.gresource.xml`
- **Purpose:** Declares runtime resource bundle for panel UI and illustrations.
- **Important symbols/configuration:**
  - Resource prefix `/org/gnome/control-center/multitasking`.
  - Includes `cc-multitasking-panel.ui` (with `xml-stripblanks`) and six SVG assets (including RTL variants).
- **Dependencies:** Output of blueprint compilation (`cc-multitasking-panel.ui`), asset files under `assets/`.
- **Integration role:** Supplies in-binary resources loaded by `gtk_widget_class_set_template_from_resource()` and `cc_illustrated_row_set_resource()`.
- **Risks:** Missing/misnamed files cause runtime template/resource load failures.
- **Study notes:** Prefix/path must stay aligned with hardcoded resource paths in `.blp` and `.c`.

