# Research: sources/desktop/qtbase/tests/manual/qtabletevent/event_compression/event_compression.pro

Source group: `group-017261-6c62b3ed974d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/qtabletevent/event_compression/CMakeLists.txt`
- **Purpose**: Defines a Qt manual test binary `event_compression`.
- **Important symbols/configuration**:
  - `qt_internal_add_manual_test(event_compression ...)`
  - Sources: `main.cpp`, `mousestatwidget.cpp/.h`
  - Linked modules: `Qt::Gui`, `Qt::Test`, `Qt::Widgets`
- **Dependencies**: Internal Qt CMake test infrastructure + Widgets/GUI/Test libraries.
- **Integration role**: Primary modern build entry for this manual test in `qtbase/tests/manual/qtabletevent`.
- **Risks**:
  - Manual test only; not executed in normal automated CI paths.
  - Behavior depends on runtime input hardware/event rate, so outcomes are observational.
- **Study notes**: Confirms this test intentionally needs `Qt::Test` at runtime for artificial delay (`qSleep` in implementation).

### `sources/desktop/qtbase/tests/manual/qtabletevent/event_compression/event_compression.pro`
- **Purpose**: qmake project file for the same manual test.
- **Important symbols/configuration**:
  - `QT += widgets testlib`
  - `SOURCES += main.cpp mousestatwidget.cpp`
  - `HEADERS += mousestatwidget.h`
- **Dependencies**: qmake toolchain; Qt Widgets + TestLib.
- **Integration role**: Legacy/alternate build path parallel to CMake.
- **Risks**:
  - Potential drift vs `CMakeLists.txt` if one file is updated without the other.
- **Study notes**: No explicit `gui` module line; in qmake, `widgets` implies GUI stack transitively.

### `sources/desktop/qtbase/tests/manual/qtabletevent/event_compression/main.cpp`
- **Purpose**: Launches a small UI to compare tablet-event handling modes side by side.
- **Important symbols/configuration**:
  - Creates `QApplication`
  - Creates top-level `QWidget` + `QVBoxLayout`
  - Adds two `MouseStatWidget` instances:
    - `MouseStatWidget(true)` (accept tablet events)
    - `MouseStatWidget(false)` (ignore tablet events)
- **Dependencies**: `MouseStatWidget`, `QApplication`, basic Widgets layout classes.
- **Integration role**: Test harness/composition root; presents the A/B comparison in one window.
- **Risks**:
  - No command-line/config toggles; behavior is hardcoded to two fixed cases.
- **Study notes**: Minimal driver; all event logic is delegated to `MouseStatWidget`.

### `sources/desktop/qtbase/tests/manual/qtabletevent/event_compression/mousestatwidget.cpp`
- **Purpose**: Implements per-second counting/visualization of tablet vs mouse move events under load.
- **Important symbols/configuration**:
  - Constructor starts a 1s timer via `startTimer(1000)`.
  - `tabletEvent(QTabletEvent *event)`:
    - increments tablet counter
    - accepts or ignores based on `acceptTabletEvent`
    - calls `QTest::qSleep(15)` to slow event loop intentionally
  - `mouseMoveEvent(QMouseEvent *)`: increments mouse counter.
  - `timerEvent(...)`: snapshots counters for display, resets live counters, calls `update()`.
  - `paintEvent(...)`: draws border + centered text with last-second counts.
- **Dependencies**: `QTabletEvent`, `QPainter`, `QTextOption`, `QTest`.
- **Integration role**: Core measurement component used twice by `main.cpp` for behavior comparison.
- **Risks**:
  - `qSleep(15)` inside event handler blocks UI thread; intentional but distorts normal responsiveness.
  - Counter updates assume single-threaded GUI event handling (valid in Qt Widgets main thread).
  - Results are indicative, not strict benchmarks.
- **Study notes**: The deliberate sleep is key to testing compression/coalescing effects when input rate exceeds handling capacity.

### `sources/desktop/qtbase/tests/manual/qtabletevent/event_compression/mousestatwidget.h`
- **Purpose**: Declares `MouseStatWidget`, a `QWidget` subclass for event-count telemetry.
- **Important symbols/configuration**:
  - Constructor flag: `MouseStatWidget(bool acceptTabletEvent = true)`
  - Overridden handlers: `tabletEvent`, `mouseMoveEvent`, `timerEvent`, `paintEvent`
  - State:
    - immutable mode flag `acceptTabletEvent`
    - live counters and “to paint” snapshot counters for mouse/tablet events
- **Dependencies**: Forward declarations of Qt event types; includes `QWidget`.
- **Integration role**: Public interface used by `main.cpp`; encapsulates all event/statistics behavior.
- **Risks**:
  - No `Q_OBJECT` macro (fine here since no signals/slots/properties are used).
- **Study notes**: Class design is intentionally minimal and stateful, tuned for manual visual diagnostics rather than reusable widget API.

