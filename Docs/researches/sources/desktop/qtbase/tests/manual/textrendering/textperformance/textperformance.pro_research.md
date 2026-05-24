# Research: sources/desktop/qtbase/tests/manual/textrendering/textperformance/textperformance.pro

Source group: `group-017331-1ce2115e7f6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/textrendering/textperformance/CMakeLists.txt`

- **Purpose**: Declares a Qt manual test executable named `textperformance` for text rendering performance exploration.
- **Important symbols/config**
  - `qt_internal_add_manual_test(textperformance ...)`
  - `GUI` target type
  - `SOURCES: main.cpp`
  - `LIBRARIES: Qt::Gui, Qt::Widgets`
- **Dependencies**: Qt internal CMake API + Qt Gui/Widgets modules.
- **Integration role**: Build-system entry for Qt’s CMake-based test tree (`tests/manual/textrendering/...`), not an automated unit test.
- **Risks/notes**
  - Uses Qt-internal macro (`qt_internal_add_manual_test`), so portability outside Qt’s own build environment is limited.
  - Manual test implies no CI assertions by default.
- **Study notes**: Compare with `.pro` file to understand dual build-system support (CMake + qmake).

## `sources/desktop/qtbase/tests/manual/textrendering/textperformance/main.cpp`

- **Purpose**: Interactive/manual stress tool that continuously repaints text in different scenarios and shows approximate FPS.
- **Important symbols/config**
  - `FontBlaster : QWidget` with `Q_OBJECT`
  - Mode table:
    - `"Qt rocks!!!"` → `paintDifferentFontStyles`
    - `"Latin"` → `paintLongLatinText`
    - `"International"` → `paintInternationalText`
  - `lastMeasurementsCount = 50` rolling window for FPS estimate.
  - `QTimer::singleShot(0, this, SLOT(repaint()))` drives continuous repaint loop.
  - `#undef QT_NO_FOREACH` keeps legacy `foreach` usage enabled in this file.
  - `#include "main.moc"` enables moc output in single-file build pattern.
- **Dependencies**
  - Qt Widgets app stack: `QApplication`, `QWidget`, `QPainter`, `QFontDatabase`, `QElapsedTimer`, `QTimer`, random generation APIs.
- **Integration role**
  - Runtime core of the manual benchmark binary.
  - Exercises multiple text subsystems: glyph cache pressure, layout/word-wrap, font fallback/merging across writing systems.
- **Risks**
  - Continuous zero-delay repaint can saturate CPU/GPU and is not representative of normal app pacing.
  - FPS metric is coarse and includes full paint path overhead; not a microbenchmark.
  - Randomized content/fonts make runs less reproducible.
  - Legacy `foreach` macro pattern is intentionally non-modern and may hinder future refactors.
- **Study notes**
  - Good probe for relative rendering-path stress, not absolute performance claims.
  - Mode switching via mouse/key events clears measurement history, so warm-up effects matter.
  - International mode excludes Ogham/Runic explicitly when building sample corpus.

## `sources/desktop/qtbase/tests/manual/textrendering/textperformance/textperformance.pro`

- **Purpose**: qmake project definition for the same manual test.
- **Important symbols/config**
  - `QT += widgets`
  - `SOURCES = main.cpp`
- **Dependencies**: qmake toolchain + Qt Widgets module.
- **Integration role**: Legacy/alternate build path alongside CMake for this manual test.
- **Risks/notes**
  - Minimal config; assumes defaults from Qt test environment.
  - Potential drift risk versus CMake config if one side changes and the other is not updated.
- **Study notes**: Useful for understanding Qt’s transitional support across build systems in test utilities.

