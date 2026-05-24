# Research: sources/desktop/qtbase/util/locale_database/testlocales/localewidget.cpp

Source group: `group-017487-2deb77b397d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/util/locale_database/testlocales/localemodel.cpp`
- **Purpose:** Implements a flat `QAbstractItemModel` that shows how one numeric/date/time input row is rendered across many `QLocale` language/territory pairs.
- **Important symbols/configuration:**
  - `g_model_cols = 6` (`Double`, `Long Date`, `Short Date`, `Long Time`, `Short Time`, `Name`).
  - `LocaleListItem { int language; int territory; }`.
  - `g_locale_list[]` (generated from **CLDR v48**, dated 2025-11-13) + `g_locale_list_count`.
  - `m_data_list` initialized with 5 editable seed values: one `double`, two `QDate`, two `QTime`.
- **Core behavior:**
  - Row `0` = editable input values (typed variants, not locale-formatted).
  - Row `1` = `QLocale::system()`.
  - Rows `2..` = explicit locale list entries via `QLocale(Language, Territory)`.
  - `Qt::ToolTipRole` exposes locale format patterns for date/time columns.
- **Dependencies:** Qt Core/GUI model stack (`QAbstractItemModel`, `QVariant`, `QDate`, `QTime`, `QLocale`).
- **Integration role:** Main data engine for `QTableView` in this test app; enables manual input editing and cross-locale formatting comparison.
- **Risks / caveats:**
  - `setData()` emits `dataChanged(createIndex(1,...), createIndex(g_locale_list_count,...))`; this appears to exclude the final locale row (`count + 1`) and may skip one needed repaint/update.
  - Strict `typeId()` equality in `setData()` rejects compatible conversions (intentional but rigid).
  - Large generated static table implies regeneration workflow dependency (`cldr2qlocalexml.py`, `qlocalexml2cpp.py`) and CLDR drift risk if not refreshed.
- **Study notes:** This file is a good reference for Qt model-role handling and for testing locale formatting differences at scale with deterministic locale coverage.

### `sources/desktop/qtbase/util/locale_database/testlocales/localemodel.h`
- **Purpose:** Declares `LocaleModel` API as a `QAbstractItemModel` subclass.
- **Important symbols/configuration:**
  - Overrides: `columnCount`, `data`, `index`, `parent`, `rowCount`, `headerData`, `flags`, `setData`.
  - Storage: `QList<QVariant> m_data_list`.
- **Dependencies:** `QAbstractItemModel`, `QList`, `QVariant`.
- **Integration role:** Contract consumed by `LocaleWidget` view setup.
- **Risks / caveats:** Variant-based storage is flexible but type safety relies on runtime checks.
- **Study notes:** Clean minimal header; behavior details are fully in `.cpp`.

### `sources/desktop/qtbase/util/locale_database/testlocales/localewidget.cpp`
- **Purpose:** Builds the UI container with a table view and custom editor behavior.
- **Important symbols/configuration:**
  - `DoubleEditorCreator`: creates `QDoubleSpinBox` (`4` decimals, range `[-10000, 10000]`, value property `"value"`).
  - `EditorFactory`: registers custom editor for `QVariant::Double`.
  - Static factory instance assigned to the view’s `QStyledItemDelegate`.
- **Dependencies:** Qt Widgets (`QTableView`, `QVBoxLayout`, `QStyledItemDelegate`, `QItemEditorFactory`, `QDoubleSpinBox`) and `LocaleModel`.
- **Integration role:** Wires model to view; provides better editing UX for the numeric input cell while leaving other types to default editors.
- **Risks / caveats:**
  - Assumes default delegate is `QStyledItemDelegate` (`Q_ASSERT` will abort in debug if replaced).
  - Double editor range clamps input; out-of-range values cannot be entered.
- **Study notes:** Demonstrates targeted editor customization via `QItemEditorFactory` without replacing the full delegate.

### `sources/desktop/qtbase/util/locale_database/testlocales/localewidget.h`
- **Purpose:** Declares `LocaleWidget` (top-level widget for the sample app).
- **Important symbols/configuration:** Holds `LocaleModel *m_model` and `QTableView *m_view`.
- **Dependencies:** `QWidget` plus forward declarations.
- **Integration role:** UI shell used directly by `main.cpp`.
- **Risks / caveats:** Ownership handled by Qt parent-child hierarchy (safe under normal QWidget lifetime).
- **Study notes:** Intentionally minimal composition header.

### `sources/desktop/qtbase/util/locale_database/testlocales/main.cpp`
- **Purpose:** Application entry point.
- **Important symbols/configuration:** Creates `QApplication`, constructs `LocaleWidget`, calls `show()`, runs event loop.
- **Dependencies:** Qt Widgets application runtime.
- **Integration role:** Launches the locale-formatting test UI.
- **Risks / caveats:** None beyond standard GUI app requirements.
- **Study notes:** Conventional Qt widget app bootstrap.

### `sources/desktop/qtbase/util/locale_database/testlocales/testlocales.pro`
- **Purpose:** qmake project definition for the test executable.
- **Important symbols/configuration:**
  - `TARGET = testlocales`
  - `CONFIG += debug`
  - `QT += widgets`
  - Explicit `SOURCES`/`HEADERS` lists.
- **Dependencies:** qmake build system and Qt Widgets module.
- **Integration role:** Build glue for this standalone locale test utility inside `qtbase/util/locale_database/testlocales`.
- **Risks / caveats:** qmake-only metadata; projects migrating to CMake need equivalent target definition.
- **Study notes:** Debug config is explicit, suggesting this tool is primarily for inspection/testing rather than release packaging.

