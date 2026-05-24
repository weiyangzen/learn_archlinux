# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qevent/CMakeLists.txt

Source group: `group-016192-1567d6243869`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/gui/kernel/qevent/.gitignore`
- **Purpose:** Ignores the generated test binary `tst_qevent` in this test directory.
- **Important symbols/configuration:** Single ignore entry: `tst_qevent`.
- **Dependencies:** Implicitly tied to local build output naming from Qt/CMake test target.
- **Integration role:** Keeps repository clean during local/CI builds by preventing accidental commit of compiled test artifacts.
- **Risks:** If build output name changes, ignore rule may become stale and artifacts could leak into `git status`.
- **Study notes:** Minimal but useful signal that this directory builds a standalone executable test named `tst_qevent`.

## `sources/desktop/qtbase/tests/auto/gui/kernel/qevent/CMakeLists.txt`
- **Purpose:** Defines and registers the `tst_qevent` auto-test target for Qt GUI/kernel event tests.
- **Important symbols/configuration:**
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Bootstraps standalone test project with `Qt6BuildInternals` + `STANDALONE_TEST`.
  - `qt_internal_add_test(tst_qevent ...)` with source `tst_qevent.cpp`.
  - Links `Qt::Gui` and `Qt::CorePrivate`.
- **Dependencies:** Qt internal CMake APIs, Qt GUI module, and private Core APIs (via `Qt::CorePrivate`).
- **Integration role:** Hooks this test into Qt’s internal test pipeline while still supporting out-of-tree standalone execution.
- **Risks:** Use of private API linkage (`Qt::CorePrivate`) can be brittle across internal refactors.
- **Study notes:** This file confirms the test exercises both public GUI events and at least one private Core event type.

## `sources/desktop/qtbase/tests/auto/gui/kernel/qevent/tst_qevent.cpp`
- **Purpose:** Validates event object cloning across many Qt event classes and verifies `QEvent::registerEventType()` allocation behavior, including exhaustion paths.
- **Important symbols/configuration:**
  - Feature-gated macro sets: `QT_CONFIG(future|wheelevent|tabletevent|gestures|whatsthis|action|shortcut|draganddrop)`.
  - Event enumerator macros: `FOR_EACH_CORE_EVENT`, `FOR_EACH_GUI_EVENT`, `FOR_EACH_EVENT`.
  - `clone()` test: constructs each event type, calls `clone()`, compile-time checks return type, then deletes clone.
  - Data-driven registration test: `registerEventType_data()` + `registerEventType()`.
  - Exhaustion test: `exhaustEventTypeRegistration()` with ordered dependency on prior test success flag `registerEventTypeSucceeded`.
- **Dependencies:** `QTest` framework; Qt GUI event classes from `qevent.h`; optional private `qfutureinterface_p.h`; runtime availability of pointing devices for some constructors.
- **Integration role:** Regression safety net for event polymorphism correctness (`clone`) and global custom event-type allocator semantics.
- **Risks:**
  - Global allocator state mutation in `registerEventType` tests makes ordering and isolation important.
  - Feature flags alter compiled test surface; coverage differs by Qt build config.
  - The exhaustion test relies on prior successful execution and shared process state.
- **Study notes:**
  - Macro-driven event list is a compact inventory of clone-capable event types under current feature set.
  - The expected values in registration tests encode allocator behavior for invalid hints, occupied slots, and exhaustion boundaries.


