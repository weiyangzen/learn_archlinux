## `sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.1.0.linux-gcc-amd64.txt` (chunk `chunk-645c5a9f8d09-00003-of-00003`)

**Purpose**
- This chunk is an ABI snapshot for `QtWidgets` (Qt 6.1.0, Linux/GCC, amd64), used by Qt’s BIC tests to lock class layout and virtual dispatch shape.

**Important symbols / configuration**
- Itanium ABI symbols dominate: `_ZTV*` (vtables), `_ZTI*` (RTTI), non-virtual thunks like `_ZThn16_*`, and `__cxa_pure_virtual`.
- Repeated metadata per class: `size`, `align`, `base size`, inheritance chain, and vptr slot location.
- Key ABI-sensitive families shown:
  - Graphics/event types: `QGraphicsScene*Event`, `QGraphicsTransform`, `QGraphicsScale`, `QGraphicsRotation`.
  - Widget/view hierarchies: `QScrollArea`, `QGraphicsView`, `QHeaderView`, `QListView/QListWidget`, `QTableView/QTableWidget`, `QTreeView/QTreeWidget`, `QTextEdit/QPlainTextEdit/QTextBrowser`.
  - Dialog/main UI: `QMainWindow`, `QInputDialog`, `QMessageBox`, `QProgressDialog`, `QWizard/QWizardPage`.
  - Styling/delegates: `QProxyStyle`, `QStylePlugin`, `QItemDelegate`, `QStyledItemDelegate`, `QItemEditorFactory`.
  - Utility/value-like and item classes: `QScrollerProperties`, `QListWidgetItem`, `QTableWidgetItem`, `QTreeWidgetItem`.
- Numerous `QPrivateSignal` empty structs are present, reflecting Qt signal encapsulation patterns.

**Dependencies**
- Core inheritance depends on `QObject`, `QWidget`, `QFrame`, `QAbstractScrollArea`, `QAbstractItemView`, `QDialog`, `QAbstractButton`, `QAbstractSpinBox`, `QStyle`.
- Mixed QObject + paint device/layout item multiple inheritance appears via secondary vptr/thunk entries (`-16` offsets).
- End of chunk includes libstdc++ internals (`__gnu_cxx::__stoa::*`) that leak into ABI dump context.

**Integration role**
- Serves as the reference baseline for automated binary compatibility checks; any change in vtable order, class size/alignment, or inheritance/vptr offsets is a test-relevant ABI delta.

**Risks**
- High ABI fragility for large polymorphic classes (`QHeaderView`, `QTreeWidget`, `QTableWidget`, etc.) due to long virtual tables.
- Reordering virtual methods or changing base-class order can silently break plugin/subclass binaries.
- Toolchain/target coupling is strict (`linux-gcc-amd64`); snapshots are not portable across compilers/ABIs/architectures.
- Pure virtual anchors (`__cxa_pure_virtual`) indicate abstract contracts; accidental concretization/slot changes can alter ABI unexpectedly.

**Study notes**
- For compatibility triage, prioritize diffs in:
  1. class `size/align/base size`,
  2. vtable slot order,
  3. thunk (`_ZThn16_*`) presence/offset,
  4. inheritance chain depth changes.
- Treat additions at vtable tail in widely subclassed widgets as especially risky and worthy of manual review.
