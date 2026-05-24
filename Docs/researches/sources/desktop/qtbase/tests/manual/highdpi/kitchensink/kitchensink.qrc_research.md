# Research: sources/desktop/qtbase/tests/manual/highdpi/kitchensink/kitchensink.qrc

Source group: `group-017193-8773f1289068`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/highdpi/kitchensink/CMakeLists.txt`
- Purpose: Defines the `kitchensink` manual High-DPI test binary in Qt’s CMake build.
- Important symbols/configuration: `qt_internal_add_manual_test(kitchensink ...)`, `DEFINES HAVE_SCREEN_BASE_DPI`, links `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`; resource list wired via `qt_internal_add_resource` with prefix `/`.
- Dependencies: Qt internal CMake APIs and `GuiPrivate` (non-public Qt module).
- Integration role: Primary modern build entry for this test; includes all C++ sources and icon resources used by runtime demos.
- Risks: Private module usage (`Qt::GuiPrivate`) can break across Qt internals; resource list must stay in sync with `.qrc`/qmake file.
- Study notes: Compare with `kitchensink.pro` to track dual-build-system parity.

## FILE: `sources/desktop/qtbase/tests/manual/highdpi/kitchensink/dragwidget.cpp`
- Purpose: Implements a drag-and-drop demo widget used to test High-DPI drag pixmap behavior and hotspot mapping.
- Important symbols/configuration: `FramedLabel`; `DragWidget` event handlers (`dragEnterEvent`, `dragMoveEvent`, `dropEvent`, `mousePressEvent`, `paintEvent`, `timerEvent`, `showEvent`, `hideEvent`); custom MIME key `application/x-hotspot`; optional DPR scaling override using `Shift` modifier.
- Dependencies: Qt Widgets DnD stack (`QDrag`, `QMimeData`, `QDragEnterEvent`, `QDropEvent`), painting APIs, timer/event loop.
- Integration role: One selectable demo (`--draganddrop`) created from `main.cpp` via `DemoContainer<DragWidget>`.
- Risks: Manual child-window lifecycle (`otherWindow` raw pointer, no explicit delete) is test-grade; uses fixed layout constants; behavior intentionally “hacky” for two-window setup.
- Study notes: Good reference for DPI-aware drag pixmap creation (`QPixmap(child->size() * dpr)` + `setDevicePixelRatio`).

## FILE: `sources/desktop/qtbase/tests/manual/highdpi/kitchensink/dragwidget.h`
- Purpose: Declares `DragWidget` and its event-driven interface.
- Important symbols/configuration: Override surface for drag/drop, mouse, paint, timer, show/hide; state fields `dragPos`, `dropPos`, `dragTimer`, `dropTimer`, `otherWindow`.
- Dependencies: `QWidget`, `QBasicTimer`, Qt event forward declarations.
- Integration role: Interface consumed by both `dragwidget.cpp` and `main.cpp`.
- Risks: No QObject macro/signals (fine here); raw pointer ownership is implicit.
- Study notes: Minimal header; almost all behavior lives in `.cpp`.

## FILE: `sources/desktop/qtbase/tests/manual/highdpi/kitchensink/kitchensink.pro`
- Purpose: qmake build recipe for the same manual test app.
- Important symbols/configuration: `QT += widgets gui-private`, `CONFIG += c++11 cmdline`, `DEFINES += HAVE_SCREEN_BASE_DPI`, sources/headers/resources lists.
- Dependencies: qmake toolchain; Qt private GUI module.
- Integration role: Legacy/alternative build path matching CMake target content.
- Risks: Drift risk versus `CMakeLists.txt` (files/defines/libs can diverge).
- Study notes: Confirms intentional support for both CMake and qmake in this test area.

## FILE: `sources/desktop/qtbase/tests/manual/highdpi/kitchensink/kitchensink.qrc`
- Purpose: Qt resource collection for icon assets used across demos.
- Important symbols/configuration: `<qresource prefix="/">` with six PNG files, including `@2x/@3x` variants.
- Dependencies: Qt resource compiler and runtime `:/...` lookup.
- Integration role: Enables consistent resource loading in `main.cpp` and widget demos.
- Risks: Missing/renamed files break runtime icon tests; must match build file lists.
- Study notes: Naming scheme is central to Qt’s automatic high-DPI asset selection behavior.

## FILE: `sources/desktop/qtbase/tests/manual/highdpi/kitchensink/main.cpp`
- Purpose: Main “kitchensink” manual High-DPI test harness with many independent demo widgets and an optional interactive controller.
- Important symbols/configuration: `DemoContainerBase`/`DemoContainer<T>` lazy-instantiation framework; `DemoController` (interactive toggles + global/screen scale sliders); demos including `PixmapPainter`, `TiledPixmapPainter`, `Labels`, `MainWindow`, `StandardIcons`, `Caching`, `Style`, `Fonts`, `IconDrawing`, `Buttons`, `LinePainter`, `DragWidget`, `CursorTester`, `ScreenDisplayer`, `PhysicalSizeTest`, `GraphicsViewCaching`, `MetricsTest`; CLI options for each demo plus `--interactive`.
- Dependencies: Heavy Qt Widgets/Gui stack, resource system, screen APIs; private headers `qhighdpiscaling_p.h` and `qplatformscreen.h`; compile-time macro `HAVE_SCREEN_BASE_DPI`.
- Integration role: Central executable entrypoint; orchestrates demo activation from CLI and interactive UI; validates many High-DPI code paths (icons, pixmaps, DPI metrics, cursor/window positioning, scaling policies).
- Risks: Uses private Qt APIs and internal screen-change event types; manual-test code quality (not production-hardened); potential behavior variance across platforms/backends/styles.
- Study notes: `MetricsTest` is the best diagnostics pane for environment-variable-driven scaling behavior; `DemoController` shows runtime scale-factor mutation hooks (`QHighDpiScaling::setGlobalFactor/setScreenFactor`).

## FILE: `sources/desktop/qtbase/tests/manual/highdpi/kitchensink/qticon16.png`
- Purpose: Base 1x icon asset for High-DPI icon tests.
- Important symbols/configuration: PNG with IHDR 16x16.
- Dependencies: Loaded via Qt resource path (e.g., `:/qticon16.png`).
- Integration role: Baseline low-resolution variant used for comparison against higher-density assets.
- Risks: If visual design diverges from other variants, comparisons become noisy.
- Study notes: Serves as canonical “non-retina” sample in toolbar/tab/icon demos.

## FILE: `sources/desktop/qtbase/tests/manual/highdpi/kitchensink/qticon16@2x.png`
- Purpose: 2x-density variant corresponding to 16dp logical size.
- Important symbols/configuration: PNG with IHDR 32x32 and `@2x` naming convention.
- Dependencies: Qt high-DPI asset resolver.
- Integration role: Lets Qt auto-pick sharper bitmap on high-DPI displays for 16-sized icon requests.
- Risks: Wrong naming or mismatched artwork undermines auto-selection tests.
- Study notes: Used directly and indirectly in button/tab/toolbar icon scenarios.

## FILE: `sources/desktop/qtbase/tests/manual/highdpi/kitchensink/qticon16@3x.png`
- Purpose: 3x-density variant for extended scale-factor testing.
- Important symbols/configuration: PNG with IHDR 48x48 and `@3x` suffix.
- Dependencies: Qt resource + icon selection behavior for non-2x DPR cases.
- Integration role: Expands coverage beyond common 2x setups.
- Risks: Some platforms may not commonly use 3x, so validation is environment-dependent.
- Study notes: Useful when testing fractional/high scale-factor policies and fallback behavior.

## FILE: `sources/desktop/qtbase/tests/manual/highdpi/kitchensink/qticon32.png`
- Purpose: Base 1x icon at larger logical size.
- Important symbols/configuration: PNG with IHDR 32x32.
- Dependencies: Resource system, icon/pixmap loaders.
- Integration role: Baseline for 32-size pixmap/icon painting tests.
- Risks: If paired `@2x` variant is missing/inconsistent, high-DPI rendering quality checks are less meaningful.
- Study notes: Frequently used in `PixmapPainter`, `IconDrawing`, and icon composition paths.

## FILE: `sources/desktop/qtbase/tests/manual/highdpi/kitchensink/qticon32@2x.png`
- Purpose: 2x variant for the 32 logical-size icon family.
- Important symbols/configuration: PNG with IHDR 64x64 and `@2x` naming.
- Dependencies: Qt DPI-aware icon lookup.
- Integration role: Key test asset for verifying crispness when requesting 32 logical pixels on high-DPI screens.
- Risks: Can be confused with plain `qticon64.png` unless DPR semantics are understood.
- Study notes: Distinguish “same pixel dimensions” from “different DPR interpretation by filename”.

## FILE: `sources/desktop/qtbase/tests/manual/highdpi/kitchensink/qticon64.png`
- Purpose: Large 1x icon asset used as a size/scaling comparison case.
- Important symbols/configuration: PNG with IHDR 64x64, no `@Nx` suffix.
- Dependencies: Resource loading/painter scaling.
- Integration role: Compared against `32@2x` to validate behavior differences between large 1x source and high-density variant.
- Risks: Same pixel dimensions as `32@2x` can mask semantic differences if tests only inspect raw size.
- Study notes: In demos, it is intentionally treated as “large low-res” relative to DPR-tagged alternatives.

