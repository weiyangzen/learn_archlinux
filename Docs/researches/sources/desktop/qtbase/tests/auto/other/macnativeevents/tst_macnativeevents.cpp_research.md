# Research: sources/desktop/qtbase/tests/auto/other/macnativeevents/tst_macnativeevents.cpp

Source group: `group-016430-fc327ad77aa9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/other/macnativeevents/BLACKLIST`

- **Purpose**: Declares known-failing or unstable test cases for the `tst_macnativeevents` suite on macOS environments.
- **Important symbols/config**:
  - Section headers like `[testDragWindow]` map to Qt test function names.
  - Platform selectors: `osx`, `macos ci`.
  - Issue references: `QTBUG-22775`, `QTBUG-62042`, `QTQAINFRA-1292`.
- **Dependencies**: Qt test blacklist mechanism (parsed by test infrastructure).
- **Integration role**: Gates CI signal quality by suppressing known failures in specific environments.
- **Risks**:
  - Long-lived blacklist entries can hide regressions/fixes.
  - `osx` vs `macos ci` split may create environment-specific blind spots.
- **Study notes**:
  - Key-related tests are explicitly tied to synchronous expose-event migration uncertainty.
  - Some failures are infra-driven rather than product logic (`QTQAINFRA-*`).

## `sources/desktop/qtbase/tests/auto/other/macnativeevents/CMakeLists.txt`

- **Purpose**: Build definition for the mac native events auto-test.
- **Important symbols/config**:
  - Early return on non-Apple: `if(NOT APPLE) return()`.
  - Test target: `qt_internal_add_test(tst_macnativeevents ...)`.
  - Sources include event model, playback, expected-event matcher, mac backend, and test cases.
  - Links `Qt::Gui`, `Qt::Widgets`, `${FWAppKit}`.
- **Dependencies**: Qt internal test CMake APIs, AppKit framework, GUI stack.
- **Integration role**: Ensures this test compiles/runs only where mac-native event APIs exist.
- **Risks**:
  - Apple-only compile guard prevents cross-platform drift detection.
  - Hidden dependency on internal Qt build context (`Qt6BuildInternals`).

## `sources/desktop/qtbase/tests/auto/other/macnativeevents/expectedeventlist.cpp`

- **Purpose**: Event-filter-based oracle that validates runtime Qt events against a queued expected sequence.
- **Important symbols/config**:
  - `ExpectedEventList::append`, `waitForAllEvents`, `eventFilter`.
  - Timeout logic via `QBasicTimer` and dispatcher interrupt.
  - `NATIVEDEBUG` controls strict failure vs diagnostic-only logging.
  - Specialized comparators: `compareMouseEvents`, `compareKeyEvents`.
- **Dependencies**: `QCoreApplication`, `QAbstractEventDispatcher`, `QTest`, Qt event classes.
- **Integration role**: Core assertion engine used by `tst_macnativeevents` to verify event translation fidelity.
- **Risks**:
  - Uses raw `QEvent*` ownership; correctness depends on consistent allocation patterns.
  - Filters only specific event types deeply; others mostly type-match only.
  - Busy waiting around event loop timing can be flaky in CI.
- **Study notes**:
  - Matching is sequence-sensitive; extra/missing events can stall until timeout.
  - In debug mode, failures are logged but may not hard-fail immediately.

## `sources/desktop/qtbase/tests/auto/other/macnativeevents/expectedeventlist.h`

- **Purpose**: Declares expected-event queue/filter helper used by tests.
- **Important symbols/config**:
  - State: `QList<QEvent*> eventList`, `QBasicTimer timer`, `eventCount`, `debug`.
  - Public API: `append`, `waitForAllEvents`, overridden `eventFilter`.
- **Dependencies**: Qt core/object/event headers; QWidget include is present though logic is QObject-based.
- **Integration role**: Interface boundary for test code constructing expected event streams.
- **Risks**:
  - Manual lifetime management of polymorphic `QEvent*`.
  - Header guard name `EVENTFILTER` is generic and collision-prone.
- **Study notes**:
  - Timeout-per-event default (`2000ms`) encodes assumptions about mac event delivery latency.

## `sources/desktop/qtbase/tests/auto/other/macnativeevents/nativeeventlist.cpp`

- **Purpose**: Schedules and replays synthetic native events into the system under test.
- **Important symbols/config**:
  - `eventList` stores `(delayMs, QNativeEvent*)`.
  - `playbackMultiplier` tunable via `NATIVEDEBUGSPEED`.
  - Control flow: `play` → `waitNextEvent` → `sendNextEvent` (singleShot chain).
  - Modes: `ReturnImmediately` / `WaitUntilFinished`.
- **Dependencies**: `QNativeInput::sendNativeEvent`, Qt event loop/dispatcher/timer.
- **Integration role**: Input injector paired with `ExpectedEventList` for end-to-end native→Qt event path validation.
- **Risks**:
  - Destructor removes while iterating by index (`takeAt(i)`), which can skip elements and leak memory.
  - Timing-based playback may be nondeterministic under load.
- **Study notes**:
  - Supports inserting pure waits by appending `nullptr` events with delay.

## `sources/desktop/qtbase/tests/auto/other/macnativeevents/nativeeventlist.h`

- **Purpose**: Declares native event playback queue/executor.
- **Important symbols/config**:
  - `enum Playback { ReturnImmediately, WaitUntilFinished }`.
  - `append` overloads allow default/custom delay.
  - `done()` signal for completion.
- **Dependencies**: QtCore QObject/signal-slot, `qnativeevents.h` event types.
- **Integration role**: Public control surface used directly by each test case.
- **Risks**:
  - Raw pointer storage requires strict ownership discipline.
  - Mutable playback speed impacts expected timing assumptions.
- **Study notes**:
  - Default inter-event delay is `20ms`; many tests rely on this implicit cadence.

## `sources/desktop/qtbase/tests/auto/other/macnativeevents/qnativeevents.cpp`

- **Purpose**: Implements cross-platform-native event model plumbing, dispatch, serialization, and debug formatting.
- **Important symbols/config**:
  - `QNativeInput::nativeEvent` dispatches by `event->id()`.
  - `QNativeInput::sendNativeEvent` routes to OS-specific senders.
  - Event type constructors for mouse/key/modifier classes.
  - `QTextStream <<` / `>>` overloads for event serialization.
- **Dependencies**: OS-specific implementations declared in `QNativeInput` (fulfilled by `qnativeevents_mac.cpp` here), QtCore/QtGui types.
- **Integration role**: Shared abstraction between test logic and platform backend.
- **Risks**:
  - Stream extraction reads only one token of “human readable” tail; formatting assumptions are brittle.
  - `character[0]` access in key parsing assumes non-empty token.
  - Event ID system is manual/int-based (no type safety).
- **Study notes**:
  - `QNativeMouseDragEvent` inherits button event with `clickCount` set truthy (`true`), relying on int/bool conversion.

## `sources/desktop/qtbase/tests/auto/other/macnativeevents/qnativeevents.h`

- **Purpose**: Defines native event class hierarchy and `QNativeInput` interface for receiving/sending native input.
- **Important symbols/config**:
  - Event IDs: base `1`, then `2/4/8/16/32/64/128`.
  - `Qt::Native::Status { Success, Failure }`.
  - Callback virtuals: mouse/key/modifier press/release/move/drag/wheel.
  - Platform hooks: `sendNative*`, `subscribeForNativeEvents`, `unsubscribeForNativeEvents`.
- **Dependencies**: QtCore primitives, OS-specific implementation unit(s).
- **Integration role**: Contract file connecting test scenarios, playback engine, and mac backend.
- **Risks**:
  - Static keycode mappings (`QNativeKeyEvent::Key_*`) are platform-dependent and only partially enumerated.
  - No ownership semantics for callback event pointers are documented.
- **Study notes**:
  - Designed as platform-independent facade, but semantics (e.g., modifiers) still reflect mac behavior in this suite.

## `sources/desktop/qtbase/tests/auto/other/macnativeevents/qnativeevents_mac.cpp`

- **Purpose**: macOS Quartz implementation for native-event capture and injection.
- **Important symbols/config**:
  - Quartz conversion helpers: modifier flags, mouse position, unicode char extraction.
  - Event tap callback: `EventHandler_Quartz(...)` translates `CGEventType` into `QNative*Event`.
  - Injection functions: `sendNative*Event_Quartz` use `CGEventCreate*` + `CGEventPost`.
  - Key mappings defined at bottom (`Key_A=0`, etc.).
- **Dependencies**: CoreGraphics APIs (`CGEvent*`, event taps, run loop), Qt core utilities.
- **Integration role**: Concrete backend used by `QNativeInput` on Apple builds.
- **Risks**:
  - `insertEventHandler_Quartz` warns about root requirement for key listening; permissions can break tests.
  - `removeEventHandler_Quartz` is stubbed (`ToDo`) and does not tear down tap resources.
  - Event-tap creation success is not validated before run-loop wiring.
- **Study notes**:
  - Distinguishes press/release by `clickCount` convention for button events.
  - Modifier mapping relies on Command↔Meta and Control behavior expected by Qt/mac integration.

## `sources/desktop/qtbase/tests/auto/other/macnativeevents/tst_macnativeevents.cpp`

- **Purpose**: End-to-end auto-test suite validating native mac input translation into Qt widget events.
- **Important symbols/config**:
  - Test class `tst_MacNativeEvents` with mouse, drag, window-frame, key, and modifier scenarios.
  - Uses `NativeEventList` to inject and `ExpectedEventList` to assert.
  - Includes behavior checks for Command/Control swap and `Qt::AA_MacDontSwapCtrlAndMeta`.
  - Contains skipped/disabled tests (`QSKIP`, `#if 0`, commented blocks) documenting known constraints.
- **Dependencies**: Qt Widgets/App/Test, plus custom helper classes and mac backend.
- **Integration role**: Primary behavioral spec for this subsystem; blacklist references these slot names directly.
- **Risks**:
  - Timing and focus-sensitive tests are inherently flaky in CI/window-manager contexts.
  - Some tests are intentionally non-authoritative due to historical behavior lock-in.
  - Modal/dialog tests can contaminate later tests (explicitly noted).
- **Study notes**:
  - Non-client-area events (titlebar drag) are part of expected contract.
  - Modifier tests encode nuanced mac semantics and are key regression sentinels.

