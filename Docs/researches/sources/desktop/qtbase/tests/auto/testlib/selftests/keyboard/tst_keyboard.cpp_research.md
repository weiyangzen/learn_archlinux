# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/keyboard/tst_keyboard.cpp

Source group: `group-016528-e2b7fe72b110`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/keyboard/CMakeLists.txt`

**Purpose**
Builds the `keyboard` selftest executable for Qt TestLib keyboard-event behavior validation.

**Important symbols / configuration**
- `qt_internal_add_executable(keyboard ...)`
- `NO_INSTALL`: test binary is not installed.
- `EXCEPTIONS`: enables exceptions for this target.
- `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps output local to test build dir.
- `SOURCES`: `tst_keyboard.cpp`.
- `LIBRARIES`:
  - `Qt::Gui`, `Qt::GuiPrivate`
  - `Qt::Test`, `Qt::TestPrivate`
- `qt_internal_apply_testlib_coverage_options(keyboard)`: applies coverage/instrumentation settings used by TestLib selftests.

**Dependencies**
Relies on internal Qt CMake APIs and both public/private Qt GUI/Test modules, indicating this is an internal validation target (not external API sample code).

**Integration role**
Part of `tests/auto/testlib/selftests`, so it checks behavior of Qt’s own test infrastructure and event delivery path, feeding CI regression detection.

**Risks**
Use of private modules (`GuiPrivate`, `TestPrivate`) ties this test to internal API layout and can require updates when internals shift.

**Study notes**
This file is minimal but important: it shows the test is intentionally internal, coverage-aware, and built with private hooks for platform capability checks.

---

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/keyboard/tst_keyboard.cpp`

**Purpose**
Verifies that synthetic keyboard input (`QTest::keyPress`/`keyRelease`) delivered to a `QWindow` produces correct event order and key-event fields.

**Important symbols / behavior**
- `class tst_Keyboard : public QObject` with slot `keyPressAndRelease()`.
- `class KeyWindow : public QWindow` overrides:
  - `keyPressEvent(QKeyEvent*)`
  - `keyReleaseEvent(QKeyEvent*)`
- Events are deep-copied into `QSharedPointer<QKeyEvent>` and appended to `mEventOrder`, preserving observed sequence/data beyond callback scope.
- Test flow:
  1. Show window, set geometry.
  2. `QTest::qWaitForWindowExposed(&window)`.
  3. Capability-aware activation handling:
     - Checks `QGuiApplicationPrivate::platformIntegration()->hasCapability(QPlatformIntegration::WindowActivation)`.
     - If unsupported, pre-registers expected warning via `QTest::ignoreMessage(...)`.
  4. `QTest::qWaitForWindowActive(&window)`.
  5. Send `Qt::Key_A` press/release.
  6. Assert exactly 2 events and validate:
     - types: `KeyPress`, `KeyRelease`
     - key: `Qt::Key_A`
     - modifiers: `Qt::NoModifier`
     - text: `"a"`
     - `isAutoRepeat() == false`
- Entry point: `QTEST_MAIN(tst_Keyboard)`.

**Dependencies**
- Qt Test APIs: `<QtTest/qtest.h>`
- Windowing/event types: `<QtGui/qwindow.h>`
- Qt private platform internals:
  - `<QtGui/private/qguiapplication_p.h>`
  - `<QtGui/qpa/qplatformintegration.h>`

**Integration role**
Selftest for Qt TestLib input synthesis against GUI event dispatch. It validates stable expectations across platforms, including fallback behavior on platforms without window activation capability.

**Risks**
- Platform variance:
  - Activation capability differences may affect reliability/timing.
  - Expected text `"a"` assumes current key mapping/layout behavior for `Qt::Key_A`.
- Timing/flakiness potential from exposed/active waits in CI/display backends.
- Private API usage (`QGuiApplicationPrivate`) increases maintenance burden if internals change.

**Study notes**
Good reference for robust cross-platform GUI tests:
- gate behavior on platform capabilities,
- explicitly capture expected warnings,
- verify full event payload (not only event count/type),
- snapshot event objects to avoid lifetime issues.

