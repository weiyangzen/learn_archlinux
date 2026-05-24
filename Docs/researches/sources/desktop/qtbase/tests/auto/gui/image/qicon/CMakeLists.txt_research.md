# Research: sources/desktop/qtbase/tests/auto/gui/image/qicon/CMakeLists.txt

Source group: `group-016122-427d574c26ee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/image/qicon/.gitignore`

- **Purpose**: Ignores the built test binary `tst_qicon` in this test directory.
- **Important symbols/configuration**: Single entry `tst_qicon`.
- **Dependencies**: None.
- **Integration role**: Keeps repo clean when this auto test is built locally/out-of-tree with generated executable in source dir.
- **Risks**: If build output name changes, stale binaries may stop being ignored.
- **Study notes**: Confirms this folder is intended to build a standalone test executable.

## `sources/desktop/qtbase/tests/auto/gui/image/qicon/CMakeLists.txt`

- **Purpose**: Build/configure the `tst_qicon` auto test and embed required icon/theme test assets.
- **Important symbols/configuration**:
  - Standalone guard: initializes project when not in full Qt build.
  - `file(GLOB_RECURSE ...)` collects test data from `icons/`, `second_icons/`, `fallback_icons/`, and `*.png/*.svg/*.svgz`.
  - `add_subdirectory(plugin)` and `add_dependencies(tst_qicon TestIconPlugin)` ensure plugin-based theme tests work.
  - `qt_internal_add_test(tst_qicon ...)` links `Qt::Gui`, `Qt::GuiPrivate`, `TestIconPlugin`; conditionally links `Qt::Widgets`.
  - `qt_internal_add_resource(...)` embeds explicit resource file list (themes, images, source file).
- **Dependencies**:
  - Qt internal test build macros.
  - `Qt::Gui`, `Qt::GuiPrivate`, optional `Qt::Widgets`.
  - Local `plugin` subproject producing `TestIconPlugin`.
- **Integration role**: Central test harness wiring for resource-based, filesystem-based, and plugin-based `QIcon` behavior tests.
- **Risks**:
  - `GLOB_RECURSE` can silently include unintended files and is sensitive to asset layout drift.
  - Hardcoded resource list can get out of sync with tests if files are moved/renamed.
- **Study notes**: Resource packing is critical here; many test paths in `tst_qicon.cpp` depend on `:/...` aliases from this file.

## `sources/desktop/qtbase/tests/auto/gui/image/qicon/image.png`

- **Purpose**: Primary square PNG fixture used by many `QIcon` size/format tests.
- **Important symbols/configuration**: PNG header indicates a **128x128** RGBA image (`IHDR` width/height `0x80`).
- **Dependencies**: Loaded via resource path `:/image.png` and via filesystem path from `QFINDTESTDATA`.
- **Integration role**: Baseline icon source for `actualSize`, `isNull` (supported format path), streaming, add/detach, and other pixmap selection checks.
- **Risks**:
  - If replaced with different dimensions or format, many expected size assertions will fail.
  - Binary fixture corruption would produce cascading false negatives across unrelated test cases.
- **Study notes**: Treat as canonical “good PNG” for this suite.

## `sources/desktop/qtbase/tests/auto/gui/image/qicon/rect.png`

- **Purpose**: Non-square PNG fixture to validate aspect-ratio handling.
- **Important symbols/configuration**: PNG header indicates **20x40** image (`IHDR` width `0x14`, height `0x28`).
- **Dependencies**: Loaded as `:/rect.png` and by discovered test data.
- **Integration role**: Drives edge cases in `actualSize_data`/`actualSize2_data` where icon fitting/scaling decisions differ from square assets.
- **Risks**:
  - Changing aspect ratio or size invalidates multiple expected outputs (`15x30`, `20x40`, etc.).
- **Study notes**: This is the key fixture for verifying “no stretching, preserve ratio” behavior.

## `sources/desktop/qtbase/tests/auto/gui/image/qicon/tst_qicon.cpp`

- **Purpose**: Comprehensive Qt auto test for `QIcon` behavior across sizing, mode/state matching, theme lookup, cache behavior, serialization, DPR handling, and plugin theme integration.
- **Important symbols/configuration**:
  - Class `tst_QIcon` with many `private slots` test cases.
  - Fixture paths:
    - `m_pngImageFileName` from `QFINDTESTDATA("image.png")`
    - `m_pngRectFileName` from `QFINDTESTDATA("rect.png")`
    - `m_sourceFileName = ":/tst_qicon.cpp"` for unsupported-format checks.
  - DPR-sensitive guards (`QSKIP` for unspecified/non-integer DPR cases).
  - `bestMatch()` explicitly mirrors `QPixmapIconEngine::bestMatch()` logic (high regression sensitivity).
  - Theme tests:
    - `fromTheme()`, `fromThemeCache()`, `fromThemeConstant()`
    - fallback search paths/theme names
    - cache invalidation via mtime changes
    - optional external tool `gtk-update-icon-cache` via `QProcess`.
  - Plugin integration:
    - `Q_IMPORT_PLUGIN(TestIconPlugin)`
    - `themeFromPlugin_data/themeFromPlugin` tests plugin-provided themes and case-insensitive mapping behavior expectations.
- **Dependencies**:
  - Qt Test (`QTest`), GUI stack (`QIcon`, `QPixmap`, `QPainter`, `QImageReader`), private icon engine header, optional `QProcess`.
  - Resource assets from CMake resource section.
  - `TestIconPlugin` target and plugin metadata.
  - Platform icon/theme environment may influence some branches.
- **Integration role**: Acts as regression net for `QIcon` engine behavior spanning resource icons, file icons, themed icons, fallback resolution, serialization, and high-DPI policy.
- **Risks**:
  - Environment sensitivity: system theme availability can alter outcomes (partially mitigated by conditional logic).
  - Time-based cache test (`qWait(1000)`) may still be flaky on filesystems with coarse/odd timestamps.
  - Private header usage (`qabstractfileiconengine_p.h`) ties test assumptions to Qt internals.
  - Potential typo in `task223279_inconsistentAddFile()` (`pm2` uses `icon1.pixmap`), reducing intended coverage of `icon2`.
- **Study notes**:
  - Read alongside `QPixmapIconEngine` implementation when changing selection/matching logic.
  - Theme/cache tests are high-value for Linux desktop interoperability and icon cache semantics.
  - DPR logic is explicit: no upscaling expectations and DPR-based downscaling behavior are intentional contract points.

