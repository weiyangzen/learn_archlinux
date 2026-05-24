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
