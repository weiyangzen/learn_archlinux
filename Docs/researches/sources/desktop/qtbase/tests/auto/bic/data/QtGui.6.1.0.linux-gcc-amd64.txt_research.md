# Research: sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.1.0.linux-gcc-amd64.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.1.0.linux-gcc-amd64.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.1.0.linux-gcc-amd64.txt/chunk-1e50d68cd229-00001-of-00002_research.md` |
| 2 | 262144-307262 | `Docs/researches/chunks/sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.1.0.linux-gcc-amd64.txt/chunk-1e50d68cd229-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-1e50d68cd229-00001-of-00002`

## `sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.1.0.linux-gcc-amd64.txt` (chunk `00001/00002`)

### Purpose
ABI baseline snapshot for QtGui/related QtCore types on Linux GCC amd64, used by QtBase auto `bic` tests to detect binary-compatibility drift (class size/alignment/layout, vtables/VTTs, inheritance offsets).

### Important Symbols / Configuration Seen
- ABI metadata format: `Class ... size= align=`, base layout trees, `Vtable for ...`, `VTT for ...`, construction vtables, thunks (`_ZThn...`).
- Toolchain/target encoded in filename: `QtGui.6.1.0.linux-gcc-amd64` (platform/compiler specific).
- Large coverage of:
  - C++ runtime/std ABI types (`std::exception`, `std::type_info`, threading/future/mutex classes, libstdc++ internals).
  - QtCore object model (`QObject`, `QMetaObject`, `QCoreApplication`, `QThread`, `QIODevice`, model/view classes).
  - QtGui/event/paint stack (`QEvent` hierarchy, `QWindow`, `QPaintDevice`, `QImage`, `QPixmap`, `QPainter`, `QPdfWriter`, accessibility interfaces).
- Multiple inheritance-sensitive classes are present (`QWindow`, `QPaintDeviceWindow`, `QPdfWriter`) with secondary vptr segments and thunk entries.

### Dependencies
- Strongly coupled to:
  - GCC/libstdc++ ABI internals.
  - glibc/pthread structs (`pthread_*`, `timespec`, etc.).
  - Qt module boundaries (QtCore + QtGui classes appearing together in ABI surface).

### Integration Role
- Serves as golden data for automated ABI comparison in Qt’s binary compatibility tests.
- Changes in generated dumps vs this baseline indicate potential ABI breaks or environment/toolchain mismatch.

### Risks
- High false-positive risk across compiler/libstdc++/glibc version changes even without Qt source ABI intent.
- Platform-specific by design; not portable baseline.
- Includes many transitive std/libc symbols, which can create noise when triaging failures.
- This is a partial chunk (ends mid-`QPicture`), so conclusions about full file coverage must wait for chunk 2.

### Study Notes
- Prioritize Qt-exported/public classes and their vtable signatures over low-level std helper types.
- For ABI break triage, first inspect:
  - class `size/align` changes,
  - base class order/offset changes,
  - added/removed/reordered virtuals,
  - new thunk/offset adjustments in MI classes.
- `__cxa_pure_virtual` entries flag abstract slots; changes there often indicate virtual API shape changes.

### Chunk 2: `chunk-1e50d68cd229-00002-of-00002`

## `sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.1.0.linux-gcc-amd64.txt` (chunk `...00002-of-00002`)

### Purpose
This chunk is ABI snapshot data for QtGui (Qt 6.1.0, Linux, GCC, amd64), used by Qt’s BIC tests to detect binary-incompatible changes (class size/alignment, inheritance layout, vtable slot order, thunk offsets).

### Important symbols and configuration surfaced here
- Core ABI metadata patterns:
  - `Class <name>` blocks with `size`, `align`, `base size`.
  - `Vtable for <name>` with exact slot ordering and overridden functions.
  - Subobject offsets (`QSurface` at `16`, `QPaintDevice` at `40` in `QRasterWindow`) and thunks (`_ZThn16...`, `_ZThn40...`).
- High-signal classes in this chunk:
  - `QRasterWindow`: complex multiple inheritance ABI (`QPaintDeviceWindow` + `QSurface` + `QPaintDevice`) with nontrivial vtable/thunks.
  - `QStandardItemModel`: large virtual surface (51 vtable entries), important for model/view ABI stability.
  - `QSyntaxHighlighter`, `QValidator`: abstract contract evidenced by `__cxa_pure_virtual` slots.
  - Validator hierarchy: `QValidator` -> `QIntValidator`/`QDoubleValidator`/`QRegularExpressionValidator` with size differences (`24`, `40`, `16`).
  - Text object hierarchy (`QTextObject`, `QTextBlockGroup`, `QTextFrame`, `QTextList`, `QTextTable`) showing QObject-based polymorphic layering.
- Also includes libstdc++ internal helper class instantiations (`__gnu_cxx::__stoa::*_Save_errno/_Range_chk`) for multiple numeric/wchar conversion templates.

### Dependencies
- Qt object model: `QObject`, meta-object functions (`metaObject`, `qt_metacast`, `qt_metacall`).
- Qt GUI/model/text modules: `QWindow`, `QPaintDevice`, `QAbstractItemModel`, text document classes, undo/validator classes.
- Toolchain ABI: GCC/Itanium C++ ABI details are explicit (mangled thunk symbols, vtable layout style).
- Standard library internals (GNU libstdc++) appear in dump output.

### Integration role
- Serves as the “known-good ABI baseline” for automated `tests/auto/bic` checks.
- Future builds are compared against this data; any class layout/vtable drift flags potential ABI breaks for downstream binary consumers/plugins.

### Risks and caveats
- Highly compiler/platform specific: baselines are not portable across compilers/architectures/ABI modes.
- False positives can occur from legitimate toolchain-level ABI emission differences, even without Qt API intent changes.
- `__gnu_cxx::__stoa` entries are noisy for Qt-focused review; they can distract from Qt class ABI diffs.
- Chunk-only view: no semantic behavior, only binary shape; cannot infer runtime correctness or source intent.

### Study notes
- For ABI review, prioritize:
  1. Vtable slot order/count changes.
  2. Class `size/align` changes.
  3. Base/subobject offset changes and thunk presence.
- `QRasterWindow` and `QStandardItemModel` are high-impact sentinels due to complex polymorphism.
- Abstract-class pure-virtual slots are good markers for contract stability (`QSyntaxHighlighter::highlightBlock`, `QValidator::validate` path).
