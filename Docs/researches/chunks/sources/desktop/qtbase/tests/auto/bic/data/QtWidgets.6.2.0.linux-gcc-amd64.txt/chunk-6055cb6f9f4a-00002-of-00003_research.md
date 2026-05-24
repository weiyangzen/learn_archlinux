## `sources/desktop/qtbase/tests/auto/bic/data/QtWidgets.6.2.0.linux-gcc-amd64.txt` (chunk 2/3)

### Purpose
This chunk is ABI snapshot data for Qt 6.2.0 (`linux-gcc-amd64`) focused on `QtWidgets`-related types. It records class size/alignment, inheritance layout, vtable slot order, and pure-virtual/override status for binary compatibility checks.

### Important symbols and configuration observed
- ABI metadata fields: `size`, `align`, `base size`, `vptr`, base-subobject offsets, and thunked entries (`_ZThn...`) for multiple inheritance.
- Qt meta-object pattern is pervasive: `metaObject`, `qt_metacast`, `qt_metacall`, plus `QPrivateSignal` marker structs.
- Many abstract contracts identified by `__cxa_pure_virtual`:
  - `QPaintEngine`, `QStyle`, `QAbstractItemDelegate`, `QLayoutItem`, `QGraphicsItem`, `QGraphicsEffect`, etc.
- Core inheritance/value points in this slice:
  - `QWidget` remains a key MI type (`QObject` + `QPaintDevice`) with virtual thunks.
  - `QPaintDeviceWindow`, `QRasterWindow`, `QPdfWriter`, `QOffscreenSurface` show MI with explicit subobject offsets.
  - Large family vtable maps for item views/layout/widgets/dialogs/graphics view stack.

### Dependencies and coupling
- Heavy coupling across QtCore/Gui/Widgets:
  - `QObject` event/meta-object base.
  - `QPaintDevice` and `QPaintEngine` for rendering.
  - `QWindow/QSurface` for windowing/surface abstraction.
  - Model/view stack (`QAbstractItemModel`, `QAbstractItemView`, delegates).
  - Graphics View stack (`QGraphicsItem`, `QGraphicsObject`, layouts/effects).
- Platform/ABI specific context is explicit in filename (`linux-gcc-amd64`), so layouts are compiler/arch-dependent.

### Integration role
- Acts as golden/reference data for BIC tests: test tooling compares current build ABI against this snapshot to detect incompatible changes in exported/public classes.

### Risks
- Any vtable slot reordering, added/removed virtuals, base-class reorder, or size/alignment change would break ABI expectations.
- MI thunks/offsets (`-16`, secondary vptr blocks) are fragile; small hierarchy edits can silently alter binary behavior.
- This is a partial chunk ending mid-entry (`QGraphicsWidget`), so conclusions must be limited to observed subset.

### Study notes
- Focus review on high-risk “ABI surfaces”: `QWidget`, `QAbstractItemView`, `QDialog` family, `QLayout` family, `QGraphics*` hierarchy.
- Track both class size and vtable order; either can fail BIC even when source compatibility looks fine.
- When diffing versions, prioritize classes with deep inheritance and many overrides (long vtables).
