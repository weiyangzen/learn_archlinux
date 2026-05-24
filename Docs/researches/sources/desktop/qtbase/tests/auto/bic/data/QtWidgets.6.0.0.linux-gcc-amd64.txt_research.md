# Research: sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.0.0.linux-gcc-amd64.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.0.0.linux-gcc-amd64.txt`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.0.0.linux-gcc-amd64.txt/chunk-073acbdac751-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.0.0.linux-gcc-amd64.txt/chunk-073acbdac751-00002-of-00003_research.md` |
| 3 | 524288-747620 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.0.0.linux-gcc-amd64.txt/chunk-073acbdac751-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-073acbdac751-00001-of-00003`

### `sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.0.0.linux-gcc-amd64.txt` (chunk 1/3)

**Purpose**
- This is an ABI baseline dump for Qt 6.0.0 (`linux-gcc-amd64`), likely used by Qt’s binary compatibility (`bic`) tests.
- It records class layout and RTTI-related ABI surface: `size`, `align`, inheritance chains, `vtable` slots, `VTT`, and construction vtables.

**Important symbols / structure in this chunk**
- Repeated records of:
  - `Class ... size=... align=...`
  - `Vtable for ...` with exact slot ordering
  - `VTT for ...` and construction vtables for MI/virtual-base cases
- Strong presence of ABI-sensitive Qt hierarchies:
  - `QObject` + metaobject virtuals (`metaObject`, `qt_metacast`, `qt_metacall`)
  - Model/view core: `QAbstractItemModel`, `QAbstractProxyModel`, `QSortFilterProxyModel`, etc.
  - Event system: `QEvent` and many subclasses (`QMouseEvent`, `QKeyEvent`, `QTouchEvent`, drag/drop events, etc.)
  - I/O and device classes: `QIODevice`, `QFileDevice`, `QFile`, `QProcess`, `QBuffer`
  - Painting/windowing: `QPaintDevice`, `QWindow`, `QPaintDeviceWindow`, `QImage`, `QPixmap`, `QPdfWriter`
  - Accessibility interfaces/events (`QAccessible*`)
- ABI thunks and MI evidence appear explicitly (`_ZThn...` entries), especially in classes mixing `QObject` with `QSurface`/`QPaintDevice`.

**Dependencies visible from symbols**
- libstdc++ ABI/types (`std::exception`, `std::future`, `std::thread`, STL internals).
- glibc/pthread structs (`pthread_*`, `timespec`, etc.).
- QtCore + QtGui + QtWidgets-facing class sets are intermixed in one dump stream.

**Integration role**
- Serves as golden data for regression checks: compare current build ABI against this snapshot to detect binary-incompatible changes.
- Particularly useful for plugin/subclass compatibility, where vtable order and object layout must remain stable.

**Risks / caveats**
- Highly toolchain-specific: GCC/libstdc++/arch changes can alter dump content even without Qt API changes.
- Includes many non-Qt runtime types, which can add noise to compatibility diffs.
- This is only chunk 1/3, so conclusions about full-file coverage are incomplete.
- Raw addresses in parentheses are incidental and not semantic ABI contracts.

**Study notes**
- For compatibility review, prioritize: class `size/align`, base-class order, vtable slot order, and pure-virtual positions.
- Pay extra attention to multi-inheritance classes (`QWindow`, `QOffscreenSurface`, `QPaintDeviceWindow`, `QPdfWriter`) since thunk offsets are fragile.
- Event and model/view hierarchies are dense ABI surfaces; small virtual changes there have wide downstream impact.

### Chunk 2: `chunk-073acbdac751-00002-of-00003`

## File: `sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.0.0.linux-gcc-amd64.txt` (CHUNK 2/3)

### Purpose
This chunk is ABI snapshot data for QtWidgets on Linux/GCC/amd64 (likely used by Qt’s binary-compatibility test suite). It records class sizes/alignments, inheritance layout, and vtable slot ordering for many widget and graphics types.

### Important symbols / configuration visible here
- ABI descriptors: `Class ... size=... align=...`, base-size/base-align, `primary-for`, `vptr` offsets.
- Vtable inventories for key APIs:
  - Core widget chain: `QWidget`, `QAbstractButton`, `QAbstractSpinBox`, `QAbstractSlider`, `QDialog`, `QComboBox`, `QTabBar`, `QTabWidget`, etc.
  - Model/view: `QStandardItemModel`, `QAbstractItemDelegate`, `QAbstractScrollArea`, `QAbstractItemView`, `QColumnView`.
  - Styling/layout: `QStyle`, `QCommonStyle`, `QStyleOption*`, `QLayout`/`QGridLayout`/`QBoxLayout`/`QFormLayout`.
  - Graphics view/effects: `QGraphicsItem` family, `QGraphicsWidget`, `QGraphicsProxyWidget`, `QGraphicsEffect` and derived effects.
- ABI-significant patterns:
  - Multiple inheritance thunks (`_ZThn16_...`, `_ZThn32_...`) and secondary vtables.
  - `__cxa_pure_virtual` slots marking abstract interfaces.
  - Frequent `QPrivateSignal` empty types (Qt signal encapsulation artifacts).

### Dependencies and integration role
- Depends on C++ ABI details (Itanium mangling/thunks), Qt meta-object system (`metaObject`, `qt_metacast`, `qt_metacall`), and QObject event virtuals.
- Integrates with compatibility checks by acting as a golden reference: current build output is compared against this snapshot to detect ABI drift in QtWidgets.

### Risks
- Highly platform/toolchain specific: compiler version, flags, or architecture changes can shift layout/vtable ordering.
- False positives/negatives if baseline and runtime environment differ (e.g., different GCC/stdlib ABI behavior).
- Any reordering/addition/removal of virtuals, base-class layout changes, or size/alignment changes in public classes can break downstream binary compatibility.

### Study notes
- Focus on inheritance-heavy classes (`QWidget`, `QGraphicsWidget`, `QLayout`) to understand thunked vtable segments.
- Track where overrides appear in slots (e.g., `QDialog::exec/done`, `QComboBox::showPopup/hidePopup`, `QGraphicsProxyWidget` event forwarding).
- Use this chunk as a map of ABI-sensitive surfaces, not behavior; semantics require corresponding header/source review.

### Chunk 3: `chunk-073acbdac751-00003-of-00003`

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
