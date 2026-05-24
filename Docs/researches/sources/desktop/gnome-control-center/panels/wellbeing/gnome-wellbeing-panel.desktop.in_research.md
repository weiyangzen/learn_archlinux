# Research: sources/desktop/gnome-control-center/panels/wellbeing/gnome-wellbeing-panel.desktop.in

Source group: `group-010146-a2a55f5d1d05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/wellbeing/cc-wellbeing-panel.h`

- **Purpose:** Declares the Wellbeing panel GObject type for GNOME Control Center.
- **Important symbols/config:**
  - `CC_TYPE_WELLBEING_PANEL`
  - `G_DECLARE_FINAL_TYPE (CcWellbeingPanel, ..., CcPanel)` indicates a final (non-subclassable) panel type derived from `CcPanel`.
- **Dependencies:** `gio/gio.h`, `shell/cc-panel.h`, GLib type macros (`G_BEGIN_DECLS`/`G_END_DECLS`).
- **Integration role:** Public header that exposes the panel type to the control-center panel loader/build and any internal users needing the type ID.
- **Risks/constraints:** Minimal logic here; main risk is API/type mismatch with implementation in `cc-wellbeing-panel.c`.
- **Study notes:** Use this as the type anchor when tracing panel registration and class init in implementation files.

---

## `sources/desktop/gnome-control-center/panels/wellbeing/gnome-wellbeing-panel.desktop.in`

- **Purpose:** Desktop entry template for launching/opening the Wellbeing panel via `gnome-control-center wellbeing`.
- **Important symbols/config:**
  - `Exec=gnome-control-center wellbeing`
  - `NoDisplay=true` (hidden from app menus; still discoverable by settings plumbing/search)
  - `Categories=...X-GNOME-Settings-Panel...`
  - Search `Keywords` for settings lookup.
- **Dependencies:** Processed by Meson i18n merge (`.desktop.in` → localized `.desktop`).
- **Integration role:** Makes the panel discoverable to shell/settings infrastructure and search indexing.
- **Risks/constraints:** Incorrect `Exec`, icon name, or category metadata can break discoverability or panel routing; translator notes around icon/semicolon-delimited keywords are critical.
- **Study notes:** Confirm final installed desktop file and translated keyword behavior if search issues appear.

---

## `sources/desktop/gnome-control-center/panels/wellbeing/meson.build`

- **Purpose:** Build script for the Wellbeing panel module, UI compilation, resources, DBus codegen, and static library inclusion.
- **Important symbols/config:**
  - Adds panel to `panels_list` via `cappletname`.
  - `i18n.merge_file()` for desktop entry install.
  - Blueprint `.blp` → `.ui` via `blueprint_compiler batch-compile`.
  - `gnome.gdbus_codegen()` from `data/org.gnome.Shell.Wellbeing.xml` with:
    - `interface_prefix: 'org.gnome.Shell.Wellbeing.'`
    - `namespace: 'CcShellWellbeing'`
    - `object_manager: true`
  - `gnome.compile_resources()` for `wellbeing.gresource.xml`.
  - Optional dependency gate: `if enable_malcontent`.
- **Dependencies:** Common panel deps + `json_glib_dep`, optional `malcontent_dep`, GNOME Meson modules, blueprint compiler, GDBus codegen.
- **Integration role:** Central wiring point that turns sources/UI/resources/DBus XML into a linked panel static library in control-center.
- **Risks/constraints:** Build fragility if blueprint outputs/resource entries drift; DBus XML/interface changes can break generated API consumers; feature variance with `enable_malcontent`.
- **Study notes:** For runtime issues, verify generated artifacts (`*.ui`, DBus generated C, resources) and conditional dep paths first.

---

## `sources/desktop/gnome-control-center/panels/wellbeing/wellbeing.gresource.xml`

- **Purpose:** Declares bundled runtime resources for the Wellbeing panel UI and one symbolic icon alias.
- **Important symbols/config:**
  - Resource prefix: `/org/gnome/control-center/wellbeing` for panel UI files.
  - Icon resource prefix: `/org/gnome/Settings/icons/scalable/actions`.
  - Alias mapping: `org.gnome.Settings-screen-time-symbolic.svg` → source SVG in `icons/scalable/`.
- **Dependencies:** Consumes `.ui` files produced from blueprint compilation; compiled by `gnome.compile_resources`.
- **Integration role:** Ensures GTK builder templates and icon asset are embedded and loadable by resource path at runtime.
- **Risks/constraints:** Missing/mismatched filenames between generated `.ui` and resource list will cause runtime UI load failures; alias/name mismatches can break icon lookups.
- **Study notes:** When debugging missing UI/icon errors, cross-check this manifest against Meson blueprint outputs and icon references in code/UI.

