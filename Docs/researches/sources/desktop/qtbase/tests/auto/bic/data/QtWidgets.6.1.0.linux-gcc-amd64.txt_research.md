# Research: sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.1.0.linux-gcc-amd64.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.1.0.linux-gcc-amd64.txt`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.1.0.linux-gcc-amd64.txt/chunk-645c5a9f8d09-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.1.0.linux-gcc-amd64.txt/chunk-645c5a9f8d09-00002-of-00003_research.md` |
| 3 | 524288-747827 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.1.0.linux-gcc-amd64.txt/chunk-645c5a9f8d09-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-645c5a9f8d09-00001-of-00003`

## Chunk Notes: `sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.1.0.linux-gcc-amd64.txt` (chunk 1/3)

### Purpose
This chunk is an ABI baseline snapshot, not executable source. It records class layout and virtual table metadata for a Linux GCC AMD64 build labeled `QtWidgets.6.1.0`, used for binary compatibility checking.

### Important symbols / configuration signals
- Repeating record format:
  - `Class <name>` with `size`, `align`, `base size`, inheritance chain.
  - `Vtable for <name>` with slot order and symbol names.
  - `VTT` / construction vtable entries for multiple inheritance cases.
- Toolchain/platform coupling is explicit in the filename and symbol style:
  - `linux-gcc-amd64`
  - libstdc++ internal names (`std::__...`, `__gnu_cxx::__...`)
  - glibc/pthread structs (`__pthread_mutex_s`, `timespec`, etc.).
- Major Qt ABI surfaces visible in this chunk:
  - Core object model: `QObject`, `QMetaObject`, signals/meta-call slots.
  - Event hierarchy: `QEvent` → input/pointer/mouse/key/touch subclasses.
  - Model/view stack: `QAbstractItemModel`, proxy models, list/table models.
  - IO/process/file classes: `QIODevice`, `QFile*`, `QProcess`.
  - Threading/concurrency: `QThread`, `QThreadPool`, futures, mutexes.
  - GUI/paint stack: `QPaintDevice`, `QWindow`, `QImage`, `QPixmap`, `QPainter`, `QPdfWriter`.
  - Accessibility interfaces/events (`QAccessible*`).

### Dependencies
- C++ runtime ABI (libstdc++) and glibc ABI are embedded in the dump.
- QtWidgets baseline transitively includes many `QtCore` and `QtGui` types, so compatibility checks span module boundaries in practice.
- Multiple inheritance-sensitive classes (`QWindow`, `QPaintDeviceWindow`, `QPdfWriter`) depend on stable vtable/VTT layout.

### Integration role
This file is test data for Qt’s BIC (binary incompatible change) auto-tests. The test suite compares current generated ABI metadata against this baseline to detect binary breaks across releases.

### Risks
- Highly brittle to compiler/stdlib/platform drift; regenerating with different GCC/libstdc++ can cause noisy diffs unrelated to API intent.
- Any change in class size, alignment, inheritance, or virtual method order can break ABI and should be treated as high impact.
- Because this is chunked (1/3), interpretation is partial; complete judgments need the remaining chunks.
- Manual review is error-prone due to volume; scripted diffing is mandatory.

### Study notes
- Treat this as a golden ABI artifact, not design documentation.
- Prioritize exported/instantiable Qt class changes over internal `std::__*` noise when triaging diffs.
- For follow-up chunks, track continuity of large hierarchies (`QEvent`, model/view, paint) and watch for first point of structural change (size/vtable slot shifts).

### Chunk 2: `chunk-645c5a9f8d09-00002-of-00003`

## Source Chunk Notes: `QtWidgets.6.1.0.linux-gcc-amd64.txt` (chunk `00002/00003`)

### Purpose
This chunk is an ABI/binary-compatibility snapshot for QtWidgets on Linux/GCC/amd64 (Qt 6.1.0). It records class sizes/alignment, inheritance layout, vtables, virtual overrides, pure-virtual slots, and thunk offsets used for multiple inheritance.

### Important symbols and configuration captured
- ABI shape fields: `size`, `align`, `base size`, `vptr` placement, base-subobject offsets.
- Virtual dispatch contracts: full vtable slot order for many classes (e.g., `QWidget`, `QAbstractItemView`, `QGraphicsWidget`, `QStyle`, `QDialog` family).
- MI thunk entries like `_ZThn16_...` / `_ZThn32_...` and negative offsets (`-16`, `-32`, `-40`) showing adjusted `this` pointers.
- Abstract API markers: many `__cxa_pure_virtual` slots (e.g., `QStyle`, `QAbstractItemDelegate`, `QGraphicsItem`, `QLayoutItem`), defining required subclass implementations.
- Meta-object plumbing everywhere (`metaObject`, `qt_metacast`, `qt_metacall`) and `QPrivateSignal` helper types.

### Dependency and subsystem map visible in this chunk
- Core object/event base: `QObject`, `QEvent`, `QCoreApplication`/`QGuiApplication`/`QApplication`.
- Paint/window stack: `QPaintDevice`, `QWindow`, `QPaintDeviceWindow`, `QWidget`.
- Widget controls: `QAbstractButton`→`QCheckBox`/`QPushButton`/`QCommandLinkButton`, `QAbstractSlider`→`QSlider`/`QDial`, `QAbstractSpinBox`→`QDateTimeEdit`→`QDateEdit`/`QTimeEdit`.
- Model/view: `QStandardItemModel`, `QAbstractScrollArea`, `QAbstractItemView`, `QColumnView`, delegates.
- Styling: `QStyle`, `QCommonStyle`, many `QStyleOption*` and `QStyleHintReturn*` POD-like payload types.
- Layout: `QLayoutItem`, `QLayout`, `QGridLayout`, `QBoxLayout`, `QHBoxLayout`, `QVBoxLayout`, `QFormLayout`.
- Graphics View framework: `QGraphicsItem` hierarchy, `QGraphicsObject`, `QGraphicsWidget`, `QGraphicsProxyWidget`, scene/event classes, effects (`Blur`, `DropShadow`, `Opacity`, etc.), gesture types.

### Integration role
This file functions as a ground-truth ABI contract for Qt’s BIC tests: any change in vtable order, object size, base offset, or abstract/override status can break binary compatibility for downstream apps/plugins built against this Qt release.

### Risks / compatibility watchpoints
- Vtable slot reordering or adding virtuals in non-tail positions will break ABI.
- Multiple inheritance thunk offsets are fragile across layout changes.
- Classes with pure-virtual entries are especially sensitive to accidental signature drift.
- Small POD-like option structs (`QStyleOption*`) are often copied across module boundaries; size/alignment drift is high risk.
- This is only chunk 2/3; conclusions must be validated against surrounding chunks for complete class coverage.

### Study notes
- `QWidget` descendants repeatedly show dual inheritance (`QObject` + `QPaintDevice`) with secondary vptr region; learn this pattern first.
- `QGraphicsWidget`/`QGraphicsProxyWidget` are key complex cases (QObject + QGraphicsItem + QGraphicsLayoutItem with multiple thunk sections).
- For future diffing, prioritize: `QWidget`, `QAbstractItemView`, `QStyle`, `QLayout`, `QGraphicsItem` families since they have broad downstream ABI impact.

### Chunk 3: `chunk-645c5a9f8d09-00003-of-00003`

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
