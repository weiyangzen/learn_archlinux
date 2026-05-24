# Research: sources/input/fcitx5/data/icon/CMakeLists.txt

Source group: `group-022544-c95b3c08b4ed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/input/fcitx5/data/icon/CMakeLists.txt`

### Purpose
Defines install rules for Fcitx5 icon assets into the standard `hicolor` icon theme path during build/install.

### Important symbols / configuration
- `foreach(size 16 22 24 32 48 128) ... endforeach(...)`
  - Iterates fixed raster icon sizes.
  - Installs each `${size}x${size}` directory.
- `install(DIRECTORY ... DESTINATION "${CMAKE_INSTALL_DATADIR}/icons/hicolor")`
  - Uses `CMAKE_INSTALL_DATADIR` (typically `share`) to place assets under `.../icons/hicolor`.
- Exclude patterns:
  - `PATTERN .* EXCLUDE` / `PATTERN ".*" EXCLUDE` to skip hidden files.
  - `PATTERN *~ EXCLUDE` / `PATTERN "*~" EXCLUDE` to skip editor backup files.
- Separate install rule for `scalable` directory (typically SVG icons).

### Dependencies
- CMake install machinery (`install`, `foreach`).
- Pre-existing source directories:
  - `16x16`, `22x22`, `24x24`, `32x32`, `48x48`, `128x128`, `scalable`.
- GNUInstallDirs-style variable provisioning for `CMAKE_INSTALL_DATADIR`.

### Integration role
- Part of packaging/install stage for UI assets.
- Ensures icon lookup compatibility with desktop environments by targeting `hicolor` theme hierarchy.
- Supports both bitmap and scalable icon variants for different DPI/rendering contexts.

### Risks / edge cases
- Hardcoded size list: new icon sizes require manual CMake update.
- Missing source directories at configure/install time could break packaging or produce incomplete installs.
- Pattern quoting differs between rules (`.*` vs `"."*` style); functionally similar here, but inconsistent style can confuse maintenance.

### Study notes
- This file is install-only (no generation/transformation of icons).
- Good checkpoint when auditing distro packaging paths or missing tray/menu icons after install.
- If downstream changes icon install base, this is the primary file to adjust.

