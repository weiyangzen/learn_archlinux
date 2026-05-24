## Chunk `chunk-230e4e3c0f18-00002-of-00004`  
**Source:** `sources/desktop/qtbase/tests/auto/bic/data/qt.6.3.0.linux-gcc-amd64.txt` (partial ABI dump)

### Purpose
This chunk is an ABI baseline snapshot for Qt 6.3.0 on Linux/GCC/amd64, used by Qt’s BIC tests to detect binary-incompatible changes (class size/alignment, inheritance layout, vtable order, pure-virtual slots, and thunk offsets).

### Important symbols / configuration signals
- Repeated `Class ... size=... align=...` blocks define concrete ABI layout contracts.
- `Vtable for ...` blocks define virtual dispatch ABI, including slot order and pure virtual requirements (`__cxa_pure_virtual`).
- Frequent `QPrivateSignal` nested classes (size 1, empty) mark Qt signal API pattern artifacts from `QObject`/MOC.
- Heavy multiple inheritance/thunk evidence:
  - `QWidget`, `QPaintDeviceWindow`, `QOffscreenSurface`, `QPdfWriter`, `QGraphicsTextItem` show secondary vptrs and `_ZThn...` thunks.
- Large polymorphic hierarchies covered in this slice:
  - Core GUI/widgets (`QWidget`, `QDialog`, `QComboBox`, `QAbstractItemView`, layouts).
  - Painting/printing (`QPaintEngine`, `QPagedPaintDevice`, `QPdfWriter`).
  - Graphics View (`QGraphicsItem*`, `QGraphicsObject`, `QGraphicsLayout*`).
  - Input/gesture (`QGesture*`, `QGestureEvent`, `QGestureRecognizer`).

### Dependencies and integration role
- Depends on Itanium C++ ABI conventions (mangled symbols like `_ZTV...`, thunk names).
- Tied to Qt module internals (`QObject`, `QAbstractItemModel`, `QWindow`, `QSurface`, etc.).
- Integrated into `qtbase/tests/auto/bic` as golden-output data for ABI regression checks across Qt releases/builds.

### Risks
- Any vtable reordering, virtual insertion/removal, or member layout change in these classes can break downstream binary compatibility.
- Multiple-inheritance classes are high-risk: pointer-adjustment thunks (`-16`, `-40`, `_ZThn...`) are sensitive to base-layout changes.
- Platform/compiler specificity: this baseline is GCC/Linux amd64; differences across compilers/targets must not be conflated.
- Abstract bases (`QStyle`, `QLayoutItem`, `QGraphicsLayout`, etc.) are especially fragile when virtual contracts evolve.

### Study notes
- Treat this as ABI contract data, not source behavior documentation.
- For change review, prioritize:
  1. `size/align` deltas,
  2. base-subobject offset deltas,
  3. vtable slot-order deltas,
  4. new/removed pure-virtual entries.
- The densest ABI surfaces in this chunk are `QAbstractItemView`, `QWidget` family, and `QGraphics*` hierarchies.
