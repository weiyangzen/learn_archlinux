# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/mouse/CMakeLists.txt

Source group: `group-016531-b4f25968f6ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/mouse/CMakeLists.txt`

**Purpose**
- Defines the `mouse` selftest executable for Qt TestLib mouse-event behavior validation.

**Important symbols/configuration**
- `qt_internal_add_executable(mouse ...)`
  - `NO_INSTALL`: test binary is not installed.
  - `EXCEPTIONS`: enables exception support for this target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps artifact in test build dir.
  - `SOURCES`: `tst_mouse.cpp`.
  - `LIBRARIES`: `Qt::Gui`, `Qt::GuiPrivate`, `Qt::Test`, `Qt::TestPrivate`.
- `qt_internal_apply_testlib_coverage_options(mouse)`: applies internal coverage-related test options.

**Dependencies**
- Public and private Qt modules (`Gui`, `Test`, plus `GuiPrivate`, `TestPrivate`), signaling this test validates internal testlib state/behavior, not just public API.

**Integration role**
- Part of QtBase TestLib selftests; acts as a regression and behavior lock for synthetic mouse input APIs and event timing/state semantics.

**Risks**
- Private library linkage (`*Private`) can be brittle across internal refactors.
- Platform/window-system timing/event differences can affect determinism.

**Study notes**
- Build metadata is minimal; most behavioral intent is in `tst_mouse.cpp`.
- Coverage hook indicates this test participates in internal quality/coverage gates.

---

### FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/mouse/tst_mouse.cpp`

**Purpose**
- Validates QTest mouse input synthesis semantics:
  - timestamp progression across test functions/data rows,
  - internal pressed-button state tracking/reset,
  - double-click generation behavior and timing.

**Important symbols/configuration**
- `QTestPrivate::qtestMouseButtons` (extern from `qtestcase.cpp`): internal global mouse-button state under test.
- `MouseWindow : QWindow`: event-capturing helper with counters/state:
  - `pressCount`, `moveCount`, `doubleClickCount`,
  - `stateInMouseMove`,
  - `lastTimeStamp` updated from each `QMouseEvent::timestamp()`.
- `lastTimeStampInPreviousTestFunction` (static): carries timestamp across test invocations to assert inter-test delay behavior.
- Test slots:
  - `timestampBetweenTestFunction[_data]`
  - `stateHandlingPart1[_data]`, `stateHandlingPart2`
  - `deterministicEvents[_data]`
  - `doubleClick`

**Dependencies**
- Public Qt APIs: `QTest`, `QWindow`, `QCursor`.
- Private headers/APIs:
  - `QtTest/private/qtesthelpers_p.h` (`ensurePositionTopLeft`),
  - `QtGui/private/qguiapplication_p.h` (`QGuiApplicationPrivate::lastCursorPosition`).
- Runtime assumptions: active window required via `QTest::qWaitForWindowActive`.

**Integration role**
- Selftest for TestLib internals, ensuring:
  - state cleanup between datasets/test functions,
  - invalid press/release sequences do not corrupt internal state,
  - consistent virtual-time behavior in synthetic click/double-click helpers.
- Protects against regressions in `QTest::mousePress/mouseRelease/mouseMove/mouseClick/mouseDClick`.

**Risks / limitations**
- Several test paths are intentionally skipped (`QSKIP("Not implemented...")`), so coverage is partial for:
  - system-vs-qtestlib button-state reconciliation (`stateHandlingPart2` tail),
  - deterministic cursor-position reset test (`deterministicEvents` body).
- Uses timing thresholds (e.g., `>500 ms`, `+10`, `+4`) that may be sensitive if underlying virtual-time policy changes.
- Frameless-window workaround (`QTBUG-63542` comment) indicates known platform/windowing fragility.
- Private API reliance increases maintenance cost across Qt internals evolution.

**Study notes**
- `timestampBetweenTestFunction` encodes a key invariant: press/release APIs should introduce at least 500 ms between test cases; plain hover move should not.
- `stateHandlingPart1` deliberately exits with pressed buttons to verify next test starts clean; `stateHandlingPart2` first assertion confirms reset discipline.
- `doubleClick` is the most complete behavioral test, comparing helper APIs and default/custom delays to double-click detection outcomes.

