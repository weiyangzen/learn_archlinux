# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qinputdevice/tst_qinputdevice.cpp

Source group: `group-016210-a02b537190a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qinputdevice/CMakeLists.txt`

**Purpose**
- Defines the `tst_qinputdevice` Qt auto-test target in QtBase’s GUI/kernel test suite.

**Important symbols/configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test target declaration:
  - `qt_internal_add_test(tst_qinputdevice ...)`
  - Source: `tst_qinputdevice.cpp`
  - Linked libs: `Qt::Gui`, `Qt::GuiPrivate`

**Dependencies**
- Public GUI API (`Qt::Gui`) and private internals (`Qt::GuiPrivate`).
- Qt build internals package for standalone test builds.

**Integration role**
- Bridges test source into Qt’s internal test infrastructure.
- Supports both in-tree Qt builds and standalone test execution setups.

**Risks**
- Dependency on `Qt::GuiPrivate` makes test sensitive to internal API changes.
- Build behavior differs by `QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT` flags; misconfiguration can break standalone runs.

**Study notes**
- Useful reference for Qt test target wiring patterns using `qt_internal_add_test`.
- The standalone guard pattern is common in Qt auto-tests that can be built out-of-tree.

---

## FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qinputdevice/tst_qinputdevice.cpp`

**Purpose**
- Verifies multi-seat input-device registration and primary-device selection behavior for keyboards and pointing devices in Qt GUI input stack.

**Important symbols/configuration**
- Test class: `tst_QInputDevice` with slot `multiSeatDevices()`.
- Helpers:
  - `getPrimaryKeyboard(seatName)` scans `QInputDevice::devices()` and prefers a “master” keyboard (parent not another `QInputDevice`).
  - `getPrimaryPointingDevice(seatName)` prefers mouse master pointer, otherwise touchpad fallback.
- Core APIs exercised:
  - `QWindowSystemInterface::registerInputDevice(...)`
  - `QInputDevice::devices()`
  - `QInputDevice::primaryKeyboard([seat])`
  - `QPointingDevice::primaryPointingDevice([seat])`
  - Private lookup: `QInputDevicePrivate::fromId(...)` and `hasCapability(...)`
- Capability assertions:
  - Device `1010` has `Scroll`; device `2010` does not.

**Dependencies**
- Qt Test framework: `<QTest>`, `QTEST_MAIN`.
- QPA/internal window-system interface: `<qpa/qwindowsysteminterface.h>`.
- Public input APIs: `qinputdevice.h`, `qpointingdevice.h`.
- Private header: `qinputdevice_p.h` (internal lookup/capability checks).

**Integration role**
- Acts as a regression/behavior test between:
  - QPA device registration path,
  - global device registry,
  - per-seat primary device resolution logic.
- Validates both global and seat-scoped primary selection.

**Risks**
- Uses private API (`QInputDevicePrivate`), increasing brittleness across refactors.
- Relies on assumptions about “master” device detection via parent relationships.
- Environment-dependent fallback checks:
  - If helper cannot detect a local primary, test compares against hardcoded fallback IDs (`1` and `1 << 33`), which may be fragile if platform defaults evolve.
- Static casts to `QPointingDevice*` assume type coherence with `DeviceType` values.

**Study notes**
- Good map of how Qt models seat-aware input (`seatName`) and capabilities.
- Demonstrates practical test construction for synthetic device registration and capability verification.
- Highlights interaction between public API guarantees and internal implementation checks in Qt tests.

