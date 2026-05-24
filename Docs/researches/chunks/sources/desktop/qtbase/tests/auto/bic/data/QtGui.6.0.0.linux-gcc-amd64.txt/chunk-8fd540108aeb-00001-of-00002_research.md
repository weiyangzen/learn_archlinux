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
