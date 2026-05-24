# Research: sources/desktop/qtbase/tests/auto/other/gestures/tst_gestures.cpp

Source group: `group-016427-4710aff3c32f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/other/gestures/BLACKLIST`

- **Purpose**: Marks known failing/unstable test cases for specific CI environment.
- **Entries**:
  - `panelPropagation` blocked on `ubuntu-22.04 ci`
  - `panelStacksBehindParent` blocked on `ubuntu-22.04 ci`
- **Integration role**: Prevents expected platform-specific failures from breaking CI signal while issues remain unresolved.
- **Risk**: Can hide regressions if blacklist is left in place too long; these two tests are specifically sensitive in Linux CI stacks (windowing/compositor differences likely involved).
- **Study notes**: Track when these entries were added and tie them to bug reports before removing.

## FILE: `sources/desktop/qtbase/tests/auto/other/gestures/CMakeLists.txt`

- **Purpose**: Defines `tst_gestures` auto-test target in Qt’s CMake test system.
- **Important configuration**:
  - Standalone mode bootstrap when not building inside full Qt (`find_package(Qt6BuildInternals ... STANDALONE_TEST)`).
  - `qt_internal_add_test(tst_gestures ...)` with source `tst_gestures.cpp`.
  - Links `Qt::Gui` and `Qt::Widgets`.
- **Dependencies**: Qt test infrastructure + Widgets/Gui modules.
- **Integration role**: Ensures the gesture test suite builds both in-tree and standalone CI/dev workflows.
- **Risk**: Minimal; mostly wiring. Failures here usually indicate build-system drift.

## FILE: `sources/desktop/qtbase/tests/auto/other/gestures/tst_gestures.cpp`

- **Purpose**: Large regression/behavior suite for Qt gesture dispatch, arbitration, propagation, cancellation, and object-lifetime safety across `QWidget` and `QGraphicsView/Scene/Item`.
- **Core symbols and mechanics**:
  - `CustomGesture`, `CustomEvent`, `CustomGestureRecognizer`, `CustomContinuousGestureRecognizer`: synthetic gesture pipeline controlled by serial thresholds (`Maybe=1`, `Started=3`, `Finished=6`).
  - `GestureWidget` / `GestureItem`: instrumented receivers tracking `Gesture` and `GestureOverride` event counts and per-state lists.
  - `sendCustomGesture(...)`: drives deterministic gesture sequences by incrementing serial values.
  - `mapToGlobal(...)`: hotspot mapping helper for graphics-scene targeting.
  - Fixture lifecycle: registers recognizer in `init()`, unregisters in `cleanup()`.
- **Important configuration/flags tested**:
  - `Qt::DontStartGestureOnChildren`
  - `Qt::ReceivePartialGestures`
  - `Qt::IgnoredGesturesPropagateToParent`
  - Panel flags/modality (`ItemIsPanel`, `ItemStacksBehindParent`, `PanelModal`, `SceneModal`)
  - Recognizer result hints like `ConsumeEventHint`
- **Dependencies**:
  - Qt Test (`QTest`, `QTRY_COMPARE`, touch/mouse helpers)
  - Qt event/gesture stack (`QGestureManager` behavior indirectly)
  - Widgets + Graphics View framework
  - Platform branches (`Q_OS_LINUX`, `Q_OS_MACOS`)
- **Integration role**:
  - Guards gesture semantics across dispatch layers (widget tree, graphics item tree, z-order, hotspot-based targeting).
  - Covers cancellation policy interactions (`CancelAllInContext`), recognizer cleanup/unregistration behavior, and crash regressions (deleting gesture targets mid-delivery).
  - Serves as regression anchor for historical bugs (e.g., `bug_13501_gesture_not_accepted`, pan recognizer cleanup scenario).
- **Notable risks/gaps**:
  - Platform/timing sensitivity: many `QTRY_*`, exposure waits, and explicit waits (`qWait(400)` on macOS path).
  - Linux/X11-specific assumptions (`X11BypassWindowManagerHint`, `topLevelAt` check on `xcb`).
  - Global/static mutable state (`CustomEvent::EventType`, `CustomGestureRecognizer::ConsumeEvents`, recognizer registration churn) can create order-dependent fragility.
  - Two slots are effectively placeholders (`unregisterRecognizer()`, `deleteGestureTargetWidget()`), indicating unimplemented scenarios.
  - Blacklisted panel tests suggest unresolved environment-specific instability.
- **Study notes**:
  - Understand delivery selection priority: **hotspot target** can override event sender object in graphics scene.
  - Track distinction between `GestureOverride` acceptance and later `Gesture` propagation/ignore behavior.
  - Follow serial-threshold math to predict expected started/updated/finished counts.
  - Pay special attention to tests that delete receivers during signals; these encode lifetime-safety contracts in gesture manager behavior.

