# Research: sources/desktop/qtbase/tests/manual/cocoa/qsystemtrayicon/macsystray32x32.png

Source group: `group-017067-82b1e87c2746`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/cocoa/qsystemtrayicon/CMakeLists.txt`
- **Purpose**: Defines a Qt **manual test** binary `qsystemtrayicon` for Cocoa/macOS behavior checks of `QSystemTrayIcon` icon sizing/selection.
- **Important symbols/configuration**:
  - `qt_internal_add_manual_test(qsystemtrayicon ...)` builds `main.cpp` with `GUI`.
  - Links `Qt::Gui` and `Qt::Widgets`.
  - `icons_resource_files` lists 7 PNG assets.
  - `qt_internal_add_resource(... PREFIX "/" FILES ...)` embeds icons into Qt resource system (`:/...` paths).
- **Dependencies**: Qt internal CMake API (`qt_internal_add_manual_test`, `qt_internal_add_resource`), Widgets module, image assets.
- **Integration role**: Build-system entry for Qt6/internal CMake test infrastructure; feeds resources used by `main.cpp`.
- **Risks**:
  - Resource list drift vs `icons.qrc`/actual files can break runtime icon loading.
  - Uses Qt internal macros; not portable for external projects without Qt’s internal build setup.
- **Study notes**: Compare with `.pro` file for dual build-system maintenance burden.

## FILE: `sources/desktop/qtbase/tests/manual/cocoa/qsystemtrayicon/icons.qrc`
- **Purpose**: qmake-era resource collection for the same icon assets.
- **Important symbols/configuration**:
  - `<qresource prefix="/">` makes resources reachable as `:/macsystray*.png`.
  - Includes same 7 icon files as CMake list.
- **Dependencies**: Qt Resource Compiler (RCC), files located beside `icons.qrc`.
- **Integration role**: Used by `qsystemtrayicon.pro`; redundant/parallel to CMake resource declaration.
- **Risks**:
  - Divergence from CMake resource list can cause inconsistent behavior across build systems.
- **Study notes**: Validate that file ordering differences do not affect test intent (Qt icon lookup usually by size, not list order).

## FILE: `sources/desktop/qtbase/tests/manual/cocoa/qsystemtrayicon/macsystray16x16.png`
- **Purpose**: Small tray-icon candidate (power-of-two/small scenario).
- **Important symbols/configuration**: PNG RGBA, IHDR indicates **16x16**.
- **Dependencies**: Loaded via Qt resource system.
- **Integration role**: Used in `PowerOfTwo` and `Small` test cases in `main.cpp`.
- **Risks**: Too small for HiDPI menu bar rendering; may expose scaling blur.
- **Study notes**: Binary content not human-readable here; visual motif unknown.

## FILE: `sources/desktop/qtbase/tests/manual/cocoa/qsystemtrayicon/macsystray18x18.png`
- **Purpose**: Recommended-size square tray icon sample.
- **Important symbols/configuration**: PNG RGBA, IHDR **18x18**.
- **Dependencies**: Qt resource lookup.
- **Integration role**: Paired with 36x36 in `Square` case to provide normal + high-density candidate sizes.
- **Risks**: If asset lacks sufficient contrast, tray visibility judgments may be misleading.
- **Study notes**: Filename aligns with comment in code about “18 device-independent pixels or less”.

## FILE: `sources/desktop/qtbase/tests/manual/cocoa/qsystemtrayicon/macsystray25x15.png`
- **Purpose**: Rectangular icon variant at nominal size.
- **Important symbols/configuration**: PNG RGBA, IHDR **25x15**.
- **Dependencies**: Resource system.
- **Integration role**: Used with 50x30 in `Rectangular` case.
- **Risks**: Non-square tray icons may be cropped or padded by platform style rules.
- **Study notes**: Useful for testing aspect-ratio handling on macOS status bar.

## FILE: `sources/desktop/qtbase/tests/manual/cocoa/qsystemtrayicon/macsystray32x32.png`
- **Purpose**: Mid-size power-of-two icon candidate.
- **Important symbols/configuration**: PNG RGBA, IHDR **32x32**.
- **Dependencies**: Resource system.
- **Integration role**: `PowerOfTwo` scenario (16/32/64 set).
- **Risks**: Not aligned to menu bar target logical size; may trigger downscale artifacts.
- **Study notes**: Helps test Qt’s best-match size selection logic.

## FILE: `sources/desktop/qtbase/tests/manual/cocoa/qsystemtrayicon/macsystray36x36.png`
- **Purpose**: High-density counterpart for square recommended case.
- **Important symbols/configuration**: PNG RGBA, IHDR **36x36**.
- **Dependencies**: Resource system.
- **Integration role**: Combined with 18x18 in `Square` iconset.
- **Risks**: If 2x mapping assumptions change, selection behavior may differ across displays.
- **Study notes**: Likely intended as @2x equivalent for 18 DIP.

## FILE: `sources/desktop/qtbase/tests/manual/cocoa/qsystemtrayicon/macsystray50x30.png`
- **Purpose**: High-density rectangular variant.
- **Important symbols/configuration**: PNG RGBA, IHDR **50x30**.
- **Dependencies**: Resource system.
- **Integration role**: Paired with 25x15 in `Rectangular` case.
- **Risks**: Aspect-ratio and scaling behavior can vary with menu bar thickness / OS version.
- **Study notes**: Good probe for rectangular icon acceptance versus forced templating/cropping.

## FILE: `sources/desktop/qtbase/tests/manual/cocoa/qsystemtrayicon/macsystray64x64.png`
- **Purpose**: Large icon input for stress/downscaling tests.
- **Important symbols/configuration**: PNG RGBA, IHDR **64x64**.
- **Dependencies**: Resource system.
- **Integration role**: Used in `PowerOfTwo` and `UnreasonablyLarge`.
- **Risks**: Very large source can mask issues by relying on downsampling quality instead of correct size provisioning.
- **Study notes**: Explicitly tied to “unreasonably large pixmap” scenario in source comments.

## FILE: `sources/desktop/qtbase/tests/manual/cocoa/qsystemtrayicon/main.cpp`
- **Purpose**: Manual runtime test app that shows a window and tray icon to inspect Cocoa tray rendering/size choice behavior.
- **Important symbols/configuration**:
  - `QApplication`, `QWidget`, `QSystemTrayIcon`, `QIcon`.
  - Local enum `Iconset { Square, Rectangular, PowerOfTwo, Small, UnreasonablyLarge }`.
  - Hardcoded `iconset = Square;` controls scenario at compile-time (no CLI selection).
  - Icons loaded from `:/...` resources via `QIcon::addFile`.
- **Dependencies**: Qt Widgets stack, Qt resource paths from build system.
- **Integration role**: Core executable logic for this manual test directory.
- **Risks**:
  - `case Small:` lacks `break;`, so it falls through and also adds 64x64; this may be intentional or a bug in test clarity.
  - No checks for `QSystemTrayIcon::isSystemTrayAvailable()`.
  - Manual-only (visual verification), not automated assertion-based test.
  - Typo in comment (`reccomended`) and macOS naming inconsistency (“OS X”) indicate legacy maintenance.
- **Study notes**:
  - To extend usefulness, add runtime selection (arg/env) and log chosen pixmap size/devicePixelRatio.
  - Behavior likely platform-sensitive (Cocoa tray icon templating/tinting rules).

## FILE: `sources/desktop/qtbase/tests/manual/cocoa/qsystemtrayicon/qsystemtrayicon.pro`
- **Purpose**: qmake project definition for same manual test.
- **Important symbols/configuration**:
  - `TEMPLATE = app`, `TARGET = qsystemtrayicon`.
  - `QT += widgets`, `SOURCES += main.cpp`, `RESOURCES += icons.qrc`.
- **Dependencies**: qmake toolchain, Qt Widgets, `icons.qrc`.
- **Integration role**: Legacy/parallel build path alongside CMake.
- **Risks**:
  - Dual build metadata (`.pro` + `CMakeLists.txt`) can drift.
  - If Qt deprecates/removes qmake in a workflow, this path may become stale.
- **Study notes**: Useful to compare behavior parity between qmake and CMake resource embedding.

