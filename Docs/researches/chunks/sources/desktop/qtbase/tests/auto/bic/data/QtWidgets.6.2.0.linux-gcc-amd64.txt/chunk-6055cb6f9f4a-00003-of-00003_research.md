## CHUNK Notes: `sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.2.0.linux-gcc-amd64.txt` (chunk 3/3)

### Purpose
This chunk is a GCC ABI snapshot for QtWidgets 6.2.0 on Linux amd64, listing vtables, class sizes/alignments, inheritance trees, RTTI/typeinfo references, and thunked virtual entries. It serves as binary-compatibility baseline data for BIC tests.

### Important symbols / configuration signals
- Extensive vtable inventories for widget and graphics classes (`QGraphicsProxyWidget`, `QGraphicsScene*Event`, `QScrollArea`, `QGraphicsView`, `QHeaderView`, `QListView`, `QTableView`, `QTreeView`, `QWizard`, etc.).
- Multiple-inheritance adjustment thunks (`_ZThn16_...`, `_ZThn32_...`) indicate ABI-relevant base-offset dispatch.
- Class layout metadata (`size`, `align`, base layout) is explicit and ABI-critical.
- Abstract/pure-virtual markers appear (`__cxa_pure_virtual`) in classes like `QGraphicsTransform`, `QStylePlugin`, `QItemEditorCreatorBase`.
- Many `QPrivateSignal` empty helper types are present, reflecting Qt signal/slot ABI surface.
- Tail section includes many `__gnu_cxx::__stoa...::_Save_errno/_Range_chk` template helper class layouts (libstdc++ implementation artifacts visible in dump).

### Dependencies visible in this chunk
- Core Qt object/event/metaobject stack: `QObject`, `QEvent`, `qt_metacall`, `metaObject`.
- GUI/rendering primitives: `QWidget`, `QPaintDevice`, `QPainter`, style classes (`QStyle`, `QProxyStyle`).
- Model/view framework: `QAbstractItemView`, `QAbstractScrollArea`, item delegates/items (`QStyledItemDelegate`, `QItemDelegate`, `QListWidgetItem`, `QTableWidgetItem`, `QTreeWidgetItem`).
- Graphics View framework: `QGraphicsItem/Object/Widget/Scene` and scene event subclasses.

### Integration role
This data is consumed by Qt’s BIC autotests to compare current builds against known-good ABI signatures. Any change in:
- vtable slot ordering,
- virtual override presence/signature,
- base offsets/thunks,
- class size/alignment,
is a potential compatibility regression for binary consumers/plugins.

### Risks and compatibility hotspots
- High ABI fragility in deep inheritance classes (`QHeaderView`, `QTreeView`, `QTableView`, `QListWidget`, `QTreeWidget`) due long vtables.
- Multiple inheritance with offset thunks is particularly sensitive to base-class layout changes.
- Classes exposing many virtual event handlers are prone to accidental slot-order shifts.
- Dump is compiler/target-specific (`linux-gcc-amd64`); ABI expectations may differ across compilers/platforms.
- Presence of stdlib internal template types suggests noise; treat as environment-specific unless consistently tracked.

### Study notes
- Prioritize diffing class `size/align` and vtable indices for core extensibility points: item views, delegates, graphics widgets.
- Track thunk entries (`_ZThn*`) as first-class ABI contract points, not just implementation detail.
- For regressions, classify whether source-compatible but binary-incompatible (common in virtual table/layout changes).
- Keep this chunk tied to its exact tuple: Qt 6.2.0 + Linux + GCC + amd64.
