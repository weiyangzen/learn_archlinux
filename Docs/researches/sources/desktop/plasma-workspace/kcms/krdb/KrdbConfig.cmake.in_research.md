# Research: sources/desktop/plasma-workspace/kcms/krdb/KrdbConfig.cmake.in

Source group: `group-012580-80e01806f9e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/kcms/krdb/AUTHORS`
- **Purpose:** Historical attribution for KRDB/KControl display configuration work.
- **Important symbols/config:** None (metadata only).
- **Dependencies:** None.
- **Integration role:** Documents ownership lineage; useful for archaeology/blame context, not runtime/build.
- **Risks:** No technical risk; contributor emails are legacy and likely stale.
- **Study notes:** Treat as provenance only; implementation intent must be derived from code/history, not this file.

### `sources/desktop/plasma-workspace/kcms/krdb/CMakeLists.txt`
- **Purpose:** Builds and installs the `krdb` library and its CMake package config/export targets.
- **Important symbols/config:**
  - `add_library(krdb krdb.cpp)`
  - `-DTRANSLATION_DOMAIN="krdb"`
  - Conditional X11 linkage via `if(HAVE_X11) ... XCB::XCB XCB::CURSOR`
  - Package export namespace `PW::` via `krdbLibraryTargets.cmake`
- **Dependencies:**
  - Qt: `Widgets`, `DBus`, `GuiPrivate`
  - KDE Frameworks: `CoreAddons`, `DBusAddons`, `GuiAddons`, `I18n`, `WindowSystem`, `ColorScheme`
  - X11/XCB: `X11::X11`, optional `XCB::*`
- **Integration role:** Makes KRDB consumable both internally and by external CMake consumers through generated `KrdbConfig.cmake` + version file + exported targets.
- **Risks:**
  - `Qt::GuiPrivate` ties to private Qt API (ABI fragility across Qt updates).
  - Dual `install(TARGETS krdb ...)` calls may be intentional but deserve packaging review for duplication side effects.
  - Build behavior diverges with `HAVE_X11`.
- **Study notes:** Verify where `PW::krdb` is consumed and whether private Qt usage can be removed.

### `sources/desktop/plasma-workspace/kcms/krdb/KrdbConfig.cmake.in`
- **Purpose:** Template for installed package config.
- **Important symbols/config:**
  - `@PACKAGE_INIT@`
  - Includes `krdbLibraryTargets.cmake`
- **Dependencies:** CMake package config helpers.
- **Integration role:** Entry point for `find_package(Krdb)` consumers.
- **Risks:** Minimal; assumes target export file is installed in same config dir.
- **Study notes:** Confirm expected package name/use pattern in downstream CMakeLists.

### `sources/desktop/plasma-workspace/kcms/krdb/Messages.sh`
- **Purpose:** Extracts translatable strings into `krdb.pot`.
- **Important symbols/config:** `$XGETTEXT *.cpp -o $podir/krdb.pot`
- **Dependencies:** KDE i18n extraction environment (`XGETTEXT`, `podir`).
- **Integration role:** Localization pipeline hook.
- **Risks:** Only scans `*.cpp` in this directory; misses strings in headers/other paths if any.
- **Study notes:** If string coverage issues appear, extend extraction patterns.

### `sources/desktop/plasma-workspace/kcms/krdb/krdb.cpp`
- **Purpose:** Core runtime exporter that bridges KDE/Plasma settings into X resources, Qt settings, and GTK rc files for cross-toolkit consistency.
- **Important symbols/config:**
  - Entry points: `runRdb(unsigned int flags)`, `xftDpi()`
  - Flag-controlled behavior: `KRdbExportQtColors`, `KRdbExportQtSettings`, `KRdbExportXftSettings`, `KRdbExportGtkTheme`
  - GTK helpers: `gtkEnvVar`, `sysGtkrc`, `userGtkrc`, `writableGtkrc`, `createGtkrc`, `applyGtkStyles`
  - Qt export helpers: `applyQtColors`, `applyQtSettings`
  - X resource merge via `xrdb -merge` and optional `xrdb -query/-load` fallback path
  - X11-only cursor/root-window + Qt timestamp propagation guarded by `#if HAVE_X11`
- **Dependencies:**
  - QtCore/Gui/Widgets/DBus + `QSettings`, `QTemporaryFile`, `QSaveFile`
  - KDE config/system APIs (`KConfig*`, `KColorScheme`, `KWindowSystem`, `KUpdateLaunchEnvironmentJob`)
  - External command dependency: `xrdb`
  - Optional X11/XCB stack
  - C++17 filesystem for gtkrc path probing
- **Integration role:** Acts as compatibility glue so non-KDE apps (X11, GTK, generic Qt) reflect current Plasma theme/font/rendering/cursor settings.
- **Risks:**
  - Heavy environment dependence (`$HOME`, `XDG_DATA_DIRS`, `GTK*_RC_FILES`, X server availability).
  - Runtime shelling out to `xrdb` can fail silently/partially.
  - Mixed Wayland/X11 branches increase behavior variance (DPI/cursor scaling paths differ).
  - Writes config files under user config; malformed/partial writes are mitigated by `QSaveFile`, but downstream parsing expectations still matter.
  - Legacy GTK1/GTK2 rc handling may be increasingly obsolete but still active.
  - `KUpdateLaunchEnvironmentJob` is allocated without explicit lifecycle handling here; relies on framework semantics.
- **Study notes:**
  - Trace callers and flag composition to map which KCMs trigger which exports.
  - Validate actual behavior on Wayland-only sessions (especially Xwayland scaling and `xrdb` interactions).
  - Check whether GTK export paths are still required in current Plasma targets or can be narrowed.

### `sources/desktop/plasma-workspace/kcms/krdb/krdb.h`
- **Purpose:** Public API for KRDB actions and exported functions.
- **Important symbols/config:**
  - `enum KRdbAction` bitmask constants:
    - `KRdbExportColors`
    - `KRdbExportQtColors`
    - `KRdbExportQtSettings`
    - `KRdbExportXftSettings`
    - `KRdbExportGtkTheme`
  - API: `runRdb(unsigned int flags)`, `xftDpi()`
  - Export macro: `KRDB_EXPORT`
- **Dependencies:** Generated `krdb_export.h` for symbol visibility.
- **Integration role:** Contract surface used by callers to request specific export subsets.
- **Risks:** Bitmask API uses `unsigned int` (not scoped enum flags type), so callers can pass invalid/ambiguous combinations.
- **Study notes:** Locate all call sites to document real flag combinations and de facto supported usage patterns.

