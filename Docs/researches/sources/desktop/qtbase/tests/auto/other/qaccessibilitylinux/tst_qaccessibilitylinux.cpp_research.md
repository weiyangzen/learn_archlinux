# Research: sources/desktop/qtbase/tests/auto/other/qaccessibilitylinux/tst_qaccessibilitylinux.cpp

Source group: `group-016437-b82b0b45e983`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/other/qaccessibilitylinux/CMakeLists.txt`

**Purpose**
- Defines and conditionally enables the `tst_qaccessibilitylinux` auto-test for Qt Linux accessibility (AT-SPI over D-Bus).

**Important symbols/configuration**
- Standalone bootstrap:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Hard gating:
  - Returns early unless `QT_FEATURE_accessibility` is enabled.
  - Requires target `Qt::LinuxAccessibilitySupportPrivate`.
  - Skips in `QT_BUILD_STANDALONE_TESTS AND QT_WILL_INSTALL` mode.
- Test registration:
  - `qt_internal_add_test(tst_qaccessibilitylinux ...)`.
  - `DBUS_INTERFACE_SOURCES` includes `Bus.xml` to generate D-Bus interface glue (`bus_interface.h` usage in test).
- Include path note:
  - Adds private platformsupport include dir for `struct_marshallers_p.h` transitively used by generated D-Bus headers.

**Dependencies**
- Qt libs: `Qt::DBus`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::LinuxAccessibilitySupportPrivate`, `Qt::Widgets`.
- Internal XML API description: `src/platformsupport/linuxaccessibility/dbusxml/Bus.xml`.

**Integration role**
- Connects test source to Qt’s internal Linux accessibility stack and generated D-Bus bindings, ensuring test is only built where backend support exists.

**Risks**
- Uses private/internal APIs and private targets, so build can break with internal refactors.
- Conditional returns may silently skip test in some CI/build modes.

**Study notes**
- This file is mostly build gating + wiring; behavioral coverage is entirely in `tst_qaccessibilitylinux.cpp`.


### FILE: `sources/desktop/qtbase/tests/auto/other/qaccessibilitylinux/tst_qaccessibilitylinux.cpp`

**Purpose**
- End-to-end QtTest suite validating Qt Widgets accessibility exposure via AT-SPI D-Bus interfaces on Linux.
- Verifies role/name/parent-child tree, text editing semantics, value interfaces, table/tree mapping, and focus behavior.

**Important symbols/configuration**
- `AccessibleTestWindow`: helper widget with `addWidget()` (show + wait exposed) and `clearChildren()` (rebuild layout after deleting children).
- `tst_QAccessibilityLinux`:
  - Constructor forces accessibility on: `QT_LINUX_ACCESSIBILITY_ALWAYS_ON=1`.
  - Holds `DBusConnection`, root interfaces, and main window interface.
- D-Bus helpers:
  - `getChildren()` reads `GetChildren` into `QSpiObjectReferenceArray`.
  - `getParent()` parses `Parent` property.
  - `getInterface(path, iface)` factory.
  - `getAtspiState()` and `hasState()` decode `GetState` bitmask.
- Startup flow (`initTestCase()`):
  - Forces `"fusion"` style to reduce style-dependent extra accessibility nodes.
  - Pings `org.a11y.Bus` (`OrgA11yStatusInterface`) to auto-start AT-SPI bus.
  - Skips test if AT-SPI unavailable.
- Test coverage methods:
  - `testLabel`, `testLineEdit`, `testListWidget`, `testTreeWidget`, `testTextEdit`, `testSlider`, `testFocus`.
- Known expected failures:
  - `QEXPECT_FAIL` in `testTextEdit` for word-boundary spacing behavior mismatch.

**Dependencies**
- Qt modules: Test, GUI, Widgets, D-Bus.
- AT-SPI constants: `<atspi/atspi-constants.h>`.
- Qt private headers: `dbusconnection_p.h`, `struct_marshallers_p.h`.
- Generated D-Bus interface header: `bus_interface.h` (from `Bus.xml`).

**Integration role**
- Acts as integration contract between Qt accessibility implementation (`Qt::LinuxAccessibilitySupportPrivate`) and external AT-SPI consumers (screen readers/assistive tech) via standard D-Bus interfaces (`Accessible`, `Text`, `EditableText`, `Table`, `Value`, `Component`).

**Risks**
- Environment-sensitive:
  - Requires running session bus + AT-SPI service + libatspi2 presence.
  - Timing/race sensitivity around service startup and window exposure/focus.
- Fragility to tree ordering:
  - Many checks assume child ordering (`children.at(n)`), which may vary with backend/style changes.
- Private API coupling:
  - Depends on private Qt headers/types and generated marshalers.
- Minor suspicious test code:
  - In `testLabel`, second `addWidget` call uses `l` instead of `a11yEmpty`; likely typo and potential coverage skew.

**Study notes**
- Test intent is behavioral conformance at D-Bus boundary, not unit-level implementation details.
- `testTreeWidget` gives a clear mapping example from tree/table indices to AT-SPI row/column semantics.
- `testLineEdit` and `testFocus` are strong references for bidirectional state sync (UI change <-> D-Bus operations/properties).

