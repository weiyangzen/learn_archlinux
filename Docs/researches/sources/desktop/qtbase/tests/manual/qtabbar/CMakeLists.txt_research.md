# Research: sources/desktop/qtbase/tests/manual/qtabbar/CMakeLists.txt

Source group: `group-017258-31abe03c610b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qtabbar/CMakeLists.txt`
- **Purpose**: Defines a Qt manual test target `tst_manual_qtabbar` for interactive `QTabBar` behavior checks.
- **Important symbols/configuration**:
  - `qt_internal_add_manual_test(...)`
  - `GUI` app type.
  - Sources: `main.cpp`, `tabbarform.cpp/.h/.ui`.
  - `ENABLE_AUTOGEN_TOOLS uic` ensures `.ui` is compiled to `ui_tabbarform.h`.
  - Links `Qt::Gui`, `Qt::Widgets`.
- **Dependencies**: Qt internal CMake macros + Widgets/Gui modules.
- **Integration role**: Modern Qt build-system entry for this manual test.
- **Risks**: If `uic` autogen is disabled/misconfigured, `ui_tabbarform.h` include in `tabbarform.h` will fail.
- **Study notes**: Compare with `.pro` to see dual build-system support (CMake + qmake).

### `sources/desktop/qtbase/tests/manual/qtabbar/main.cpp`
- **Purpose**: Interactive harness to manually exercise `QTabBar` features (movable/closable/expanding/document mode/icons/label length/alignment) and observe live behavior.
- **Important symbols/configuration**:
  - `TabBarProxyStyle : QProxyStyle` overrides `styleHint(SH_TabBar_Alignment)` via mutable `alignment`.
  - `TabCount = 5` initial tabs/content pages.
  - `QTabBar` initialized with `documentMode=true`, `tabsClosable=true`, `movable=true`, `expanding=false`, shape defaulted to `RoundedNorth`.
  - Signal wiring:
    - `tabMoved`: swaps entries in `QMap<int,QWidget*> tabs`.
    - `currentChanged`: updates `QStackedWidget` current page.
    - `tabCloseRequested`: removes tab, shifts map indices, updates current page, deletes removed widget.
  - UI control panel (`TabBarForm`) toggles bar properties and sends `ThemeChange` / `StyleChange` events for restyling updates.
  - Shape combo handler exists but is `// TODO`; UI combo is also disabled in `.ui`.
- **Dependencies**: `QApplication`, `QTabBar`, `QStackedWidget`, layout classes, style system (`QProxyStyle`), generated form API (`form.ui->...`).
- **Integration role**: Core executable logic that binds test controls to runtime tab bar state.
- **Risks**:
  - Uses fixed `TabCount` during close-index shift; repeated closes can leave stale map entries and logic tightly coupled to initial count.
  - Manual `new QEvent(...)` in `sendEvent` is ownership-sensitive; relies on Qt event handling semantics.
  - Shape-changing path unimplemented, so orientation/layout reflow is not testable at runtime.
- **Study notes**:
  - Good sample for style-hint override testing (`SH_TabBar_Alignment`).
  - Demonstrates manual synchronization pattern between `QTabBar` and `QStackedWidget` without `QTabWidget`.

### `sources/desktop/qtbase/tests/manual/qtabbar/qtabbar.pro`
- **Purpose**: Legacy qmake project definition for the same manual test app.
- **Important symbols/configuration**:
  - `TEMPLATE = app`, `TARGET = qtabbar`.
  - `QT = core gui widgets`.
  - Lists `SOURCES`, `HEADERS`, `FORMS`.
- **Dependencies**: qmake toolchain + Qt Core/Gui/Widgets.
- **Integration role**: Backward-compatible build entry when not using CMake.
- **Risks**: Potential drift vs `CMakeLists.txt` if sources/options change in only one file.
- **Study notes**: Confirms the test is intentionally buildable in both Qt build ecosystems.

### `sources/desktop/qtbase/tests/manual/qtabbar/tabbarform.cpp`
- **Purpose**: Minimal `TabBarForm` widget implementation wrapping generated UI setup/teardown.
- **Important symbols/configuration**:
  - Constructor: `ui(new Ui::TabBarForm); ui->setupUi(this);`
  - Destructor: `delete ui;`
- **Dependencies**: `tabbarform.h`, generated `Ui::TabBarForm`.
- **Integration role**: Provides control panel widget instantiated in `main.cpp`.
- **Risks**: Exposes raw `ui` pointer publicly (from header), allowing external mutation/coupling.
- **Study notes**: Standard Qt Designer pattern; no custom behavior beyond lifecycle.

### `sources/desktop/qtbase/tests/manual/qtabbar/tabbarform.h`
- **Purpose**: Declares `TabBarForm` and includes generated UI header.
- **Important symbols/configuration**:
  - `class TabBarForm : public QWidget` with `Q_OBJECT`.
  - Public member `Ui::TabBarForm *ui;`.
- **Dependencies**: `QWidget`, `ui_tabbarform.h`.
- **Integration role**: Header bridge exposing form controls to `main.cpp`.
- **Risks**:
  - Public `ui` breaks encapsulation and creates tight direct dependency on widget object names.
  - Direct include of generated header means build depends on proper autogen/uic ordering.
- **Study notes**: Could be refactored to private `ui` + accessors if stronger API boundaries are desired.

### `sources/desktop/qtbase/tests/manual/qtabbar/tabbarform.ui`
- **Purpose**: Qt Designer form defining the test control panel UI.
- **Important symbols/configuration**:
  - Fixed-size root widget (`QSizePolicy Fixed/Fixed`).
  - Controls mapped by object name:
    - Checkboxes: `documentModeButton`, `movableTabsButton`, `closableTabsButton`, `expandingTabsButton`, `displayIconButton`, `longLabelButton`.
    - Disabled `shapeComboBox` with `North/South/West/East`.
    - Radio buttons in `textAlignmentGroup`: `leftAlignedButton`, `centeredButton`, `rightAlignedButton`.
- **Dependencies**: Qt Widgets form system (`uic` generation).
- **Integration role**: Declares widget names consumed directly by `main.cpp` signal/slot wiring.
- **Risks**:
  - Renaming widgets in `.ui` will break `main.cpp` compile-time references.
  - Fixed-size policy may limit usability on scaling/high-DPI environments.
- **Study notes**: UI intentionally exposes alignment options tied to proxy-style hint override; shape is marked TODO and functionally gated by disabled combo.

