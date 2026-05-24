# Research: sources/desktop/qtbase/tests/manual/textrendering/nativetext/nativetext.pro

Source group: `group-017330-5fa45e9545c7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/textrendering/nativetext/CMakeLists.txt`

- **Purpose**
  - Defines a Qt **manual test binary** named `nativetext` for text rendering experiments/comparison.
- **Important symbols/config**
  - `qt_internal_add_manual_test(nativetext ...)` with `main.cpp`.
  - Links private/public Qt libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Widgets`.
  - `qt_internal_extend_target(... CONDITION APPLE ...)` adds Apple frameworks and Objective-C++ compile mode.
- **Dependencies**
  - Qt internal build macros.
  - Apple frameworks on macOS: AppKit, CoreGraphics, Foundation (`FW*` vars).
- **Integration role**
  - CMake-side build entry for this manual test in `qtbase/tests/manual/textrendering`.
  - Enables platform-conditional native text path testing on Darwin.
- **Risks**
  - Depends on private Qt modules (`*Private`) and internal macros; brittle across refactors.
  - Apple-specific compile options can break non-Darwin portability if expanded carelessly.
- **Study notes**
  - Compare with `.pro` file to track qmake/CMake parity during migration/maintenance.

## FILE: `sources/desktop/qtbase/tests/manual/textrendering/nativetext/main.cpp`

- **Purpose**
  - Interactive visual testbed to compare **Qt text rendering** vs **native macOS CoreText rendering** under different fonts/colors/AA settings.
- **Important symbols/config**
  - Global state:
    - `s_mode` toggles `QtRendering` vs `NativeRendering`.
    - `s_text` default sample string includes emoji.
  - `TextRenderer` widget:
    - `paintEvent()` renders to DPR-aware `QImage`, draws baseline guide, then dispatches to `renderQtText()` or `renderNativeText()`.
    - `renderQtText()` uses normal `QPainter::drawText`.
    - `renderNativeText()` (Darwin only) uses Qt private font engine APIs + CoreText (`CTLineDraw`).
  - `TestWidget`:
    - Builds matrix of preview cells (size/color combinations).
    - Live controls: text input, color/font dialogs, `NoAntialias`, `NoSubpixelAntialias`, OpenType `trak` feature toggle.
    - Mode toggle via mouse click or space key.
  - `main()`:
    - Sets `QT_MAX_CACHED_GLYPH_SIZE=97`, starts `QApplication`, shows `TestWidget`.
- **Dependencies**
  - Qt Widgets/Gui/Core.
  - Darwin-only: Foundation/AppKit/CoreGraphics/CoreText through ObjC++ bridge.
  - Private Qt headers on Darwin: `qcoregraphics_p.h`, `qcore_mac_p.h`, `qfont_p.h`, `qfontengine_p.h`.
- **Integration role**
  - Manual regression/investigation tool for glyph shaping/rasterization differences, antialiasing behavior, emoji handling, and font feature effects.
  - Not production runtime code; belongs to developer QA/debug workflow.
- **Risks**
  - Heavy use of private Qt internals (`QFontPrivate`, `QFontEngine*`) may break with internal API changes.
  - Native path only implemented under `Q_OS_DARWIN`; behavior diverges by platform.
  - Global mutable state (`s_mode`, `s_text`) simplifies test code but is not robust design.
  - `NoAntialias` toggling via XOR-style bit flips can accumulate unexpected strategy combinations if extended.
- **Study notes**
  - Key comparison logic is isolated in `renderQtText` vs `renderNativeText`; start there when tracing rendering differences.
  - Baseline line drawing and multi-size preview grid are useful for quick visual diagnostics.

## FILE: `sources/desktop/qtbase/tests/manual/textrendering/nativetext/nativetext.pro`

- **Purpose**
  - qmake project definition for the same `nativetext` manual test.
- **Important symbols/config**
  - `QT += widgets core-private gui-private`
  - `SOURCES += main.cpp`
  - `CONFIG -= app_bundle`
  - Darwin block adds Objective-C++ flag and required Apple frameworks.
- **Dependencies**
  - qmake build system plus Qt private modules and macOS frameworks.
- **Integration role**
  - Legacy/parallel build metadata alongside CMake; keeps manual test buildable in qmake-based workflows.
- **Risks**
  - Potential drift between `.pro` and `CMakeLists.txt` settings over time.
  - Private module dependence mirrors same maintenance risk as CMake target.
- **Study notes**
  - Useful for validating configuration equivalence during qmake-to-CMake transitions in Qt test infrastructure.

