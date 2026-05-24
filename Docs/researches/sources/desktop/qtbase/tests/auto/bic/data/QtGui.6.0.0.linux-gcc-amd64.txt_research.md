# Research: sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.0.0.linux-gcc-amd64.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.0.0.linux-gcc-amd64.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.0.0.linux-gcc-amd64.txt/chunk-8fd540108aeb-00001-of-00002_research.md` |
| 2 | 262144-307262 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.0.0.linux-gcc-amd64.txt/chunk-8fd540108aeb-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8fd540108aeb-00001-of-00002`

## `sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.0.0.linux-gcc-amd64.txt` (chunk `8fd540108aeb-00001-of-00002`)

**Purpose**
- ABI baseline data for Qt’s BIC test suite: class sizes/alignments, inheritance trees, vtables/VTTs, and symbol thunks for a specific target (`QtGui` `6.0.0` on `linux-gcc-amd64`).
- This chunk is a partial dump (bytes `0-262144`), not hand-written source.

**Important symbols/configuration observed**
- Toolchain/stdlib ABI surface is included heavily (`std::*`, `__gnu_cxx::*`, pthread/glibc structs), indicating the baseline captures full linked type layout context.
- Core Qt object model is present: `QObject`, `QMetaObject`, many `QPrivateSignal` markers, meta-call/meta-cast slots, and large virtual tables.
- Large model/view hierarchy coverage: `QAbstractItemModel`, `QAbstractListModel`, `QAbstractTableModel`, `QAbstractProxyModel`, `QSortFilterProxyModel`, `QIdentityProxyModel`, `QFileSystemModel`, etc.
- Event system hierarchy is deeply represented: `QEvent` → `QInputEvent` → `QPointerEvent` → `QSinglePointEvent` and concrete events (`QMouseEvent`, `QWheelEvent`, `QTouchEvent`, `QDrag*`, etc.).
- IO/process/threading classes are included: `QIODevice`, `QFileDevice`, `QFile`, `QProcess`, `QThread`, `QThreadPool`, `QFutureInterfaceBase`, mutex/condition types.
- Graphics/windowing stack is prominent: `QPaintDevice`, `QImage`, `QPixmap`, `QWindow`, `QPaintDeviceWindow`, `QPdfWriter`, `QOpenGL*`.
- Accessibility contracts are extensive (`QAccessible*` interfaces/events/plugins), with many pure-virtual entries (`__cxa_pure_virtual`), showing strict ABI contracts.
- Multiple inheritance/thunk-sensitive classes are visible (`QWindow`, `QOffscreenSurface`, `QPaintDeviceWindow`, `QPdfWriter`) with non-zero base offsets and `_ZThn*` entries.

**Dependencies and integration role**
- Depends on GCC/libstdc++ ABI, glibc/pthread ABI, and QtCore/QtGui exported type system.
- Used as a golden reference by automated BIC checks to detect binary-incompatible changes between current build output and this stored baseline.

**Risks**
- High false-positive risk from compiler/libstdc++/platform drift (even if Qt API code is unchanged).
- Any change to class size/alignment, vtable order, virtual overrides, or MI offsets can trigger ABI break reports.
- This is chunk `1/2`; final judgments require chunk `2/2` because the file is truncated mid-record (`QPicture` section).

**Study notes**
- Prioritize Qt-owned public/semipublic classes over std/glibc noise when triaging diffs.
- Pay special attention to MI classes and event/model hierarchies; they are most ABI-fragile.
- Treat pure-virtual slot order and thunk offsets as compatibility-critical, not cosmetic.

### Chunk 2: `chunk-8fd540108aeb-00002-of-00002`

## File: `sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.0.0.linux-gcc-amd64.txt` (chunk `8fd540108aeb-00002-of-00002`)

- **Purpose**
  - This chunk is ABI reference data (not executable source): class layout, vtable slots, object size/alignment, base-subobject offsets, and thunks for QtGui-related types on the target tuple encoded in the filename (`Qt 6.0.0`, `linux`, `gcc`, `amd64`).
  - It serves as a golden baseline for Qt’s binary-compatibility (BIC) tests.

- **Important symbols / configuration captured**
  - Config is implicit in filename and symbol mangling style (Itanium C++ ABI).
  - High-value ABI symbols shown:
    - Multi-inheritance and thunk-heavy type: `QRasterWindow` (`QWindow` + `QSurface` + `QPaintDevice`) with non-zero adjustment thunks (`_ZThn16_...`, `_ZThn40_...`) and multiple vptr regions.
    - Model/view ABI surface: `QStandardItem`, `QStandardItemModel` with many virtual overrides (`index`, `parent`, `data`, `setData`, DnD/mime methods, `roleNames`, `multiData`).
    - Text stack object graph: `QTextObject`, `QTextBlockGroup`, `QTextFrame`, `QTextList`, `QTextTable`.
    - Validation hierarchy: abstract-ish `QValidator` (`__cxa_pure_virtual` entry), concrete `QIntValidator`, `QDoubleValidator`, `QRegularExpressionValidator`.
    - Undo framework: `QUndoCommand`, `QUndoStack`, `QUndoGroup`.
  - Repeated `QPrivateSignal` empty classes confirm Qt signal API-shaping artifacts in ABI.
  - Numerous `__gnu_cxx::__stoa<...>::_Save_errno/_Range_chk` entries reflect libstdc++ template-instantiation leakage into dump scope.

- **Dependencies inferred from chunk**
  - QtCore object model (`QObject`, `metaObject`, `qt_metacast`, `qt_metacall`) across most classes.
  - Qt GUI/windowing abstractions (`QWindow`, `QPaintDeviceWindow`, `QSurface`, `QPaintDevice`).
  - Qt model/view, text, and undo subsystems.
  - GCC/libstdc++ ABI and C++ runtime (`__cxa_pure_virtual`, mangled thunk symbols).

- **Integration role**
  - This data is likely diffed against newly generated ABI dumps during CI/tests; any size/vtable/order/thunk changes indicate potential binary-compatibility regressions for QtGui public types.
  - It is platform/compiler-specific; other baselines are expected for different targets.

- **Risks / watch points**
  - ABI fragility around:
    - Virtual function slot order changes.
    - Class size/alignment changes.
    - Base offset/thunk adjustment changes in multiple inheritance (`QRasterWindow` is a prime hotspot).
  - Abstract/pure-virtual signature drift (`QValidator`, `QSyntaxHighlighter`) can silently break plugin/subclass binaries.
  - Toolchain/version drift (gcc/libstdc++ changes) can alter dump noise (`__gnu_cxx` internals), complicating signal-vs-noise review.

- **Study notes**
  - Prioritize reviewing classes with large vtables and multiple inheritance first (`QRasterWindow`, `QStandardItemModel`).
  - Track three invariants per class: `size/align`, virtual slot ordering, and base-subobject offsets.
  - Treat `__gnu_cxx::__stoa` blocks as mostly toolchain artifacts unless test logic explicitly asserts them.
