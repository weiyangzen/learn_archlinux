# Research: sources/desktop/qtbase/examples/sql/sqlbrowser/qsqlconnectiondialog.cpp

Source group: `group-013581-61b2314678da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/examples/sql/sqlbrowser/CMakeLists.txt`
- **Purpose:** CMake build script for the Qt SQL Browser example app.
- **Important symbols/configuration:** `find_package(Qt6 ... Core Gui Sql Widgets)`, `qt_add_executable(sqlbrowser ...)`, bundle flags (`WIN32_EXECUTABLE`, `MACOSX_BUNDLE`), `qt_generate_deploy_app_script(...)`.
- **Dependencies:** Qt6 Core/Gui/Sql/Widgets; CMake 3.16+; generated UI headers from `.ui` files.
- **Integration role:** Defines the modern Qt6 build/install/deploy path; pulls together all app sources and UI forms.
- **Risks:** Runtime behavior depends on SQL driver plugins being present/deployed; deploy script uses `NO_UNSUPPORTED_PLATFORM_ERROR` (deployment gaps may be silent on unsupported targets).
- **Study notes:** Compare with `sqlbrowser.pro` to see dual build-system support (CMake + qmake).

---

### FILE: `sources/desktop/qtbase/examples/sql/sqlbrowser/browser.cpp`
- **Purpose:** Main UI/controller logic for querying DBs, browsing tables, metadata viewing, and row editing.
- **Important symbols/configuration:** `Browser::exec`, `addConnection`, `openNewConnectionDialog`, `showTable`, `showMetaData`, `updateActions`; uses `QSqlQueryModel`, `QSqlTableModel` (`CustomModel`), edit strategies (`OnFieldChange/OnRowChange/OnManualSubmit`).
- **Dependencies:** `Ui::Browser`, `ConnectionWidget`, `QSqlConnectionDialog`, Qt SQL classes (`QSqlDatabase`, `QSqlQuery`, `QSqlDriver`, etc.), Qt Widgets/signals-slots.
- **Integration role:** Central orchestrator between menu/actions, connection tree, query editor, and table view.
- **Risks:** New models are created repeatedly with parented ownership (safe lifetime-wise, but state resets each view switch); SQLite in-memory bootstrap ignores per-statement errors; `deleteRow` only removes rows where selected index column is 0 (depends on row-selection behavior).
- **Study notes:** Good reference for mixed “raw SQL execution” + “table model editing” patterns in one widget.

---

### FILE: `sources/desktop/qtbase/examples/sql/sqlbrowser/browser.h`
- **Purpose:** Public interface for `Browser` widget and local `CustomModel`.
- **Important symbols/configuration:** `statusMessage` signal; slots for connection dialog, query execution, metadata/table display; `CustomModel::data` highlights dirty cells yellow via `Qt::BackgroundRole`.
- **Dependencies:** `QWidget`, `QSqlTableModel`, generated `Ui::Browser`.
- **Integration role:** Defines event surface used by `main.cpp` menus/status bar and by UI actions in `browser.cpp`.
- **Risks:** `CustomModel` behavior is purely visual and relies on `isDirty()` semantics; no additional validation layer.
- **Study notes:** Compact example of subclassing `QSqlTableModel` for UI feedback without changing DB logic.

---

### FILE: `sources/desktop/qtbase/examples/sql/sqlbrowser/browserwidget.ui`
- **Purpose:** Designer layout for the main browser window content.
- **Important symbols/configuration:** `QSplitter` with `ConnectionWidget` + `QTableView`; SQL editor area (`sqlEdit`) and `Clear/Submit` buttons; context actions (`insertRowAction`, `deleteRowAction`, strategy actions, submit/revert/select).
- **Dependencies:** Custom widget declaration for `ConnectionWidget` (`header: connectionwidget.h`), Qt Designer-generated `Ui::Browser`.
- **Integration role:** Provides all widgets/actions wired in `Browser` constructor.
- **Risks:** Customwidget metadata says `extends QTreeView` while actual class is `QWidget` wrapper containing `QTreeWidget` (designer metadata mismatch risk/confusion).
- **Study notes:** Action-based context menu on `QTableView` is key to how row/edit commands are exposed.

---

### FILE: `sources/desktop/qtbase/examples/sql/sqlbrowser/connectionwidget.cpp`
- **Purpose:** Manages DB connection/table tree and emits selection-driven signals.
- **Important symbols/configuration:** `refresh()`, `setActive()`, `onItemActivated()`, `showMetaData()`, `onCurrentItemChanged()`; context actions `Refresh` and `Show Schema`; active DB shown in bold.
- **Dependencies:** `QTreeWidget`, `QSqlDatabase`, QAction, layout classes.
- **Integration role:** Source of `tableActivated` and `metaDataRequested` signals consumed by `Browser`.
- **Risks:** Active connection is mapped by top-level item index to `QSqlDatabase::connectionNames()` order; if ordering changes unexpectedly, active DB mapping could drift.
- **Study notes:** Useful pattern for representing connection hierarchy without custom model classes.

---

### FILE: `sources/desktop/qtbase/examples/sql/sqlbrowser/connectionwidget.h`
- **Purpose:** Interface for connection tree widget and its DB/table selection signals.
- **Important symbols/configuration:** Signals `tableActivated`, `metaDataRequested`; slots for refresh and tree interaction; private `activeDb` string state.
- **Dependencies:** Qt Widgets forward declarations, `QSqlDatabase`.
- **Integration role:** Encapsulates DB-selection UI component used by `Browser`.
- **Risks:** `currentDatabase()` returns by name; behavior depends on connection lifecycle elsewhere.
- **Study notes:** Keeps connection management UI separate from query/edit UI, simplifying `Browser` responsibilities.

---

### FILE: `sources/desktop/qtbase/examples/sql/sqlbrowser/main.cpp`
- **Purpose:** Application entry point; assembles main window, menus, and startup connection flow.
- **Important symbols/configuration:** `addConnectionsFromCommandline()` parses DB URLs (`scheme`, host, user, pass, port, db path); menu actions for Add Connection/Quit/About; status bar connected to `Browser::statusMessage`.
- **Dependencies:** `QApplication`, `QMainWindow`, `QMenuBar`, Qt SQL error handling, `Browser`.
- **Integration role:** Top-level composition and initial bootstrapping (command-line connections, dialog prompt when none exist).
- **Risks:** URL parsing is tolerant mode; malformed-but-accepted URLs may still fail later at DB open.
- **Study notes:** Demonstrates a clean separation: startup/wiring in `main.cpp`, behavior in `Browser`.

---

### FILE: `sources/desktop/qtbase/examples/sql/sqlbrowser/qsqlconnectiondialog.cpp`
- **Purpose:** Dialog logic for collecting DB connection parameters.
- **Important symbols/configuration:** Populates `comboDriver` from `QSqlDatabase::drivers()`, disables in-memory checkbox if `QSQLITE` unavailable, getters for driver/db/user/pass/host/port, `accept()` validation.
- **Dependencies:** Generated `Ui::QSqlConnectionDialogUi`, `QSqlDatabase`, standard widgets.
- **Integration role:** Used by `Browser::openNewConnectionDialog()` to gather user input before adding/opening connections.
- **Risks:** Only validates driver selection; other fields may be empty/invalid and fail later during open.
- **Study notes:** Thin dialog layer; real connection error reporting intentionally deferred to caller (`Browser`).

---

### FILE: `sources/desktop/qtbase/examples/sql/sqlbrowser/qsqlconnectiondialog.h`
- **Purpose:** Header for the connection dialog API.
- **Important symbols/configuration:** Read-only accessors for all connection parameters and `useInMemoryDatabase()`, plus `accept()` override.
- **Dependencies:** `QDialog`, generated UI pointer.
- **Integration role:** Stable interface between UI form and `Browser` connection workflow.
- **Risks:** API exposes raw user input strings without normalization.
- **Study notes:** Straightforward example of wrapping Designer UI in a typed dialog class.

---

### FILE: `sources/desktop/qtbase/examples/sql/sqlbrowser/qsqlconnectiondialog.ui`
- **Purpose:** Designer form for connection settings dialog.
- **Important symbols/configuration:** Driver combo, database/user/password/hostname fields, port spinbox (`-1` default meaning driver default), checkbox for predefined in-memory DB; button box wired to `accept/reject`; checkbox toggles disabling of settings group.
- **Dependencies:** Qt Designer auto-connections to dialog slots.
- **Integration role:** Visual/input definition for `QSqlConnectionDialog`.
- **Risks:** When in-memory checkbox is on, group is disabled but existing text remains; caller must branch correctly (it does).
- **Study notes:** Connection rule (`dbCheckBox toggled -> connGroupBox setDisabled`) is entirely UI-level behavior.

---

### FILE: `sources/desktop/qtbase/examples/sql/sqlbrowser/sqlbrowser.pro`
- **Purpose:** Legacy qmake project file for the same example.
- **Important symbols/configuration:** `QT += sql widgets`, `requires(qtConfig(tableview))`, source/header/form lists, `build_all` config tweak, install target to Qt examples path.
- **Dependencies:** qmake + Qt modules; tableview feature must be enabled.
- **Integration role:** Alternative build path parallel to CMake; supports environments still using qmake.
- **Risks:** Dual build definitions can diverge over time if one side is updated without the other.
- **Study notes:** Useful for comparing module/feature requirements expressed in qmake vs CMake.

