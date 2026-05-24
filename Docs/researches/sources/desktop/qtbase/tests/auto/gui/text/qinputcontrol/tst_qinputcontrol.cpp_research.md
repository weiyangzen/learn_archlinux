# Research: sources/desktop/qtbase/tests/auto/gui/text/qinputcontrol/tst_qinputcontrol.cpp

Source group: `group-016285-65fa4069577f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qinputcontrol/CMakeLists.txt`

**Purpose**
Defines the `tst_qinputcontrol` auto test target in QtBase and supports both in-tree Qt builds and standalone test builds.

**Important symbols / configuration**
- `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`: bootstrap path for standalone invocation.
- `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`: pulls Qt test build internals when outside normal Qt build.
- `qt_internal_add_test(tst_qinputcontrol ...)`: registers the test executable.
- Linked libs: `Qt::Gui`, `Qt::GuiPrivate` (private API dependency is explicit).

**Dependencies**
- CMake >= 3.16 (in standalone branch).
- Qt build internals package and private GUI module symbols.

**Integration role**
Acts as the build-system entrypoint that wires the test source into Qt’s auto-test infrastructure.

**Risks**
- Reliance on `Qt::GuiPrivate` means internal API churn can break build/tests.
- Standalone/in-tree conditionals can fail if environment flags are mis-set.

**Study notes**
- This file is minimal but critical for test discoverability in CI.
- The private-module link indicates the test validates internal behavior, not public API contract only.

---

## FILE: `sources/desktop/qtbase/tests/auto/gui/text/qinputcontrol/tst_qinputcontrol.cpp`

**Purpose**
Validates `QInputControl::isAcceptableInput()` behavior across input text classes, Unicode edge cases, keyboard modifiers, and control type (`TextEdit` vs `LineEdit`).

**Important symbols / configuration**
- Test class: `tst_QInputControl` with slots:
  - `isAcceptableInput_data()`
  - `isAcceptableInput()`
  - `tabOnlyAcceptableInputForTextEdit()`
- Core API under test: `QInputControl` from `<private/qinputcontrol_p.h>`.
- Event simulation: `QKeyEvent(QKeyEvent::KeyPress, Qt::Key_unknown, modifiers, text)`.
- Data-driven table via `QTest::addColumn` / `QTest::newRow`.
- `QTEST_MAIN(tst_QInputControl)` test entry.

**Coverage highlights**
- Rejects empty string.
- Accepts printable text and specific format/control characters (e.g., ZWNJ/ZWJ, bidi marks/overrides).
- Modifier-sensitive behavior: printable Latin with `Ctrl` or `Ctrl+Shift` expected false, while several control characters remain true.
- Surrogate validation:
  - Multiple valid high/low surrogate pair boundaries accepted.
  - Invalid pairings / lone surrogate rejected.
- Control-type difference:
  - Tab (`"\t"`) accepted for `TextEdit`, rejected for `LineEdit`.

**Dependencies**
- Qt Test framework (`QTest`), Qt GUI event types (`QKeyEvent`), and private Qt GUI internals (`QInputControl` private header).

**Integration role**
Provides regression protection for low-level text-input acceptance rules that affect widget/editor key handling and Unicode correctness.

**Risks**
- Private header dependency (`qinputcontrol_p.h`) is unstable across internal refactors.
- Behavior encoded for bidi/control characters may have security/usability implications if expectations change.
- Uses `Qt::Key_unknown`; if input handling starts depending more on key codes than text payload, test intent may drift.

**Study notes**
- This is a specification-by-examples test: the `newRow` matrix is effectively the acceptance policy.
- The surrogate cases are especially valuable for guarding Unicode correctness regressions.
- The explicit TextEdit vs LineEdit tab behavior is a key integration contract for editor UX.

