# Research: sources/desktop/gnome-control-center/panels/bluetooth/bluetooth-panel-scenario-tester.py

Source group: `group-010025-47011b9205d8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/bluetooth/bluetooth-panel-scenario-tester.py`

- **Purpose**: Local/manual scenario harness for GNOME Bluetooth panel behavior under mocked D-Bus services (`bluez5` and `gsd-rfkill`), with interactive toggles via terminal menu.
- **Important symbols/config**:
  - `GccDBusTestCase.setUpClass()` spins up isolated system/session buses (`Gio.TestDBus`) and points `DBUS_SYSTEM_BUS_ADDRESS` / `DBUS_SESSION_BUS_ADDRESS` to them.
  - `start_from_template()` / `start_from_local_template()` boot dbusmock services; local template lookup via `dbusmock-templates/`.
  - State mutation methods: `toggle_hw_rfkill()`, `toggle_airplane_mode()`, `set_unpowered()`, `unplug_default_adapter()`.
  - UI launch path: `wrap_call()` runs `gnome-control-center -v bluetooth` and honors `META_DBUS_RUNNER_WRAPPER` (e.g., `gdb`).
- **Dependencies**: `dbus`, `dbusmock`, `Gio/GLib` (PyGObject), `consolemenu`, subprocess tooling; assumes dbusmock BlueZ template plus local rfkill template exists.
- **Integration role**: Reproduces edge-state transitions expected by panel logic (no adapter, hw block, airplane mode, unpowered adapter, varied devices) for manual QA/debug.
- **Risks**:
  - Heavy reliance on env mutation and external binaries; brittle in CI/minimal environments.
  - Broad `except:` in `adapter_exists()` can hide real failures.
  - Potential teardown leakage if unexpected exceptions occur outside guarded path.
- **Study notes**:
  - Compare scenario toggles against `adapter_status_changed_cb()` decision tree in panel C code.
  - Device fixtures include long-name/unclassified cases, useful for UI stress checks.

---

## `sources/desktop/gnome-control-center/panels/bluetooth/bluetooth.gresource.xml`

- **Purpose**: Declares GResource bundle path for Bluetooth panel UI resource.
- **Important symbols/config**:
  - Resource prefix: `/org/gnome/control-center/bluetooth`.
  - Includes `cc-bluetooth-panel.ui` with `xml-stripblanks` preprocessing.
- **Dependencies**: Consumed by `gnome.compile_resources` in Meson and loaded at runtime from C.
- **Integration role**: Bridges build-produced UI XML into runtime template loading.
- **Risks**: Prefix/path mismatch would break `gtk_widget_class_set_template_from_resource()`.
- **Study notes**: Verify generated `.ui` filename from blueprint compile matches this entry exactly.

---

## `sources/desktop/gnome-control-center/panels/bluetooth/cc-bluetooth-panel.blp`

- **Purpose**: Blueprint UI template for `CcBluetoothPanel` layout and state pages.
- **Important symbols/config**:
  - Template root: `$CcBluetoothPanel: $CcPanel`.
  - Key widgets bound in C: `enable_switch`, `header_box`, `settings_widget`, `stack`.
  - Stack pages encode panel states: `no-devices-page`, `disabled-page`, `airplane-page`, `hw-airplane-page`, `bluetooth-page`.
  - Signal bindings to C callbacks: `state-set`, `clicked`, `panel-changed`, `adapter-status-changed`.
- **Dependencies**: GTK4 + libadwaita (`Adw`), `BluetoothSettingsWidget`, gettext `_()` strings.
- **Integration role**: Declarative front-end for C controller logic; C selects stack page and switch state.
- **Risks**:
  - Callback signature drift between BLP and C breaks runtime signal hookup.
  - Translation text changes can affect UX clarity across states.
- **Study notes**: Map each page to the exact branch in `adapter_status_changed_cb()` for behavior validation.

---

## `sources/desktop/gnome-control-center/panels/bluetooth/cc-bluetooth-panel.c`

- **Purpose**: Core controller for Bluetooth settings panel state, rfkill D-Bus integration, and UI synchronization.
- **Important symbols/config**:
  - `struct _CcBluetoothPanel`: holds template widgets and rfkill/property proxies plus cached booleans.
  - `enable_switch_state_set_cb()`: writes `BluetoothAirplaneMode` via `org.freedesktop.DBus.Properties.Set` (`!state` mapping).
  - `adapter_status_changed_cb()`: central state machine selecting page, switch sensitivity, and switch active state.
  - `airplane_mode_changed()`: refreshes cached rfkill properties from proxy cache.
  - `airplane_mode_off_button_clicked_cb()`: sets global `AirplaneMode` false.
  - Class/template wiring in `cc_bluetooth_panel_class_init()`; proxy init + signal connection in `cc_bluetooth_panel_init()`.
- **Dependencies**: libadwaita/GTK4, `bluetooth-settings-widget`, GNOME Control Center shell APIs, session D-Bus service `org.gnome.SettingsDaemon.Rfkill`.
- **Integration role**: Connects GNOME shell panel framework, Bluetooth widget, and rfkill daemon into one coherent UX.
- **Risks**:
  - Assumes rfkill cached properties are present and typed; missing properties could cause invalid variant access.
  - Asynchronous Set callback updates switch state after call completion; race potential with rapid user toggles.
  - Uses session-bus rfkill service; failures degrade panel functionality.
- **Study notes**:
  - The “enabled” UI maps to `BluetoothAirplaneMode = false`, not direct adapter power; adapter power is also enforced on success.
  - Decision ordering prioritizes hardware block and global airplane mode over adapter power.

---

## `sources/desktop/gnome-control-center/panels/bluetooth/cc-bluetooth-panel.h`

- **Purpose**: Public type declaration for Bluetooth panel GObject.
- **Important symbols/config**:
  - `CC_TYPE_BLUETOOTH_PANEL`
  - `G_DECLARE_FINAL_TYPE (CcBluetoothPanel, ..., CcPanel)`
- **Dependencies**: `CcPanel` base via `shell/cc-shell.h`; GLib type system macros.
- **Integration role**: Exposes panel type for registration/instantiation in control-center panel framework.
- **Risks**: Minimal; mostly ABI/type declaration surface.
- **Study notes**: Final type indicates no subclassing expected in-tree.

---

## `sources/desktop/gnome-control-center/panels/bluetooth/gnome-bluetooth-panel.desktop.in`

- **Purpose**: Desktop entry metadata for launching the Bluetooth panel.
- **Important symbols/config**:
  - `Exec=gnome-control-center bluetooth`
  - `NoDisplay=true` (panel entry, not standalone app launcher)
  - Categorization and discoverability keywords.
- **Dependencies**: Processed through Meson i18n merge into installable `.desktop`.
- **Integration role**: Enables shell/settings integration and search indexing for panel activation.
- **Risks**:
  - Incorrect `Exec` token or categories harms discoverability/routing.
  - `OnlyShowIn` scope may omit environments outside GNOME/Unity.
- **Study notes**: Keywords include sharing/obex hints, useful for search behavior expectations.

---

## `sources/desktop/gnome-control-center/panels/bluetooth/meson.build`

- **Purpose**: Build definition for Bluetooth panel resources, code, desktop file, and static library inclusion.
- **Important symbols/config**:
  - Adds panel to `panels_list` via `cappletname`.
  - `i18n.merge_file()` generates localized desktop file.
  - Blueprint pipeline: `.blp` -> `.ui` via `blueprint_compiler batch-compile`.
  - `gnome.compile_resources()` compiles gresource XML and generated UI into C resource object.
  - `panels_libs += static_library(...)` with `common_deps + [gnome_bluetooth_dep]`.
- **Dependencies**: Meson features (`fs`, `custom_target`), blueprint compiler, GNOME Meson module, `gnome_bluetooth_dep`.
- **Integration role**: Ensures UI/resources are generated before compile and links panel into control-center build graph.
- **Risks**:
  - Build-order coupling between blueprint output and resource compile can break if filenames diverge.
  - Missing `blueprint_compiler` or dependency mismatch fails panel build.
- **Study notes**:
  - Resource generation depends on compiled UI artifacts, not source `.blp` directly; this is key when debugging missing template errors.

