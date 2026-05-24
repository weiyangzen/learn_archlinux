# Research: sources/desktop/qtbase/tests/manual/qtouchevent/touchwidget.cpp

Source group: `group-017268-b719e1f6e019`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qtouchevent/CMakeLists.txt`
- **Purpose**: Defines the manual test binary `qtouchevent` in Qt’s CMake build.
- **Important symbols/config**:
  - `qt_internal_add_manual_test(qtouchevent ...)`
  - Sources: `form.ui`, `main.cpp`, `touchwidget.cpp/.h`
  - Linked modules: `Qt::Gui`, `Qt::Test`, `Qt::Widgets`
  - `ENABLE_AUTOGEN_TOOLS uic` enables UI header generation from `form.ui`.
- **Dependencies**: Qt Widgets/Test/Gui; `uic` codegen path (`ui_form.h`) used by `main.cpp`.
- **Integration role**: Build-system entry for running this manual touch behavior validation app.
- **Risks**: If `uic` autogen is misconfigured, `ui_form.h` include in `main.cpp` breaks.
- **Study notes**: Compare with `.pro` file to understand dual build-system support (CMake + qmake).

### `sources/desktop/qtbase/tests/manual/qtouchevent/form.ui`
- **Purpose**: Declares the manual test UI layout and visual zones for touch routing scenarios.
- **Important symbols/config**:
  - Top labels: `testNameLabel`, `testDescriptionLabel` (runtime instructions per test case).
  - Custom widget registration:
    - `<class>TouchWidget</class>`, header `touchwidget.h`, container-enabled.
  - Four target widgets: `greenWidget`, `blueWidget`, `redWidget`, `greyWidget`.
  - Nested layout: blue inside green; grey inside red, enabling parent/child propagation tests.
  - `native="true"` and explicit palettes/`autoFillBackground` make zones visually distinct.
- **Dependencies**: Requires `TouchWidget` class available at compile/runtime via `uic`-generated code.
- **Integration role**: Provides geometry relationships critical to tests like “child vs parent/sibling/cousin” touch dispatch.
- **Risks**:
  - Heavy palette hardcoding can vary by platform style/compositor behavior.
  - Any layout change can invalidate assumptions in manual instructions/assertions.
- **Study notes**: Treat widget hierarchy as part of test logic, not just presentation.

### `sources/desktop/qtbase/tests/manual/qtouchevent/main.cpp`
- **Purpose**: Implements a `QTest`-based **manual** multitouch test suite that drives the UI and verifies event outcomes after user interaction.
- **Important symbols/config**:
  - `MultitouchTestWidget : QWidget, Ui::Form` composes generated UI, delays app quit in `closeEvent`.
  - Test class `tst_ManualMultitouch` with 9 scenario slots:
    - mouse emulation when touch ignored
    - single-touch handling
    - multi-touch handling
    - propagation/acceptance behavior across parent/child/sibling/cousin structures
  - Uses per-widget flags (`acceptTouch*`, `closeWindowOnTouchEnd`, etc.) and `QVERIFY` checks against `TouchWidget` state.
  - `QTEST_MAIN(tst_ManualMultitouch)` entry point.
- **Dependencies**: `ui_form.h`, `touchwidget.h`, QApplication event loop, Qt Test macros.
- **Integration role**: Scenario orchestrator; translates policy flags + manual gestures into pass/fail assertions.
- **Risks**:
  - Non-deterministic/manual: relies on human timing and correct gesture placement.
  - Commented-out checks (`TouchUpdate`, mouse move) indicate known variability.
  - One suspicious assertion typo likely present: checks `blueWidget->seenMouseRelease` in a grey/red test branch.
- **Study notes**: Read alongside `TouchWidget::event()`; test meaning is driven by that state machine.

### `sources/desktop/qtbase/tests/manual/qtouchevent/qtouchevent.pro`
- **Purpose**: Legacy qmake project definition for the same manual test.
- **Important symbols/config**:
  - `QT += testlib widgets`
  - `SOURCES = main.cpp touchwidget.cpp`
  - `FORMS += form.ui`
  - `HEADERS += touchwidget.h`
- **Dependencies**: qmake toolchain + same Qt modules.
- **Integration role**: Alternate build path where CMake is not used.
- **Risks**: Drift risk vs `CMakeLists.txt` if one file is updated without the other.
- **Study notes**: Useful for understanding historical/test portability across build systems.

### `sources/desktop/qtbase/tests/manual/qtouchevent/touchwidget.cpp`
- **Purpose**: Implements event-capturing logic and mutable test flags for touch/mouse behavior assertions.
- **Important symbols/config**:
  - `reset()` initializes all accept/seen/close flags and `touchPointCount`.
  - `event(QEvent*)` handles:
    - `TouchBegin/Update/End`: ordering sanity warnings, seen-state updates, `touchPointCount` max tracking, optional accept/close behavior.
    - Mouse press/move/release: seen flags, optional accept/close behavior.
  - Falls back to `QWidget::event(event)` when not consumed.
- **Dependencies**: Qt event system, `QTouchEvent`, `qWarning`, window closing via `window()->close()`.
- **Integration role**: Core instrumentation backend used by `main.cpp` assertions.
- **Risks**:
  - Uses `static_cast<QTouchEvent*>` based on event type assumption; safe if Qt contract holds.
  - Closing window from event handler tightly couples test completion to event delivery.
  - Mutable public flags make setup simple but fragile if reused concurrently.
- **Study notes**: This is effectively a small event-state machine; warnings encode expected ordering invariants.

### `sources/desktop/qtbase/tests/manual/qtouchevent/touchwidget.h`
- **Purpose**: Declares `TouchWidget`, a test helper widget exposing event policy and observed state.
- **Important symbols/config**:
  - Public booleans for acceptance (`acceptTouch*`, `acceptMouse*`), observations (`seen*`), and auto-close controls.
  - `touchPointCount` stores max simultaneous points seen.
  - Inline constructor calls `reset()`.
  - Overrides `event(QEvent*)`.
- **Dependencies**: Inherits `QWidget`; consumed by `form.ui` custom widget mapping and `main.cpp`.
- **Integration role**: Shared contract between UI instantiation and test logic.
- **Risks**:
  - Public mutable state favors test convenience over encapsulation/safety.
  - No `override` keyword on `event`, so signature drift would be harder to catch at compile time.
- **Study notes**: Header is intentionally minimal; semantics are defined almost entirely by `touchwidget.cpp`.

