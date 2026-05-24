## `sources/desktop/qtbase/tests/auto/bic/data/qt.6.1.0.linux-gcc-amd64.txt` (chunk `00002/00004`)

**Purpose**
- This chunk is an ABI layout snapshot for Qt 6.1.0 on Linux/GCC AMD64, used as test baseline data for binary compatibility checks.
- It records vtable slots, class sizes/alignment, inheritance graphs, and thunk-adjusted entries for many QtGui/QtWidgets classes.

**Important symbols/configuration**
- Repeated ABI-critical markers:
- `Vtable for <Class>` blocks with slot indexes and concrete virtual targets.
- `Class <Class> size=<n> align=<n>` with base-size/alignment and inheritance offsets.
- `__cxa_pure_virtual` entries identify abstract contract points.
- `_ZThn16_...`, `_ZThn40_...` show `this`-adjusting thunks from multiple inheritance.
- `QPrivateSignal` nested classes appear widely in `QObject`-based types (signal API hardening pattern).
- Strongly represented hierarchies:
- Model/view: `QFileSystemModel`, `QStandardItemModel`, `QAbstractItemView`, `QColumnView`.
- Paint/device/window: `QPaintDevice`, `QPaintDeviceWindow`, `QRasterWindow`, `QPdfWriter`, `QPicture`.
- Widgets: `QWidget` base plus `QAbstractButton`, `QAbstractSpinBox`, `QAbstractSlider`, `QDialog`, `QComboBox`, `QTabBar`, etc.
- Graphics View: `QGraphicsItem`, `QGraphicsObject`, shape/text/pixmap item subclasses, effects/layout classes.
- Layout subsystem: `QLayoutItem`, `QLayout`, `QGridLayout`, `QBoxLayout`, `QFormLayout`.

**Dependencies and integration role**
- Encodes cross-module ABI surfaces among `QObject`, `QCoreApplication`, `QGuiApplication`, `QApplication`, Widgets, and Graphics/View APIs.
- Serves as a reference file consumed by Qt’s BIC test machinery; test logic can diff current build ABI against this expected snapshot to catch ABI drift.

**Risks / compatibility hotspots**
- Any change in virtual function order, added/removed virtuals, or override movement will shift vtable slots and break ABI.
- Size/alignment changes (`size`, `align`, base offsets) in exported/public classes can break downstream binaries.
- Multiple-inheritance thunk offset changes (`-16`, `-40`, `_ZThn*`) are especially fragile for ABI stability.
- Abstract/interface classes (`QStyle`, `QLayoutItem`, `QGraphicsLayout`, etc.) are high-risk: adding pure virtuals is ABI-breaking.
- Broad foundational classes (`QWidget`, `QAbstractItemView`, `QGraphicsItem`) have large override surfaces, so regressions can cascade widely.

**Study notes**
- Read this file as a compiler-level contract, not behavioral source code.
- For ABI review, prioritize deltas in:
- class `size/align`
- vtable slot index-to-symbol mapping
- inheritance base offsets and thunk entries
- abstract vs concrete virtual entries (`__cxa_pure_virtual` transitions)
- This chunk is dense in Widgets/Graphics ABI; compare it with neighboring chunks to get full module coverage across the same baseline.
