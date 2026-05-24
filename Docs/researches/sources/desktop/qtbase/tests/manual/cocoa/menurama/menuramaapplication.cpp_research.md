# Research: sources/desktop/qtbase/tests/manual/cocoa/menurama/menuramaapplication.cpp

Source group: `group-017063-30b7596085b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/cocoa/menurama/CMakeLists.txt`
- **Purpose:** Defines the `Menurama` manual Qt test binary in qtbase’s Cocoa manual test suite.
- **Important symbols/configuration:** `qt_internal_add_manual_test(Menurama ...)`, `GUI`, sources list, `NO_PCH_SOURCES menuramaapplication.cpp` (needed because that file undefines `QT_NO_FOREACH`), `LIBRARIES Qt::Gui Qt::Widgets`, `ENABLE_AUTOGEN_TOOLS uic`.
- **Dependencies:** Qt internal CMake API, Qt Widgets/Gui modules, `mainwindow.ui` via `uic`.
- **Integration role:** Build-system entry for the modern CMake path of this manual test; ties together UI form + app/window logic.
- **Risks:** Special compile behavior in `menuramaapplication.cpp` can break if PCH is forced; this is manual-test-only, so CI coverage may be limited.
- **Study notes:** Compare with `menurama.pro` to understand legacy qmake parity.

### `sources/desktop/qtbase/tests/manual/cocoa/menurama/main.cpp`
- **Purpose:** Application entry point; sets up dock menu behavior and creates the initial main window.
- **Important symbols/configuration:** `MenuramaApplication a(...)`, `a.setQuitOnLastWindowClosed(false)`, `QMenu::setAsDockMenu()`, actions for new window/disabled/hidden/separator/submenu, `Q_UNREACHABLE()` in actions that should never trigger.
- **Dependencies:** `MainWindow`, `MenuramaApplication`, `QMenu`, `QAction`, Qt event loop (`a.exec()`).
- **Integration role:** Exercises Cocoa dock menu semantics and window lifecycle independent of open windows.
- **Risks:** Lambdas allocate windows dynamically; relies on `WA_DeleteOnClose` for cleanup. Hidden/disabled action behavior is platform-sensitive (intentional for manual verification).
- **Study notes:** The dock menu content is intentionally mixed (enabled/disabled/hidden/submenu) to probe rendering/interaction correctness.

### `sources/desktop/qtbase/tests/manual/cocoa/menurama/mainwindow.cpp`
- **Purpose:** Implements runtime menu mutation scenarios for manual testing.
- **Important symbols/configuration:** `ui->setupUi(this)`, timer via `startTimer(1000)`, `aboutToShow` handlers repopulating menus, button-driven menu population, “add many items” stress path (`2000` items with alternating enabled/visible states), `on_actionQuit_triggered()` calls `menuApp->exit()`.
- **Dependencies:** Generated `Ui::MainWindow`, `menuApp` macro (`MenuramaApplication` singleton), `QMenu`, `QAction`, Qt signals/slots/lambdas.
- **Integration role:** Core behavioral test harness for dynamic menus, disabled/hidden propagation, and menu-bar stress behavior.
- **Risks:** Timer/event-driven menu churn may mask ordering issues; large insertion bursts may still cause UI hitches depending on platform/backend.
- **Study notes:** Includes explicit regression-style scenario markers like `(QTBUG-63172)` and dynamic updates in `aboutToShow`, which are common fragile menu timing points.

### `sources/desktop/qtbase/tests/manual/cocoa/menurama/mainwindow.h`
- **Purpose:** Declares the test window class and slot/timer hooks.
- **Important symbols/configuration:** `MainWindow : public QMainWindow`, `Q_OBJECT`, override `timerEvent(QTimerEvent *)`, slot `enableStuffMenu(bool)`, private slot `on_actionQuit_triggered()`, `Ui::MainWindow *ui`.
- **Dependencies:** Qt Widgets base class and moc meta-object system.
- **Integration role:** Contract between UI form, generated moc code, and implementation in `mainwindow.cpp`.
- **Risks:** Raw `ui` pointer ownership must remain aligned with ctor/dtor pattern.
- **Study notes:** Standard Qt Designer pattern; behavior mostly lives in `.cpp` and `.ui`.

### `sources/desktop/qtbase/tests/manual/cocoa/menurama/mainwindow.ui`
- **Purpose:** Designer-defined UI/menu topology used to manually verify Cocoa menu behavior.
- **Important symbols/configuration:** Menu bar includes `File`, `Stuff`, `Disabled Stuff`, `Should NOT Be Visible`, `Dynamic Stuff`, `Help`; nested disabled submenus/actions; dynamic target submenus (`menuAfter_aboutToShow`, `menuOn_Click`, `menuPopulated_by_Timer`); connection `checkBox.toggled(bool) -> MainWindow.enableStuffMenu(bool)`.
- **Dependencies:** Qt Designer XML consumed by `uic`; action/slot naming conventions used by auto-connect and explicit connects in code.
- **Integration role:** Provides static baseline state that runtime code mutates, enabling before/after behavior checks.
- **Risks:** Platform menu-merging rules (notably macOS Help/About conventions) can alter visibility/location and are part of what this test validates.
- **Study notes:** Embedded labels document expected outcomes (e.g., Help visibility, disabled-item persistence, large menu insertion responsiveness).

### `sources/desktop/qtbase/tests/manual/cocoa/menurama/menurama.pro`
- **Purpose:** Legacy qmake project definition for the same manual test app.
- **Important symbols/configuration:** `QT += core gui widgets`, `TARGET = Menurama`, `TEMPLATE = app`, lists `SOURCES`, `HEADERS`, `FORMS`.
- **Dependencies:** qmake toolchain and Qt modules `core/gui/widgets`.
- **Integration role:** Backward-compatible build path alongside CMake in Qt’s transition period.
- **Risks:** Potential drift from `CMakeLists.txt` if one list is updated without the other.
- **Study notes:** Useful for historical context and validating source parity across build systems.

### `sources/desktop/qtbase/tests/manual/cocoa/menurama/menuramaapplication.cpp`
- **Purpose:** Implements app-level helpers for dynamic menu population and action lookup.
- **Important symbols/configuration:** `#undef QT_NO_FOREACH`, `populateMenu(QMenu*, bool)` appends labeled items with incrementing static `id`, `addDynMenu(...)` replace-then-add pattern, `findAction(...)` using legacy `foreach`.
- **Dependencies:** `QApplication`, `QMenu`, `QAction`, Qt string APIs (`QStringLiteral`, `QLatin1String`).
- **Integration role:** Shared utility layer used by `MainWindow` callbacks and timer logic to mutate menus consistently.
- **Risks:** Uses legacy `foreach` and global static counter `id` (stateful across calls); contains Unicode em dash in generated labels; behavior depends on menu titles/text equality.
- **Study notes:** The `#if 0` block shows an alternate dynamic app-menu experiment, indicating prior manual-debug usage.

### `sources/desktop/qtbase/tests/manual/cocoa/menurama/menuramaapplication.h`
- **Purpose:** Declares custom `QApplication` subclass and global accessor macro.
- **Important symbols/configuration:** `#define menuApp (static_cast<MenuramaApplication *>(QCoreApplication::instance()))`, methods `addDynMenu`, `findAction`, slot `populateMenu`.
- **Dependencies:** Broad `<QtWidgets>` include, `QCoreApplication::instance()` contract.
- **Integration role:** Central singleton-style access point for menu mutation helpers from window code/lambdas.
- **Risks:** Macro-based cast assumes application instance is always `MenuramaApplication`; unsafe reuse in other app contexts.
- **Study notes:** This macro pattern is convenient for tests but tightly couples callers to app type; acceptable in a manual-test harness.

