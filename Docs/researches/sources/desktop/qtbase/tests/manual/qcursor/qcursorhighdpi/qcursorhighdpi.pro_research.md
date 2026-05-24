# Research: sources/desktop/qtbase/tests/manual/qcursor/qcursorhighdpi/qcursorhighdpi.pro

Source group: `group-017228-a0bdd4d54e10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qcursor/qcursorhighdpi/CMakeLists.txt`

- **Purpose**: Defines the Qt 6 manual test target `qcursorhighdpi` for high-DPI cursor behavior checks.
- **Important configuration/symbols**:
  - `qt_internal_add_manual_test(qcursorhighdpi ...)` creates a non-automated test binary from `main.cpp`.
  - Links `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`.
  - `qt_internal_extend_target(... CONDITION WIN32 ...)` adds `user32` only on Windows.
- **Dependencies**:
  - Public Qt GUI/widgets stack plus private Qt internals (`CorePrivate`, `GuiPrivate`), indicating internal DPI/scaling API usage.
  - Windows-specific system library for cursor metrics.
- **Integration role**:
  - Build-system entrypoint for Qt’s manual cursor/DPI regression investigation under `tests/manual`.
- **Risks**:
  - Reliance on private Qt modules can break with internal API refactors.
  - Platform-conditional behavior means parity issues may hide outside Windows.
- **Study notes**:
  - Compare with `.pro` file to track Qt 5/Qt 6 dual build maintenance.
  - Private-module linkage is a key signal this test probes implementation details, not just public API.

---

### `sources/desktop/qtbase/tests/manual/qcursor/qcursorhighdpi/main.cpp`

- **Purpose**: Interactive/manual visual test app for cursor size/rendering correctness in multi-screen, high-DPI setups; also exercises drag pixmap behavior with DPR-aware hotspots.
- **Important symbols/components**:
  - `screenInfo(const QWidget*)`: Reports screen name, resolution, DPR, logical DPI, `QHighDpiScaling` factor, and on Windows `SM_CXCURSOR/SM_CYCURSOR`.
  - Cursor factories:
    - `paintPixmap`, `pixmapCursor`
    - `paintBitmaps`, `bitmapCursor`
    - `pixmapCursorDevicePixelRatio`, `bitmapCursorDevicePixelRatio`
  - `DraggableLabel`: Starts `QDrag` with image mime data; optional circular mask when Shift is pressed; sets DPR-correct hotspot.
  - `VerticalRuler`: Paints 10-DIP tick ruler for visual size comparison.
  - `MainWindow`: Builds cursor grid, adds custom cursor variants, shows per-window screen diagnostics, updates on `QWindow::screenChanged`.
  - `main`: Creates one window per screen (or primary only via `-p`), positions each near target screen center.
- **Dependencies**:
  - Qt widgets/GUI classes (`QApplication`, `QMainWindow`, layouts, `QCursor`, `QDrag`, `QScreen`, `QWindow`).
  - Private Qt header: `private/qhighdpiscaling_p.h`.
  - QPA header: `qpa/qplatformwindow.h` (included, not prominently used in shown logic).
  - Windows API via `qt_windows.h` for system cursor metric retrieval.
- **Integration role**:
  - Manual diagnostic tool for developers validating cursor scaling across screens/platforms and checking custom cursor/drag behavior under DPR transforms.
- **Risks / edge cases**:
  - Manual-only: no assertions, easy to miss regressions without human inspection.
  - Uses private APIs (`QHighDpiScaling`) and legacy constructs (`SIGNAL/SLOT`, `Q_DECL_OVERRIDE`, `Q_NULLPTR`) for Qt4/Qt5 compatibility intent; maintenance friction in newer Qt.
  - `VerticalRuler` width uses `screen()` in constructor; screen association timing may vary by platform/window lifecycle.
  - Cursor interpretation can differ by OS cursor theme/compositor; visual results are platform-dependent.
- **Study notes**:
  - Focus review on DPR-sensitive paths: `QPixmap::setDevicePixelRatio`, bitmap DPR assignment, drag hotspot normalization.
  - Test matrix should include mixed-DPI multi-monitor setups and window moves across screens to validate `screenChanged` updates.
  - `-p` flag is useful for isolating primary-screen behavior versus all-screen behavior.

---

### `sources/desktop/qtbase/tests/manual/qcursor/qcursorhighdpi/qcursorhighdpi.pro`

- **Purpose**: qmake project definition for the same manual test (legacy/compat build path).
- **Important configuration/symbols**:
  - `TEMPLATE = app`
  - `QT = core gui gui-private core-private widgets`
  - `CONFIG -= app_bundle`
  - `SOURCES += main.cpp`
  - `win32: LIBS += -luser32`
- **Dependencies**:
  - Mirrors CMake dependencies, including private Qt modules and Windows `user32`.
- **Integration role**:
  - Supports qmake-based builds alongside CMake during transition or compatibility workflows.
- **Risks**:
  - Dual build metadata (`CMakeLists.txt` + `.pro`) can drift if one side is updated without the other.
- **Study notes**:
  - Keep this file synchronized with CMake linkage/source changes to avoid inconsistent behavior across build systems.

