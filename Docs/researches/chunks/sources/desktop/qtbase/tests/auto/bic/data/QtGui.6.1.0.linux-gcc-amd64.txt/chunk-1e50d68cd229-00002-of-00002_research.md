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
