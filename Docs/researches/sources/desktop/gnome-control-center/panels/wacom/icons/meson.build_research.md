# Research: sources/desktop/gnome-control-center/panels/wacom/icons/meson.build

Source group: `group-010143-75a7729ca36c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/wacom/icons/meson.build`

**Purpose**
- Declares installation of the Wacom panel symbolic icon into the system icon theme hierarchy during build/install.

**Important symbols / configuration**
- `install_data(...)`: Meson install rule for non-compiled assets.
- Source asset: `scalable/org.gnome.Settings-wacom-symbolic.svg`
- `install_dir: join_paths(control_center_icondir, 'hicolor', 'scalable', 'apps')`
  - Uses `control_center_icondir` (defined elsewhere in parent Meson config) as base icon root.
  - Targets `hicolor/scalable/apps`, the standard location for app/panel icons.

**Dependencies**
- Meson build system functions: `install_data`, `join_paths`.
- Existing SVG file at the specified relative path.
- Upstream definition of `control_center_icondir`.

**Integration role**
- Connects Wacom panel icon asset packaging to GNOME Control Center installation layout.
- Ensures runtime icon lookup can resolve `org.gnome.Settings-wacom-symbolic` via icon theme conventions.

**Risks**
- If `control_center_icondir` is misconfigured, icon installs to wrong prefix and may not appear in UI.
- Renaming/moving the SVG without updating this file causes install-time failure.
- Theme cache/update behavior is external; missing icon refresh may appear as stale UI after install.

**Study notes**
- This file is purely packaging metadata, not rendering logic.
- To trace final icon usage, follow icon name references in Wacom panel UI code and desktop resources.
- Verify install result with staged install (`DESTDIR`) and inspect expected path under `.../hicolor/scalable/apps/`.

