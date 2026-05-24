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
