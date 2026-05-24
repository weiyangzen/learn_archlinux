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
