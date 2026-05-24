# Research: sources/desktop/qtbase/tests/auto/corelib/animation/qanimationgroup/tst_qanimationgroup.cpp

Source group: `group-015062-c38e72eeeabb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/animation/qanimationgroup/CMakeLists.txt`

- **Purpose:** Declares and wires the `tst_qanimationgroup` autotest target in Qt’s internal test build system.
- **Important configuration:**
  - Conditional standalone bootstrap:
    - If not building inside full Qt (`NOT QT_BUILDING_QT`) and not in standalone-tests mode, it sets `cmake_minimum_required(3.16)`, defines `project(...)`, and loads `Qt6BuildInternals` with `STANDALONE_TEST`.
  - `qt_internal_add_test(tst_qanimationgroup SOURCES tst_qanimationgroup.cpp)` registers the test executable with Qt’s test macros.
- **Dependencies:** CMake, Qt build internals package (`Qt6BuildInternals`), and Qt test infrastructure macros.
- **Integration role:** Acts as the build entrypoint so CI/local Qt test runners can compile and execute the `qanimationgroup` behavior tests.
- **Risks/notes:**
  - Relies on internal Qt CMake API (`qt_internal_add_test`), so portability outside Qt’s build ecosystem is limited.
  - Standalone path depends on availability/version compatibility of `Qt6BuildInternals`.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/animation/qanimationgroup/tst_qanimationgroup.cpp`

- **Purpose:** Verifies correctness and edge-case behavior of Qt animation groups (`QSequentialAnimationGroup`, `QParallelAnimationGroup`, `QAnimationGroup`) including state transitions, time propagation, parenting semantics, child reordering, nested construction, and loop handling without explicit start values.
- **Important symbols/classes:**
  - `tst_QAnimationGroup`: test fixture with slots:
    - `construction`, `emptyGroup`, `setCurrentTime`, `setParentAutoAdd`, `beginNestedGroup`, `addChildTwice`, `loopWithoutStartValue`.
  - `AnimationObject`: QObject with animatable `Q_PROPERTY(int value ...)`.
  - `TestAnimation`: minimal `QVariantAnimation` subclass (mostly stubbed overrides; present as utility pattern, not central in assertions).
  - `UncontrolledAnimation`: `QPropertyAnimation` override with `duration() == -1` to model non-time-driven animation and custom stop timer.
- **Key behavioral coverage:**
  - Empty group `start()` transitions Running -> Stopped immediately; `pause()` on stopped emits warning and no state change.
  - `setCurrentTime()` on a complex mixed group checks precise `currentLoopTime/currentLoop` propagation across sequential/parallel children, including finite-loop and infinite-loop (`loopCount(-1)`) cases, and non-time-driven child with `totalDuration() == -1`.
  - Parenting auto-add: animation constructed with group as parent becomes group member.
  - Nested group creation by parent constructor path ensures each new subgroup auto-attaches and type alternation remains correct.
  - Re-adding same child to group moves it to end instead of duplicating.
  - Infinite looping sequential group without explicit start value preserves expected current value progression at loop boundary (`setCurrentTime(200)`).
- **Dependencies:**
  - Qt Test (`QTest`, `QTEST_MAIN`, `QSignalSpy`).
  - Qt Core animation classes (`QAbstractAnimation`, `QPropertyAnimation`, `QSequentialAnimationGroup`, `QParallelAnimationGroup`, `QPauseAnimation`, `QVariantAnimation`).
  - Meta-type registration for `QAbstractAnimation::State` used by `QSignalSpy` payload decoding.
  - C++ chrono literals (`500ms`) for timer-based stop in `UncontrolledAnimation`.
- **Integration role:** Regression/security net for core animation timing/state semantics in QtBase; protects API contracts that higher-level UI frameworks rely on.
- **Risks and edge concerns:**
  - Timing assumptions are boundary-sensitive (e.g., 250/251 ms transitions); implementation changes in loop boundary handling may break tests.
  - `UncontrolledAnimation` uses custom timer-stop behavior; tests assert semantics via `setCurrentTime` while stopped, so runtime scheduling variance is minimized but class behavior is still somewhat synthetic.
  - Warning string in `ignoreMessage` is exact-match; message text changes can cause false failures.
- **Study notes:**
  - This file is a strong reference for expected `setCurrentTime()` semantics across nested/mixed groups.
  - Useful for understanding how Qt handles `totalDuration == -1` children within aggregate groups and loop indexing at exact boundaries.


