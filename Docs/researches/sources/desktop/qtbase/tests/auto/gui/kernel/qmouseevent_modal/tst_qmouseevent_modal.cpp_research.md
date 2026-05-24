# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qmouseevent_modal/tst_qmouseevent_modal.cpp

Source group: `group-016215-fd49042c5ea3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qmouseevent_modal/.gitignore`
**Purpose**
- Ignores the local test binary `tst_qmouseevent_modal` produced by build/test runs.

**Important symbols/configuration**
- Single entry: `tst_qmouseevent_modal`.

**Dependencies**
- None at code level; tied to build artifact naming from the test target.

**Integration role**
- Keeps repository clean during local/CI test execution by excluding generated executable from VCS status.

**Risks**
- If target name changes and `.gitignore` is not updated, build artifacts may appear as untracked files.

**Study notes**
- This is consistent with Qt test folder convention: ignore per-test executable by target name.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qmouseevent_modal/CMakeLists.txt`
**Purpose**
- Defines and wires the `tst_qmouseevent_modal` auto test into Qt’s test build system.

**Important symbols/configuration**
- Standalone guard:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` initializes standalone project mode.
- Standalone dependency bootstrap:
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`.
- Test target:
  - `qt_internal_add_test(tst_qmouseevent_modal ...)`
  - Source: `tst_qmouseevent_modal.cpp`
  - Linked libs: `Qt::Gui`, `Qt::Widgets`.

**Dependencies**
- CMake >= 3.16 in standalone mode.
- Qt internal test macros via `Qt6BuildInternals`.
- GUI/widgets runtime stack for mouse and modal dialog behavior.

**Integration role**
- Makes this regression test runnable both inside Qt’s monorepo build and as standalone test packaging.

**Risks**
- Uses internal Qt build API (`qt_internal_add_test`), so portability outside Qt’s expected build environment is limited.
- Missing platform-specific guards means behavior differences rely on test logic robustness, not CMake gating.

**Study notes**
- This is a typical Qt auto-test CMake pattern: conditional standalone setup + internal add-test macro.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qmouseevent_modal/tst_qmouseevent_modal.cpp`
**Purpose**
- Regression test for historical bug/task “22500”: verifies mouse press/release state remains correct when a modal dialog is executed from a button press handler.

**Important symbols/configuration**
- `TestButton : QPushButton`
  - Overrides `hitButton()` to accept full rect hit area.
- `tst_qmouseevent_modal` test object
  - Slots: `initTestCase()`, `cleanupTestCase()`, `mousePressRelease()`.
- `TstWidget`
  - Contains test button `pb` and modal dialog `d`.
  - Connects `pb->pressed()` to `buttonPressed()` which calls `d->exec()`.
- `TstDialog : QDialog`
  - Modal dialog with counter `c`.
  - `showEvent()` schedules:
    - `releaseMouse()` after 1 ms (`QTest::mouseRelease` on original button)
    - `closeDialog()` after 100 ms (`accept()` and increment counter if visible).
- Assertions in `mousePressRelease()`
  - Repeated `QTest::mousePress` calls.
  - `QTRY_VERIFY(!d->isVisible())`, `count()` increments each cycle, and `!pb->isDown()` each time.

**Dependencies**
- Qt Test (`QTest`, `QTRY_VERIFY`, `QTEST_MAIN`).
- Qt Widgets (`QWidget`, `QPushButton`, `QDialog`).
- Qt Core timing (`QTimer::singleShot`).
- Event-loop semantics from modal `exec()`.

**Integration role**
- Exercises a critical GUI event-flow edge case: input state cleanup across nested/modal event loops.
- Protects against regressions where pressed state or release dispatch gets lost when modal dialogs interrupt normal mouse sequence.

**Risks**
- Timing-sensitive (`1 ms` and `100 ms` timers) can be flaky under heavy CI load or slow virtualized environments.
- Uses old SIGNAL/SLOT string syntax; compile-time signal/slot validation is weaker than function-pointer syntax.
- Relies on synchronous modal `exec()` path; behavior may differ on some window systems/platform plugins.
- `setObjectName(name)` is passed `0` in construction (`name` nullable), potentially producing empty name; harmless here but odd.

**Study notes**
- Key behavior under test is not click activation but press-state recovery (`isDown()` false after modal roundtrip).
- The explicit `mouseRelease` from dialog is central: it simulates release delivery to the originating widget while modal loop is active.
- Good candidate for modernization if touched: new connect syntax and reduced hard-coded timer delays with stronger synchronization primitives.

