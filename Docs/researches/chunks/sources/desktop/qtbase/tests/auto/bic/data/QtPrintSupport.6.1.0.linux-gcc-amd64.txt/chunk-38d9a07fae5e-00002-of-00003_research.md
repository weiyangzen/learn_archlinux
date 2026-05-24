## `sources/desktop/qtbase/tests/auto/bic/data/QtPrintSupport.6.1.0.linux-gcc-amd64.txt` (chunk `00002/00003`)

### Purpose
This chunk is an ABI/layout snapshot: class sizes, alignments, inheritance trees, and vtable slot layouts for Qt 6.1.0 on Linux GCC amd64.  
It looks like golden reference data for binary-compatibility testing (BIC) rather than executable source logic.

### Important symbols and configuration signals
- ABI symbols follow Itanium C++ mangling conventions: `_ZTV*` (vtables), `_ZTI*` (RTTI), `_ZThn*` (this-adjusting thunks).
- Many classes include `QPrivateSignal` inner types, showing Qt signal/slot ABI surface.
- `__cxa_pure_virtual` entries identify abstract API contracts and required overrides.
- Multiple-inheritance offsets (`-16`, `-32`, `-40`) appear in vtables and object layout; these are critical ABI details.
- Extensive coverage of widget/model/graphics families:
  - Core widget chain: `QWidget`, `QAbstractButton`, `QDialog`, `QComboBox`, `QTabBar`, `QTabWidget`, etc.
  - Item/model stack: `QStandardItemModel`, `QAbstractItemView`, `QColumnView`.
  - Layout stack: `QLayout`, `QGridLayout`, `QBoxLayout`, `QFormLayout`.
  - Graphics View stack: `QGraphicsItem`, `QGraphicsObject`, `QGraphicsWidget`, `QGraphicsProxyWidget`, `QGraphicsScene`, related events/effects.
  - Validation/text: `QValidator` and concrete validators, `QText*` classes.

### Dependencies (observed from structure)
- Heavy dependence on QtCore/QtGui/QtWidgets type hierarchies (`QObject`, `QEvent`, `QPaintDevice`, `QGraphicsItem`, etc.).
- Compiler/ABI dependence is explicit: this data is tied to GCC + amd64 + Qt version combo in filename.

### Integration role
- Serves as baseline compatibility data for automated ABI checks.
- Lets tests detect ABI drift from changes in:
  - virtual method order,
  - inheritance shape,
  - object size/alignment,
  - thunk/offset behavior in multiple inheritance.

### Risks
- Highly brittle across compiler version, flags, architecture, or Qt minor updates.
- ABI-noise risk: harmless implementation changes may still alter dump ordering/slots.
- Chunk is partial (ends mid-entry), so full-file conclusions (e.g., complete coverage) cannot be made from this slice alone.

### Study notes
- Track ABI-sensitive hotspots: `QWidget` descendants, `QGraphics*` multiple inheritance, and abstract interfaces with many pure virtual slots.
- When reviewing regressions, first compare:
  1. class `size/align`,
  2. vtable slot index changes,
  3. thunk offsets (`_ZThn*`) for MI classes.
