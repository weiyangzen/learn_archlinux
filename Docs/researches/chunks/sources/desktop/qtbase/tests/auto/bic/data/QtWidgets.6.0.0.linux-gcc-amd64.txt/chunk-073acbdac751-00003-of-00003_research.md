## CHUNK Notes: `sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.0.0.linux-gcc-amd64.txt` (chunk 3/3)

### Purpose
This chunk is ABI snapshot data for QtWidgets on Linux/GCC/x86_64: class sizes/alignment, inheritance graphs, vtable slot order, RTTI anchors, and thunk offsets. It is test input for binary compatibility checks, not runtime source logic.

### Important symbols/configuration
- Repeated ABI primitives: `size`, `align`, `base size`, `vptr`, `_ZTV*` (vtable), `_ZTI*` (typeinfo), `_ZThn16_*` (this-adjusting thunks for secondary bases).
- Strong Qt meta-object presence: `metaObject`, `qt_metacast`, `qt_metacall`, plus many `QPrivateSignal` marker classes.
- Event ABI contracts visible in scene events: `QGraphicsScene*Event` vtables include inherited `QEvent::setAccepted` and `QEvent::clone`.
- Abstract/pure-virtual anchors called out explicitly:
  - `QGraphicsTransform::applyTo` shown as `__cxa_pure_virtual`.
  - `QStylePlugin` and `QItemEditorCreatorBase` include pure virtual slots.
- Multiple inheritance layout is explicit for QWidget lineage (`QObject` + `QPaintDevice` with `-16` thunk region).
- This tail chunk includes broad widget/delegate/view coverage (`QScrollArea`, `QGraphicsView`, `QHeaderView`, `QListView/QListWidget`, `QTableView/QTableWidget`, `QTreeView/QTreeWidget`, `QTextEdit/QPlainTextEdit/QTextBrowser`, `QWizard`, etc.) and ends with many `__gnu_cxx::__stoa` helper instantiations (char/wchar_t, numeric variants).

### Dependencies
- Depends on QtCore/QtGui/QtWidgets type system and inheritance contracts.
- Toolchain-dependent ABI surface (Itanium C++ ABI naming, GCC/libstdc++ internals like `__gnu_cxx::__stoa`).
- Platform/config locked by filename: Qt 6.0.0, Linux, GCC, amd64.

### Integration role
- Serves as golden/reference ABI data for `tests/auto/bic` to detect binary-incompatible changes across Qt releases/builds.
- Particularly important for public widget classes and plugin/delegate interfaces where vtable/size drift breaks downstream binaries.

### Risks
- Any class size/alignment/vtable slot reorder/thunk offset change can break ABI and fail BIC tests.
- Changes in multiple inheritance layout (`QWidget` + `QPaintDevice`) are high-risk due to thunk adjustments.
- Toolchain/version noise (especially libstdc++ internals) can cause false positives if baselines are reused across compilers.
- Pure-virtual interface evolution (`QStylePlugin`, editor creator/delegate paths) is ABI-sensitive for plugins/extensions.

### Study notes
- Read this as structure, not behavior: it tells *what must stay stable* at binary level.
- Best review strategy is by subsystem clusters:
  - Graphics scene/events/transforms
  - Scroll/view/item-view stack
  - Dialog/editor widgets
  - Style/plugin/delegate interfaces
- For ABI triage, focus first on: class `size`, vtable order, and `_ZThn16_*` regions.
