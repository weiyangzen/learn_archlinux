# Research: sources/desktop/gnome-control-center/panels/online-accounts/icons/meson.build

Source group: `group-010066-4da0ee31622c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gnome-control-center/panels/online-accounts/icons/meson.build`

### Purpose
Defines installation of the Online Accounts panel symbolic icon into the GNOME icon theme hierarchy during build/install.

### Important symbols / configuration
- `install_data(...)`: Meson directive to install a static asset.
- Source asset:
  - `scalable/org.gnome.Settings-online-accounts-symbolic.svg`
- `install_dir: join_paths(control_center_icondir, 'hicolor', 'scalable', 'apps')`:
  - Uses `control_center_icondir` (defined elsewhere) as base.
  - Targets standard `hicolor/scalable/apps` icon location.

### Dependencies
- Meson build system functions: `install_data`, `join_paths`.
- Variable `control_center_icondir` must be set by parent Meson scope.
- Presence of the SVG file at the specified relative path.

### Integration role
This file wires the Online Accounts icon into GNOME Control Center packaging so the panel has the correct symbolic app icon at runtime via icon theme lookup.

### Risks
- Missing/renamed SVG path causes install-time failure.
- Incorrect `control_center_icondir` value installs icon to wrong prefix, leading to missing icon in UI.
- Theme path assumptions (`hicolor/scalable/apps`) must stay aligned with GNOME icon lookup conventions.

### Study notes
- This is purely an install rule; no icon generation or transformation occurs.
- To trace final icon resolution, inspect where `control_center_icondir` is defined and how panel metadata references `org.gnome.Settings-online-accounts-symbolic`.

