# Research: sources/desktop/qtbase/tests/auto/corelib/animation/qsequentialanimationgroup/tst_qsequentialanimationgroup.cpp

Source group: `group-015066-ee30e14196fa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/animation/qsequentialanimationgroup/BLACKLIST`

**Purpose**
- Declares platform-specific expected failures/skips for this test target.

**Important entries**
- `[finishWithUncontrolledAnimation]` -> `macos`
- `[groupWithZeroDurationAnimations]` -> `macos`

**Integration role**
- Test infrastructure uses this to suppress known unstable/failing cases on macOS while keeping them active elsewhere.

**Risks**
- Can hide regressions if macOS behavior improves but blacklist is not revisited.
- May indicate timing/event-loop differences on macOS for uncontrolled or zero-duration animation transitions.

**Study notes**
- Treat these as flaky/known-issue markers; correlate with timing-sensitive tests in `tst_qsequentialanimationgroup.cpp`.

---

## `sources/desktop/qtbase/tests/auto/corelib/animation/qsequentialanimationgroup/CMakeLists.txt`

**Purpose**
- Defines build rules for `tst_qsequentialanimationgroup` autotest.

**Important symbols/configuration**
- Conditional standalone setup:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test target:
  - `qt_internal_add_test(tst_qsequentialanimationgroup ...)`
  - Source: `tst_qsequentialanimationgroup.cpp`
  - Link dependency: `Qt::TestPrivate`

**Dependencies**
- Qt test infrastructure (`Qt6BuildInternals`, `Qt::TestPrivate`).

**Integration role**
- Makes the same test runnable both in-tree and standalone-like contexts.

**Risks**
- Uses Qt internal test APIs (`Qt::TestPrivate`), so tighter coupling to Qt internals and possible churn with internal refactors.

**Study notes**
- Minimal build file; most behavioral coverage lives entirely in the C++ test source.

---

## `sources/desktop/qtbase/tests/auto/corelib/animation/qsequentialanimationgroup/tst_qsequentialanimationgroup.cpp`

**Purpose**
- Comprehensive behavioral regression test suite for `QSequentialAnimationGroup`, including nested groups, seeking, pause/resume, zero-duration members, uncontrolled/infinite animations, ownership changes, bindings, and overflow safety.

**Important symbols/configuration**
- Test class: `tst_QSequentialAnimationGroup` with many focused slots.
- Helper types:
  - `AnimationObject`: QObject with `value` property.
  - `TestAnimation`: lightweight `QVariantAnimation` subclass.
  - `DummyPropertyAnimation`: fixed-property animation (`duration` default 250 from `QPropertyAnimation` unless overridden).
  - `UncontrolledAnimation`: reports `duration() == -1`, manually stops when internal elapsed reaches base duration; simulates non-time-driven behavior.
- Utility:
  - `compareStates(QSignalSpy, expected)` for ordered state-transition assertions.
  - `QEXPECT_FAIL` in `seekingBackwards()` documents known rewind semantics gap for nested groups.
- Overflow guard test:
  - `noIntegerOverflow()` validates saturation at `INT_MAX` for duration/time arithmetic.

**Dependencies**
- Qt Core animation stack: `QAbstractAnimation`, `QAnimationGroup`, `QSequentialAnimationGroup`, `QParallelAnimationGroup`, `QPropertyAnimation`, `QVariantAnimation`.
- Qt test stack: `QTest`, `QSignalSpy`, `QTRY_*`, `QTestPrivate::testReadOnlyPropertyBasics`.
- Property/binding APIs: `QProperty`, `bindableCurrentAnimation()`.

**Integration role**
- Acts as executable spec for sequential animation semantics:
  - Time mapping from group timeline to child timelines.
  - State propagation rules between group/children under direct child state changes.
  - Dynamic structure mutations (`add/remove/insert/clear/delete while running`).
  - Signal emission ordering and current-animation tracking.
  - Read-only bindable property behavior.
  - Integer-overflow hardening for large durations.

**Risks / fragile areas**
- Heavy reliance on wall-clock waits (`QTest::qWait`) can be scheduler/load sensitive; some checks already account for heavy load.
- macOS-specific blacklist suggests platform-timing/event-loop differences in uncontrolled/zero-duration paths.
- One behavior is explicitly accepted as imperfect (`QEXPECT_FAIL` for rewind in nested groups), so this area may still contain semantic debt.
- Very broad file: maintenance cost is high; failures can be hard to localize without careful per-test isolation.

**Study notes**
- High-value tests to understand core semantics:
  - `setCurrentTime*`, `seekingForwards`, `seekingBackwards` for timeline mapping.
  - `pauseAndResume`, `looping`, `restart` for transition/event ordering.
  - `groupWithZeroDurationAnimations`, `zeroDurationAnimation`, `currentAnimationWithZeroDuration` for edge timing.
  - `stopUncontrolledAnimations`, `finishWithUncontrolledAnimation` for `duration == -1` handling.
  - `noIntegerOverflow` for correctness under extreme durations.
- The file doubles as behavior documentation for precedence rules:
  - Group start can override/restart child state.
  - Childs started independently can remain independent when group is stopped.
  - `currentAnimation` is read-only, but bindable observation is supported.

