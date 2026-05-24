# Research: sources/desktop/qtbase/src/widgets/doc/snippets/qsortfilterproxymodel/main.cpp

Source group: `group-014799-a63d1a9b62fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/src/widgets/doc/snippets/qsortfilterproxymodel/main.cpp`

### Purpose
Demonstrates a minimal Qt Widgets setup where `QSortFilterProxyModel` filters a `QStringListModel` shown in a `QListView`, with live filter input from a `QLineEdit`.

### Important symbols / configuration
- `QApplication app(argc, argv)`: application event loop root.
- `QStringList numbers` + `QStringListModel(numbers, parent)`: source model containing `"One"` to `"Five"`.
- `QSortFilterProxyModel *filterModel`:
  - `setSourceModel(stringListModel)` wires proxy to source (`//! [0]` snippet block).
  - `setFilterWildcard` is used as the filtering API.
- `QListView *filteredView`:
  - `setModel(filterModel)` binds view to proxy, not source (`//! [1]` snippet block).
- Signal/slot:
  - `QLineEdit::textChanged` → `QSortFilterProxyModel::setFilterWildcard` for live wildcard filtering.
- UI composition:
  - `QVBoxLayout(window)` with list view above line edit.

### Dependencies
- `#include <QtWidgets>` umbrella include; relies on Qt Widgets module classes:
  - `QApplication`, `QWidget`, `QListView`, `QLineEdit`, `QVBoxLayout`
  - Model classes: `QAbstractItemModel`, `QStringListModel`, `QSortFilterProxyModel`
- QObject parent ownership is used (`parent = &app`) for model/proxy lifetime management.

### Integration role
- This is a documentation snippet/example file, not production framework internals.
- Shows canonical model→proxy→view layering and interactive filtering pattern in Qt MVC.
- Snippet tags (`//! [0]`, `//! [1]`) indicate extractable regions for docs.

### Risks / caveats
- No explicit `filterRole`, `caseSensitivity`, or regex settings; behavior depends on `QSortFilterProxyModel` defaults.
- Wildcard filtering via raw `textChanged` can be chatty on large datasets (acceptable for demo scale).
- `window`/child widgets are heap-allocated without explicit parent at construction in some cases, but become owned through layout/widget parenting; acceptable in example code.

### Study notes
- Key takeaway: attach view to proxy, not source, then mutate proxy filter state via UI signals.
- Useful next exploration: compare `setFilterWildcard` vs `setFilterRegularExpression` and role/case-sensitivity customization for real applications.

