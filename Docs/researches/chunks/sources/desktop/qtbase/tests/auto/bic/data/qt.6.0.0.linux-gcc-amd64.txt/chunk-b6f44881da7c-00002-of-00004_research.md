## CHUNK `chunk-b6f44881da7c-00002-of-00004` — `qt.6.0.0.linux-gcc-amd64.txt`

### Purpose
This chunk is an ABI snapshot segment for Qt 6.0.0 on Linux/GCC x86_64, listing class sizes/alignments, inheritance graphs, vtable slots, RTTI pointers, and thunk symbols. It serves as a baseline for binary compatibility regression checks.

### Important symbols and configuration
- ABI markers: `_ZTV*` (vtables), `_ZTI*` (RTTI), `_ZThn*` (this-adjusting thunks), `__cxa_pure_virtual` (abstract slots), and explicit vtable slot offsets.
- Platform/config is encoded in filename: `linux-gcc-amd64`, implying Itanium C++ ABI mangling and 64-bit object layout.
- Rich coverage of Qt modules/classes in this slice:
  - Painting stack: `QPaintDevice`, `QPaintEngine`, `QPagedPaintDevice`, `QPdfWriter`, `QWidget` paint hooks.
  - Widgets stack: `QWidget` lineage (`QAbstractButton`, `QDialog`, `QComboBox`, `QTabBar`, etc.).
  - Model/View stack: `QStandardItemModel`, `QAbstractItemView`, `QColumnView`.
  - Graphics View stack: `QGraphicsItem`, `QGraphicsObject`, `QGraphicsWidget`, `QGraphicsProxyWidget`, effects/layouts.

### Dependencies
- Strong dependence on QtCore/Gui/Widgets type hierarchies and virtual API surface.
- Compiler/ABI dependent output (GCC ABI behavior, vtable/thunk layout, multiple-inheritance pointer adjustments).
- Consumed by Qt test infrastructure for BIC checks (not runtime app behavior directly).

### Integration role
This chunk is part of the golden ABI data used by compatibility tests to detect:
- vtable order/slot movement,
- class size/alignment changes,
- inheritance-layout changes,
- newly abstract/removed virtuals.

### Risks
- High sensitivity to toolchain/target differences; baseline is not portable across compiler/arch variants.
- Partial-chunk view: conclusions about full class coverage or complete ABI policy must be deferred until all chunks are read.
- Many `0`/`__cxa_pure_virtual` entries are intentional ABI artifacts; misreading them as defects causes false alarms.
- Multiple inheritance + thunks (`_ZThn16`, `_ZThn32`, etc.) are easy to misinterpret without full-object layout context.

### Study notes
- `QWidget` family repeatedly shows secondary `QPaintDevice` vptr blocks, useful for understanding Qt’s paint/device MI layout.
- `QAbstractItemView` and `QGraphicsWidget` sections are good reference points for large virtual interfaces and ABI stability pressure.
- `QStyle` and `QGraphics*` classes expose many pure virtual extension points, indicating where ABI changes are most likely to break downstream binaries.
