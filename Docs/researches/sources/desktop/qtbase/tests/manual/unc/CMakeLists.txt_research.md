# Research: sources/desktop/qtbase/tests/manual/unc/CMakeLists.txt

Source group: `group-017336-11d6dee26cfd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/manual/unc/CMakeLists.txt`

- **Purpose**: Defines a Qt manual test executable named `unc`.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(unc ...)` marks this as a manual (non-automated) test target.
  - `GUI` indicates GUI app setup.
  - `SOURCES main.cpp`.
  - `LIBRARIES Qt::Gui Qt::Widgets`.
- **Dependencies**: Qt GUI and Widgets modules via CMake targets.
- **Integration role**: Build-system entry for the manual UNC/link-opening test in `qtbase/tests/manual`.
- **Risks/notes**:
  - Manual tests are easy to miss in CI because they are user-driven.
  - This CMake config must stay aligned with `unc.pro` for dual build-system consistency.

## FILE: `sources/desktop/qtbase/tests/manual/unc/main.cpp`

- **Purpose**: Small GUI app to manually verify opening file links, including a UNC-style network path, in the default browser.
- **Important symbols/config**:
  - `Dialog : public QDialog` builds UI with instructional labels + clickable links.
  - `createLink(QString path)` creates a `QLabel` configured for rich text + external link opening:
    - `setTextFormat(Qt::RichText)`
    - `setTextInteractionFlags(Qt::TextBrowserInteraction)`
    - `setOpenExternalLinks(true)`
  - Test inputs:
    - local file: `"test.html"`
    - UNC-like URL: `"file://server/shared/test.html"` (comment says replace with real shared file).
- **Dependencies**:
  - `QApplication`, `QDialog`, `QVBoxLayout`, `QLabel` from Qt Widgets/GUI stack.
- **Integration role**: Core test logic for this manual test; runtime behavior validates URL handling/opening path behavior through desktop integration.
- **Risks/notes**:
  - `href` is constructed without quotes/escaping (`"<a href=" + path + ...`), which can break for paths containing spaces/special chars.
  - Relative `test.html` depends on current working directory when launching.
  - UNC example is placeholder and may not be valid in many environments unless edited.
  - No automated assertions; correctness depends on human observation.

## FILE: `sources/desktop/qtbase/tests/manual/unc/test.html`

- **Purpose**: Simple local HTML payload opened by the local-file link.
- **Important symbols/config**: Static HTML with title “A Small Hello” and one paragraph.
- **Dependencies**: None beyond a browser/viewer capable of opening local HTML.
- **Integration role**: Fixture content for `localFile("test.html")` link in `main.cpp`.
- **Risks/notes**:
  - Effectiveness depends on runtime path resolving to this file.
  - Very minimal content; only validates “opens” behavior, not rendering edge cases.

## FILE: `sources/desktop/qtbase/tests/manual/unc/unc.pro`

- **Purpose**: qmake project file for the same manual test app.
- **Important symbols/config**:
  - `QT += core gui widgets`
  - `TEMPLATE = app`
  - `SOURCES += main.cpp`
- **Dependencies**: Qt Core/Gui/Widgets in qmake build flow.
- **Integration role**: Legacy/alternate build definition parallel to CMake.
- **Risks/notes**:
  - Potential drift with CMake config over time (modules/sources may diverge if only one file is updated).

