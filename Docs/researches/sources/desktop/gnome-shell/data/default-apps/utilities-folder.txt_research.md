# Research: sources/desktop/gnome-shell/data/default-apps/utilities-folder.txt

Source group: `group-010207-21357ca32414`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/data/default-apps/app-grid.txt`

- **Purpose**: Defines the default GNOME app grid population/order using desktop entry IDs, plus two folder placeholders.
- **Important symbols/config**:
  - App IDs like `org.gnome.Geary.desktop`, `org.gnome.Settings.desktop`, etc.
  - Special marker lines: `Utilities # folder`, `System # folder` indicate folder nodes in the grid, not direct apps.
  - Ordering is significant: list position implies default icon placement sequence.
- **Dependencies**:
  - Matching `.desktop` files must exist in the desktop database.
  - Folder marker names must match whatever folder-name convention the consumer expects.
- **Integration role**: Top-level default launcher layout source; references folder contents delegated to separate `*-folder.txt` files.
- **Risks**:
  - Missing/renamed desktop IDs cause absent icons.
  - Marker syntax drift (`# folder`) could break folder creation if parser rules change.
  - Inclusion of optional apps (e.g., `Boxes`, `Tour`) may vary by distro package set.
- **Study notes**:
  - Verify where these lists are parsed and whether unknown IDs are ignored or fatal.
  - Confirm localization impact: IDs are stable, display names come from desktop entries.

## `sources/desktop/gnome-shell/data/default-apps/dash.txt`

- **Purpose**: Defines default favorites/pinned apps shown in GNOME dash.
- **Important symbols/config**:
  - Ordered desktop IDs: `Epiphany`, `Calendar`, `Nautilus`, `Software`, `TextEditor`, `Calculator`.
- **Dependencies**:
  - Corresponding `.desktop` files must be installed.
- **Integration role**: Initial dash/favorites seed separate from app grid population.
- **Risks**:
  - Hardcoded browser/editor choices may not match distro defaults.
  - Removed app IDs can leave gaps in initial favorites.
- **Study notes**:
  - Check whether downstream packaging patches this file for alternative defaults.
  - Compare with migration logic for existing user profiles (new installs vs upgrades).

## `sources/desktop/gnome-shell/data/default-apps/system-folder.txt`

- **Purpose**: Defines entries inside the **System** folder referenced by `app-grid.txt`.
- **Important symbols/config**:
  - Comment indicates sorting rule: “Sorted by name as shown in menus, not filename”.
  - Includes legacy/system tools (`nm-connection-editor.desktop`, `org.gnome.SystemMonitor.desktop`, `org.gnome.tweaks.desktop`, etc.).
  - Inline comments document human-facing names.
- **Dependencies**:
  - Requires installed `.desktop` entries for each tool.
  - Some IDs belong to non-GNOME namespaces (`org.freedesktop.*`), so cross-project packaging matters.
- **Integration role**: Curated grouping of admin/diagnostic tools in default launcher taxonomy.
- **Risks**:
  - Apps like Tweaks/Sysprof may be optional; folder may look sparse if not installed.
  - Desktop ID changes (especially freedesktop/legacy tools) can silently degrade defaults.
- **Study notes**:
  - Audit duplicate/overlapping tools with Utilities folder.
  - Validate sort behavior in code vs declared “shown name” policy.

## `sources/desktop/gnome-shell/data/default-apps/utilities-folder.txt`

- **Purpose**: Defines entries inside the **Utilities** folder referenced by `app-grid.txt`.
- **Important symbols/config**:
  - Sorted-by-display-name comment mirrors `system-folder.txt`.
  - Contains both old and new Seahorse IDs:
    - `org.gnome.seahorse.Application.desktop` (old name)
    - `org.gnome.Seahorse.desktop` (current name)
- **Dependencies**:
  - Installed desktop entries for media/viewer/utility apps (`Loupe`, `Showtime`, `Papers`, etc.).
- **Integration role**: Default non-admin utility grouping in launcher.
- **Risks**:
  - Dual Seahorse IDs may produce duplicates if both desktop files exist.
  - Rapidly renamed GNOME apps (`Papers`, `Loupe`, `Showtime`, `Decibels`) are packaging-sensitive.
- **Study notes**:
  - Check whether loader deduplicates semantically same app with different IDs.
  - Track compatibility strategy for renamed core apps across GNOME versions.

