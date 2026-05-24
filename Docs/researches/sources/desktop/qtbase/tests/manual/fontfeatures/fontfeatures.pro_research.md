# Research: sources/desktop/qtbase/tests/manual/fontfeatures/fontfeatures.pro

Source group: `group-017185-e977a218568c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/fontfeatures/fontfeatures.pro`
- **Purpose**: qmake project file for a manual Qt Widgets test app named `fontfeatures`.
- **Important symbols/config**
  - `TEMPLATE = app`, `TARGET = fontfeatures`
  - `QT += widgets` (depends on Qt Widgets module)
  - `HEADERS/SOURCES/FORMS` wire together `mainwindow.h/.cpp/.ui` and `main.cpp`.
  - Optional commented define: `QT_DISABLE_DEPRECATED_UP_TO=0x060000` to enforce deprecation hygiene.
- **Dependencies**: qmake build system, Qt Widgets, uic generation for `.ui`.
- **Integration role**: Build entry for a standalone manual test under `qtbase/tests/manual`; not an automated unit test target.
- **Risks**: qmake-specific (less aligned with CMake-first modern Qt flows); deprecated API guard is off by default.
- **Study notes**: Good minimal template for small manual GUI probes in Qt test tree.

### FILE: `sources/desktop/qtbase/tests/manual/fontfeatures/main.cpp`
- **Purpose**: Standard Qt GUI bootstrap.
- **Important symbols/config**
  - `QApplication a(argc, argv);`
  - `MainWindow w; w.show();`
  - `return a.exec();`
- **Dependencies**: `mainwindow.h`, Qt event loop/runtime.
- **Integration role**: Launches the manual font-feature exploration UI.
- **Risks**: None notable; canonical pattern.
- **Study notes**: Confirms this tool is interactive/manual and event-loop driven.

### FILE: `sources/desktop/qtbase/tests/manual/fontfeatures/mainwindow.cpp`
- **Purpose**: Core behavior for selecting a font, toggling OpenType feature tags, and previewing rendered text.
- **Important symbols/config**
  - `setup()` connects UI signals:
    - font changes, sample text edits, feature item state changes -> `updateSampleText()`
    - buttons -> `enableAll()`, `disableAll()`, `reset()`
  - `updateSampleText()`:
    - starts from `QFontComboBox::currentFont()`
    - forces `pixelSize=54`
    - iterates list items; for non-`PartiallyChecked`, parses tag via `QFont::Tag::fromString(...)` and applies `font.setFeature(tag, bool)`
    - updates preview label font/text.
  - `featureList`: large hardcoded list of 4-letter OpenType feature tags.
  - Tri-state semantics:
    - `Checked` => explicitly enable feature
    - `Unchecked` => explicitly disable feature
    - `PartiallyChecked` => leave default/unspecified.
- **Dependencies**: `ui_mainwindow.h`, Qt Widgets classes (`QFontComboBox`, `QLineEdit`, `QListWidget`, `QPushButton`, `QLabel`), `QFont` feature/tag API.
- **Integration role**: Functional heart of the manual test; maps UI controls to shaping-feature overrides.
- **Risks**
  - Feature applicability varies by script/font; many toggles may appear to do nothing.
  - `toLatin1()` + `fromString()` quietly ignores invalid tags; no user feedback.
  - Fixed pixel size may clip/scale poorly on high-DPI or small windows.
  - Bulk state changes can trigger many `itemChanged` updates (acceptable for manual tooling, but noisy).
- **Study notes**: Useful reference for Qt’s per-feature font override path and tri-state “inherit/default vs force on/off” UX model.

### FILE: `sources/desktop/qtbase/tests/manual/fontfeatures/mainwindow.h`
- **Purpose**: Declares `MainWindow` controller class and slots for UI actions.
- **Important symbols/config**
  - Inherits `QMainWindow`, uses `Q_OBJECT`.
  - Slots: `updateSampleText`, `enableAll`, `disableAll`, `reset`.
  - Private `setup()` and `Ui::MainWindow *ui`.
- **Dependencies**: Qt meta-object system (signals/slots), generated `Ui::MainWindow` type.
- **Integration role**: Interface boundary between generated UI and behavior implementation.
- **Risks**: Raw `ui` pointer ownership relies on constructor/destructor correctness (standard Qt pattern, present here).
- **Study notes**: Conventional Qt Widgets header structure; no extra state beyond UI.

### FILE: `sources/desktop/qtbase/tests/manual/fontfeatures/mainwindow.ui`
- **Purpose**: Designer-authored widget layout for manual feature testing.
- **Important symbols/config**
  - Left pane controls:
    - `fontComboBox`
    - `leSampleText` default `"Foobar"`
    - Buttons: `pbEnableAll`, `pbDisableAll`, `pbReset`
    - `lwFeatures` list (alternating rows, uniform item sizes).
  - Right pane preview: `lSampleDisplay` with expanding horizontal size policy.
- **Dependencies**: Qt Designer `.ui` -> `uic` generated `ui_mainwindow.h`.
- **Integration role**: Defines object names consumed directly by `mainwindow.cpp` signal wiring and updates.
- **Risks**
  - Window title remains generic (`MainWindow`), reflecting test-tool polish level.
  - Long feature list in a single `QListWidget` may be cumbersome without grouping/filtering.
- **Study notes**: Clear separation of control pane vs visual output pane; object naming is consistent with code-behind wiring.

