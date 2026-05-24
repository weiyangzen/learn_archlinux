# Research: sources/desktop/qtbase/tests/manual/corelib/itemmodels/qrangemodel/CMakeLists.txt

Source group: `group-017074-8e5dec0a38dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/manual/corelib/itemmodels/qrangemodel/CMakeLists.txt`

- **Purpose**
  - Builds the manual test app `rangemodel` for exercising `QRangeModel` in widgets and (optionally) QML/Quick.
- **Important symbols/config**
  - Optional standalone-test bootstrap via `Qt6BuildInternals` when not in full Qt build.
  - Required Qt components: `Core`, `Gui`, `Widgets`; optional: `Quick`, `QuickWidgets`.
  - `qt_policy(SET QTP0001 NEW)` only when Quick target exists.
  - `qt_add_executable(rangemodel ... main.cpp)` + `qt_finalize_executable`.
  - Always adds `-fsanitize=address` compile/link flags.
  - Conditionally adds QML module (`URI Main`, `Main.qml`) only if Quick is available.
  - Sets C++ standard to 23 if compiler reports `cxx_std_23`.
- **Dependencies**
  - Qt 6 CMake APIs, Qt Widgets; Quick stack is runtime/build optional.
- **Integration role**
  - Controls whether the binary includes QML module and Quick-linked UI path used by `main.cpp`.
- **Risks**
  - Unconditional `-fsanitize=address` may fail or behave inconsistently on toolchains without ASan support.
  - Quick/QML path silently absent when optional components are missing; behavior differs by environment.
- **Study notes**
  - This file is the feature gate for hybrid Widgets+Quick test coverage.

---

### FILE: `sources/desktop/qtbase/tests/manual/corelib/itemmodels/qrangemodel/Main.qml`

- **Purpose**
  - Provides a Quick-based viewer/editor for a provided `AbstractItemModel` (`root.model`), showing list, table, and tree representations side-by-side.
- **Important symbols/config**
  - Root `Rectangle` exposes `property AbstractItemModel model`.
  - `SplitView` with:
    - `ListView` using `DelegateModel.ReadWrite`; delegate mutates `display` on click.
    - `TableView` with `ItemSelectionModel` and `TableViewDelegate`.
    - `TreeView` with `ItemSelectionModel` and `TreeViewDelegate`.
  - Bottom `Text` shows source model object name.
- **Dependencies**
  - `QtQuick`, `QtQuick.Controls`, `QtQuick.Layouts`.
  - Expects model roles/shape compatible with common view delegates (`display` role particularly).
- **Integration role**
  - Loaded from module `"Main"` in `main.cpp` (`QQuickWidget::loadFromModule("Main", "Main")`), then `model` property is injected from C++.
- **Risks**
  - Delegate writes (`++delegate.display` / string append) assume editability and type convertibility; may fail/no-op for non-editable or structured rows.
  - Generic delegates may not expose all complex/multi-role data clearly.
- **Study notes**
  - Useful for comparing how one model behaves across 3 Quick view types under live edits.

---

### FILE: `sources/desktop/qtbase/tests/manual/corelib/itemmodels/qrangemodel/main.cpp`

- **Purpose**
  - Manual exploratory test harness for `QRangeModel`/`QRangeModelAdapter` across many C++/Qt container and view types, with runtime model switching and editing/move operations.
- **Important symbols/config**
  - **Optional Quick path**: `#if __has_include(<QtQml>)` enables `QQuickWidget` integration (`QUICK_UI`).
  - **`Gadget` + `QRangeModel::RowOptions<Gadget>` specialization**:
    - Defines edit/select flags and custom header labels for tuple-like row mapping.
  - **`TreeRow` / `Tree`**:
    - Implements parent/child traversal protocol (`parentRow`, `childRows`) and tuple-like access via `get<I>` + `std::tuple_size/tuple_element`.
  - **`Object` (QObject-based row element)**:
    - Properties `display`, `decoration` with change signals; used to test auto-connect policies.
  - **`ModelFactory` (QObject slots returning `QRangeModel*`)**:
    - Produces diverse models: vectors/lists/maps/json/ranges (`iota`, `zip`, `filter`), gadgets, trees, unique_ptr-containing structures, and auto-updating object models.
    - Uses `QTimer updater` to mutate data periodically for change propagation tests.
  - **Metaobject enumerators**
    - `QMetaMethodEnumerator` drives model-picker entries by reflecting `ModelFactory` methods.
  - **`MainWindow`**
    - Widget UI with `QTreeView`, `QTableView`, optional `QQuickWidget`.
    - Toolbar actions test row insertion/removal/move/indent/outdent and auto-connect policy toggles.
    - `modelChanged()` invokes selected factory method via `QMetaMethod::invoke`.
- **Dependencies**
  - QtCore/Gui/Widgets, optional QtQml+QuickWidgets.
  - C++ ranges/views (`std::views::iota/filter/zip`), tuples, optionals, smart pointers, STL containers.
- **Integration role**
  - Central executable logic: wires model generation, view binding, model mutation, drag/drop flags, and optional QML model exposure.
- **Risks**
  - Ownership/lifetime complexity: some models originate from adapters or moved temporaries; correctness relies on adapter/model ownership contracts.
  - Unbounded range case (`makeUnboundedIota`) can stress views/perf depending on access patterns.
  - Timer-driven mutation of large/object-heavy models may create heavy UI/update load.
  - `const_cast` mutations in auto-connect tests are intentional for testing but risky as a pattern.
- **Study notes**
  - Strong source for understanding `QRangeModel` support matrix (flat/table/tree, role mapping, edit/move semantics, auto-connect behavior).
  - Good entry points: `ModelFactory::*`, `MainWindow::modelChanged`, and tree move handlers (`onIn/onOut`) for structural model ops.

