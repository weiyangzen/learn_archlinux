## CHUNK Notes: `sources/desktop/qtbase/tests/auto/bic/data/QtGui.6.2.0.linux-gcc-amd64.txt` (bytes `0-262144`)

### Purpose
This is a generated ABI baseline dump for Qt 6.2.0 (`QtGui`) on Linux/GCC/x86_64.  
It records binary layout details (class size/alignment, inheritance graphs, vtables/VTTs, thunks) used by Qt’s binary compatibility (`bic`) tests.

### Important symbols / configuration observed
- Extensive ABI records for:
  - `std`/`__gnu_cxx` runtime types (`std::exception`, iostream internals, filesystem, threading/future types).
  - POSIX/glibc structs (`pthread_*`, `timeval`, `timespec`, `_IO_FILE`, etc.).
  - Core Qt object model: `QObject`, `QCoreApplication`, `QGuiApplication`, `QMetaObject`.
  - Qt model/view stack: `QAbstractItemModel`, `QAbstractProxyModel`, `QSortFilterProxyModel`, `QStringListModel`, etc.
  - Qt IO/process/filesystem classes: `QIODevice`, `QFileDevice`, `QFile`, `QProcess`, `QSaveFile`, `QTemporaryFile`.
  - Event hierarchy: `QEvent` → `QInputEvent` → `QPointerEvent`/`QSinglePointEvent` and concrete events (`QMouseEvent`, `QWheelEvent`, `QTouchEvent`, etc.).
  - GUI/rendering types: `QPaintDevice`, `QImage`, `QPixmap`, `QBitmap`, `QColor`, `QTransform`, `QFont`, text layout classes.
  - Accessibility interfaces and events (`QAccessible*`).
- ABI-sensitive markers:
  - `size=`, `align=`, base layout chains.
  - Vtable slot ordering and pure virtual markers (`__cxa_pure_virtual`).
  - Itanium ABI symbols (`_ZTV*`, `_ZTI*`, `_ZTT*`, construction vtables).
  - `std::__cxx11` namespace usage indicates GNU C++11 ABI mode assumptions.
- Chunk ends mid-symbol (`QIma...`), confirming this is only part 1/2.

### Dependencies
- Strongly tied to:
  - GCC/libstdc++ ABI implementation details.
  - glibc/pthread and Linux system ABI.
  - QtCore + QtGui exported/public class layouts.
- Not portable as-is across compiler versions, libc variants, or non-amd64 targets.

### Integration role in repository
- Serves as golden reference data for automated ABI regression checks in `tests/auto/bic`.
- Test tooling likely diffs current build-generated ABI dump against this file to detect binary-incompatible changes in QtGui.

### Risks / caveats
- High false-positive risk if toolchain or build config drifts (GCC/libstdc++/glibc updates).
- Internal STL/runtime symbols are noisy; many changes may be external-toolchain-driven, not Qt API regressions.
- Any class size, alignment, inheritance, or vtable slot reorder in exported Qt types can signal ABI break.
- Since this is chunked/truncated, conclusions about complete coverage must wait for chunk 2.

### Study notes
- For ABI review, prioritize Qt exported classes over `std::__*` internals.
- Watch especially:
  - vtable order in polymorphic Qt types,
  - object size/alignment changes,
  - multiple-inheritance adjustments (e.g., `QWindow` with `QObject` + `QSurface` thunks),
  - event/model class hierarchy stability.
- Treat this file as generated test artifact, not hand-maintained source logic.
