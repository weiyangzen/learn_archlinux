# Research: sources/desktop/qtbase/tests/manual/windowmask/CMakeLists.txt

Source group: `group-017396-a1e0f9eaef91`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/windowmask/CMakeLists.txt`

**Purpose**
- Declares a Qt manual test binary named `windowmask`.

**Important symbols/configuration**
- `qt_internal_add_manual_test(windowmask ...)`: Qt-internal CMake helper for manual (non-automated) test apps.
- `SOURCES`: only `main.cpp`.
- `LIBRARIES`: links `Qt::Gui` and `Qt::Widgets`.

**Dependencies**
- Build-time: Qt’s internal CMake API and Qt modules `Gui`/`Widgets`.
- Runtime implication: GUI-capable environment required (manual visual/interactive test).

**Integration role**
- Integrates this test under `qtbase/tests/manual/windowmask`, making it buildable as a standalone manual verification app for window masking behavior.

**Risks**
- As a manual test target, it is not part of automated regression gates unless separately scripted.
- Uses internal CMake macro (`qt_internal_*`), so portability outside Qt’s own build system is limited.

**Study notes**
- This file is intentionally minimal; most behavior and test coverage intent is encoded in `main.cpp`.


### FILE: `sources/desktop/qtbase/tests/manual/windowmask/main.cpp`

**Purpose**
- Manual interactive test comparing masked, frameless circular windows implemented via:
  - `QWidget`-based window (`Widget`)
  - `QRasterWindow`-based window (`Window`)
- Focuses on DPR/screen transitions, repaint behavior, mask updates, and window dragging/system move.

**Important symbols/configuration**
- `template<typename Paintable> class Circle`: shared behavior layer for both backends.
  - Constructor: fixed 200x200 size; `Qt::Window | Qt::FramelessWindowHint`.
  - `paintEvent`: logs DPR, paints red (`DPR==1`) or green (`DPR!=1`), border, class name text.
  - `mousePressEvent` controls:
    - `Ctrl+Left`: `requestUpdate()` (force repaint path test).
    - `Alt+Left`: `updateMask()` (reapply region mask).
    - `Shift+Left`: `startSystemMove()` (platform system drag).
    - plain `Left`: custom drag using global cursor delta.
  - `mouseMoveEvent`: manual move via `setPosition(...)`.
  - `resizeEvent`: reapplies elliptical mask.
  - `updateMask()`: computes centered ellipse `QRegion` and calls `setMask(...)`.
- `WindowLikeWidget`: adapter exposing API parity with `QWindow` (`setPosition`, `startSystemMove`, `setFlags`, `requestUpdate`) for template reuse.
- `Widget`: `Circle<WindowLikeWidget>` + `Qt::WA_TranslucentBackground`.
- `Window`: `Circle<QRasterWindow>`.
- `main`: creates `QApplication`, shows both windows, connects `screenChanged` for logging current screen name and DPR.

**Dependencies**
- Qt Widgets module umbrella include `<QtWidgets>` (brings QWidget stack, painting, events, app loop).
- Qt Gui types: `QWindow`, `QScreen`, `QPainter`, `QRegion`, event classes.
- Platform window manager support influences `startSystemMove()` behavior.

**Integration role**
- Serves as a side-by-side backend comparison tool inside Qt manual tests, useful for validating consistency of masking/painting/drag behavior across windowing abstractions and DPI environments.

**Risks**
- Manual-only validation; no assertions, so regressions depend on human observation/log interpretation.
- `startSystemMove()` may fail or vary by platform/compositor; fallback behavior is implicit.
- Drag state uses `QPointF::isNull()` sentinel; edge cases around zero-offset clicks are possible but minor here.
- Fixed window size may limit coverage of resizing/mask dynamics beyond initial constraints.
- Heavy reliance on visual color cue for DPR may be ambiguous under color management or theme effects.

**Study notes**
- Key experiment axis: move windows across monitors with different DPR and watch:
  - paint color changes/logged DPR
  - `screenChanged` logs
  - whether mask remains circular and aligned.
- Modifier-driven interactions (`Ctrl`/`Alt`/`Shift`) are central to exercising update paths quickly.

