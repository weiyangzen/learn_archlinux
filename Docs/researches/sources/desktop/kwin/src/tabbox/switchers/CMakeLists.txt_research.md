# Research: sources/desktop/kwin/src/tabbox/switchers/CMakeLists.txt

Source group: `group-011446-475fe6adb3b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/tabbox/switchers/CMakeLists.txt`

### Purpose
Defines install-time packaging for a tabbox switcher asset in KWin, specifically ensuring the `thumbnail_grid` directory is deployed into KWin’s tabbox data location.

### Important symbols / configuration
- `TABBOX_DIR`: set to `${KDE_INSTALL_DATADIR}/kwin-wayland/tabbox`.
- `install(DIRECTORY thumbnail_grid DESTINATION ${TABBOX_DIR})`: installs the full `thumbnail_grid` directory tree.

### Dependencies
- CMake install logic (`install(...)`).
- KDE install path variable `KDE_INSTALL_DATADIR` (provided by KDE/ECM build environment).
- Presence of local source directory `thumbnail_grid` at configure/install time.

### Integration role
This file connects source-side switcher assets to runtime filesystem layout so KWin Wayland can find tabbox switcher resources under the standard shared data prefix.

### Risks
- If `thumbnail_grid` is renamed/moved without updating this file, install will fail or ship incomplete assets.
- Misconfigured `KDE_INSTALL_DATADIR` could place resources in a nonstandard path, causing runtime lookup failures.
- Only `thumbnail_grid` is installed here; additional switchers would require explicit install entries.

### Study notes
- Verify how KWin resolves tabbox switcher paths at runtime to confirm this destination matches lookup expectations.
- Check sibling `CMakeLists.txt` files for other switcher installs to understand full switcher packaging strategy.


