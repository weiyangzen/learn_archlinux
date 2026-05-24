# Research: sources/desktop/qtbase/tests/auto/corelib/animation/qparallelanimationgroup/tst_qparallelanimationgroup.cpp

Source group: `group-015063-29d2599a5840`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/animation/qparallelanimationgroup/BLACKLIST`

**Purpose**
- Declares platform-specific test exclusion for this test suite.

**Important symbols/configuration**
- `[deleteChildrenWithRunningGroup]` section marks one test case by name.
- `macos` line disables that case on macOS.

**Dependencies**
- Consumed by Qt test infrastructure’s blacklist parser.

**Integration role**
- Prevents a known problematic/flaky/unsupported scenario from failing CI on macOS while keeping the rest of the suite active.

**Risks**
- Can mask real regressions on macOS in `deleteChildrenWithRunningGroup`.
- If behavior is fixed later, stale blacklist entry may reduce coverage unnecessarily.

**Study notes**
- Cross-check this entry against bug tracker/commit history when auditing platform parity.
- Treat blacklisted test behavior as a known gap in macOS confidence.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/animation/qparallelanimationgroup/CMakeLists.txt`

**Purpose**
- Defines build configuration for `tst_qparallelanimationgroup` auto test.

**Important symbols/configuration**
- Standalone-test bootstrap path:
  - `cmake_minimum_required(VERSION 3.16)`
  - `project(tst_qparallelanimationgroup LANGUAGES CXX)`
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`
- Test target:
  - `qt_internal_add_test(tst_qparallelanimationgroup SOURCES tst_qparallelanimationgroup.cpp)`

**Dependencies**
- Qt internal CMake API (`qt_internal_add_test`).
- `Qt6BuildInternals` for standalone execution context.

**Integration role**
- Hooks this unit test into QtBase test build/CI in both in-tree and standalone modes.

**Risks**
- Reliance on internal Qt build helpers; external consumers cannot reuse this directly.
- Misconfigured standalone flags could silently skip proper setup.

**Study notes**
- Minimal file by design; all behavioral signal is in test source.
- Good reference for Qt auto-test target wiring pattern.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/animation/qparallelanimationgroup/tst_qparallelanimationgroup.cpp`

**Purpose**
- Regression and behavior test suite for `QParallelAnimationGroup` state propagation, timing, looping, lifecycle, and child-group interactions.

**Important symbols/configuration**
- Test class: `tst_QParallelAnimationGroup` with focused slots:
  - lifecycle/state: `construction`, `stateChanged`, `clearGroup`, `pauseResume`
  - timing semantics: `setCurrentTime`, `loopCount_data`, `loopCount`
  - child/group precedence: `updateChildrenWithRunningGroup`, `startChildrenWithStoppedGroup`, `stopGroupWithRunningChild`, `startGroupWithRunningChild`
  - edge/regression: `zeroDurationAnimation`, `stopUncontrolledAnimations`, `deleteChildrenWithRunningGroup`, `crashWhenRemovingUncontrolledAnimation`, `autoAdd`
- Helper types:
  - `AnimationObject` (`Q_PROPERTY(int value ...)`) to drive `QPropertyAnimation`.
  - `TestAnimation`/`TestAnimation2` (`QVariantAnimation` subclasses) with controlled durations.
  - `UncontrolledAnimation` (`QPropertyAnimation` with `duration() == -1`, internal `QBasicTimer`) to model non-time-driven behavior.
  - `AnimState` + metatype declarations for data-driven loop tests.
- Macros/metatype:
  - `Q_DECLARE_METATYPE(QAbstractAnimation::State)`, `Q_DECLARE_METATYPE(AnimState)`.
  - `QTEST_MAIN(...)` test entrypoint.
- Platform-specific setup:
  - Darwin `initTestCase()` delay (`qWait(1000)`) to stabilize startup event queue.

**Dependencies**
- Qt Test: `QTest`, `QSignalSpy`, data-driven API.
- Qt Core animation stack: `QAbstractAnimation`, `QVariantAnimation`, `QPropertyAnimation`, `QParallelAnimationGroup`.
- Utility/core: `QBasicTimer`, `QPointer`, `qScopeGuard`, chrono literals.

**Integration role**
- Acts as contract tests for animation framework invariants:
  - Group time maps correctly to heterogeneous children (normal, looping, zero-duration, uncontrolled).
  - State transitions/signals remain consistent under direct child manipulation and direction changes.
  - Removing/running children doesn’t leave dangling internal references (explicit regression for QTBUG-8910).

**Risks**
- Timing-sensitive assertions (`qWait`, `qWaitFor`) can be flaky under slow/loaded CI or platform scheduler differences.
- Extensive state-count assertions via `QSignalSpy::size()` are strict; minor internal signal-order changes can break tests without behavioral regressions.
- Blacklisted macOS case indicates at least one unresolved platform reliability issue.

**Study notes**
- `loopCount_data()` is the densest spec: it effectively encodes expected parallel-group timeline semantics for forward/backward, rewind, finite/infinite loops.
- `duration() == -1` uncontrolled animation paths are high-value for understanding stop conditions of mixed controlled/uncontrolled children.
- `startGroupWithRunningChild` and `stopGroupWithRunningChild` clarify ownership precedence: group start can restart children; group stop does not forcibly stop independently started children.

