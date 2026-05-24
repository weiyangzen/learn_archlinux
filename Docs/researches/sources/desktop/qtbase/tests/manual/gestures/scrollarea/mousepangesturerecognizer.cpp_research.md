# Research: sources/desktop/qtbase/tests/manual/gestures/scrollarea/mousepangesturerecognizer.cpp

Source group: `group-017189-4ab208a5b095`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/manual/gestures/scrollarea/CMakeLists.txt`
- **Purpose:** Defines a Qt manual test binary named `scrollarea` for gesture behavior experimentation.
- **Important configuration/symbols:** `qt_internal_add_manual_test(scrollarea ...)`, `GUI`, `NO_PCH_SOURCES main.cpp` (explicitly keeps `main.cpp` out of PCH due to `#undef QT_NO_FOREACH`).
- **Dependencies:** Links `Qt::Gui` and `Qt::Widgets`; compiles `main.cpp` plus custom recognizer sources.
- **Integration role:** CMake-side build entry for Qt’s internal manual test suite; pairs with qmake `.pro` for dual build system support.
- **Risks/notes:** Manual test target (not automated), so behavior regressions may go unnoticed without human execution.

### `sources/desktop/qtbase/tests/manual/gestures/scrollarea/main.cpp`
- **Purpose:** Implements a manual UI harness to test pan gesture dispatch/ownership across nested `QScrollArea` and `QSlider` widgets.
- **Important symbols/configuration:**
  - `ScrollArea` subclass overrides `viewportEvent()` and handles `QEvent::Gesture` / `GestureOverride`.
  - `Slider` subclass handles `Qt::PanGesture` directly, with orientation-specific gating.
  - `outside` flag in both classes prevents continued local handling once gesture should bubble outward.
  - `viewport()->grabGesture(Qt::PanGesture, Qt::ReceivePartialGestures)` in scroll areas.
  - `QGestureRecognizer::registerRecognizer(new MousePanGestureRecognizer)` in `main()`.
  - Windows-only `foreach` block sets `Qt::WA_AcceptTouchEvents` to avoid touch-event loss via native intermediate widgets.
- **Dependencies:** `QApplication`, `QScrollArea`, `QScrollBar`, `QSlider`, layout/widgets classes, gesture classes (`QGestureEvent`, `QPanGesture`), and custom recognizer header.
- **Integration role:** Core behavior testbed driving recognizer output into realistic nested-widget interactions (root scroll area, child scroll area, sliders, many child controls).
- **Risks/notes:**
  - Uses `static_cast<QPanGesture*>` from `event->gesture(...)`; relies on type assumptions.
  - Thresholds (`10`, `40`) are hardcoded and may be device/input-style sensitive.
  - Manual acceptance/ignore choreography is subtle; small changes can alter parent/child gesture arbitration.
  - Legacy `Q_FOREACH` path (`#undef QT_NO_FOREACH`) indicates older compatibility code in a targeted platform workaround.

### `sources/desktop/qtbase/tests/manual/gestures/scrollarea/mousepangesturerecognizer.cpp`
- **Purpose:** Provides a custom `QGestureRecognizer` that converts mouse drags into `QPanGesture` to test pan flows without requiring touch hardware.
- **Important symbols/configuration:**
  - `create()` returns `new QPanGesture`.
  - `recognize()` tracks state with gesture properties: `ignoreMousePress`, `startPos`, `pressed`.
  - Event mapping:
    - `MouseButtonPress` -> `TriggerGesture | ConsumeEventHint`
    - `MouseMove` while pressed -> updates `offset/lastOffset`, triggers gesture
    - `MouseButtonRelease` while pressed -> `FinishGesture | ConsumeEventHint`
    - non-pressed `MouseMove` -> `CancelGesture`
  - Touch begin/end toggles `ignoreMousePress` to suppress synthetic mouse press after touch.
  - `reset()` clears offsets/acceleration and properties.
- **Dependencies:** `QEvent`, `QMouseEvent`, `QGesture`, `QPanGesture`, `QVariant` properties via `QObject`.
- **Integration role:** Input abstraction layer used by `main.cpp` to make gesture tests reproducible on desktop mouse input.
- **Risks/notes:**
  - Uses `static_cast<QMouseEvent*>` before event-type filtering; safe only because dereference occurs in mouse branches.
  - Property-string state keys are untyped and fragile to typos/refactors.
  - No velocity/acceleration modeling beyond zeroed reset; behavior differs from native touch recognizers.

### `sources/desktop/qtbase/tests/manual/gestures/scrollarea/mousepangesturerecognizer.h`
- **Purpose:** Declares `MousePanGestureRecognizer` interface.
- **Important symbols/configuration:** Inherits `QGestureRecognizer`; overrides `create`, `recognize`, `reset`.
- **Dependencies:** `#include <QGestureRecognizer>`.
- **Integration role:** Contract consumed by `main.cpp` registration and implemented in `.cpp`.
- **Risks/notes:** No `override` keywords (older style); signature drift risk if base API changes.

### `sources/desktop/qtbase/tests/manual/gestures/scrollarea/scrollarea.pro`
- **Purpose:** qmake build definition for the same manual test.
- **Important configuration/symbols:** `QT += widgets`; `SOURCES` and `HEADERS` include main and recognizer files.
- **Dependencies:** Qt Widgets module via qmake.
- **Integration role:** Legacy/parallel build-system support alongside CMake in Qt tree.
- **Risks/notes:** Dual build definitions (`CMakeLists.txt` + `.pro`) can drift if one side is edited without syncing.

