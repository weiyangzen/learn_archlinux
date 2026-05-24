# Research: sources/desktop/qtbase/tests/auto/corelib/animation/qpropertyanimation/tst_qpropertyanimation.cpp

Source group: `group-015065-9b8d614c82f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/animation/qpropertyanimation/CMakeLists.txt`

- **Purpose:** Defines the `tst_qpropertyanimation` Qt autotest target and standalone-test bootstrap logic.
- **Important configuration/symbols:**
  - Conditional standalone setup: checks `QT_BUILD_STANDALONE_TESTS` and `QT_BUILDING_QT`.
  - `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)` for out-of-tree test builds.
  - `qt_internal_add_test(tst_qpropertyanimation ...)` registers the test executable.
  - Sources: `tst_qpropertyanimation.cpp`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::Widgets`, `Qt::TestPrivate`.
- **Dependencies:** Uses Qt internal test infrastructure and private modules (`CorePrivate`, `TestPrivate`), so this test is tightly coupled to Qt internals, not just public API.
- **Integration role:** Build-system entry point connecting this test file into QtBase’s corelib animation test suite.
- **Risks:**
  - Reliance on private Qt targets can break with internal refactors.
  - Repeated `LIBRARIES` key is legal in Qt/CMake macros but easy to misread/accidentally break during edits.
- **Study notes:** If porting outside Qt’s internal tree, first resolve `Qt6BuildInternals` and private target availability.

---

## FILE: `sources/desktop/qtbase/tests/auto/corelib/animation/qpropertyanimation/tst_qpropertyanimation.cpp`

- **Purpose:** Comprehensive behavioral regression test suite for `QPropertyAnimation`/`QVariantAnimation` state transitions, timing semantics, interpolation, deletion policy, looping, directionality, and integration with unified animation timing.
- **Important symbols/classes:**
  - `UncontrolledAnimation`: non-time-driven (`duration() == -1`) custom stop behavior.
  - `MyObject`, `AnimationObject`, `StartValueTester`, `MyErrorObject`, `MySyncObject`, `RecursiveObject`: test fixtures exposing animatable properties and edge-case assertions.
  - `DummyPropertyAnimation`: minimal configured animation fixture.
  - `TestAnimationDriver : QAnimationDriver`: installs into `QUnifiedTimer`, advances synthetic time, flushes posted/deferred-delete events.
  - `MyComposedAnimation`: reproduces deletion-during-update lifecycle hazard.
  - Custom interpolators: `numberInterpolator`, `xaxisQPointInterpolator`; registration via `qRegisterAnimationInterpolator<T>()`.
- **Key tested behaviors:**
  - Time/loop math (`setCurrentTime_data`, negative loop count, zero duration/zero loop count).
  - State machine + signal contracts (`stateChanged`, `finished`, `currentLoopChanged`, invalid operations warnings).
  - Object/animation lifetime semantics (`DeleteWhenStopped`, target deletion, destruction while running).
  - Implicit start value capture and forward/backward replay semantics.
  - Key-value updates and interpolation behavior including custom interpolator override/unregister.
  - Synchronization of concurrently running animations under unified timer.
  - Global speed scaling via `QUnifiedTimer::setSpeedModifier`.
  - Property binding/read-write basics for `propertyName` and `targetObject`.
- **Dependencies:**
  - Public Qt: `QTest`, `QSignalSpy`, `QPropertyAnimation`, `QVariantAnimation`, `QSequentialAnimationGroup`, `QWidget`, `QTimer`.
  - Private Qt: `qpropertytesthelper_p.h`, `qabstractanimation_p.h`, `QUnifiedTimer`/`QAnimationDriver` internals.
  - Event-loop behavior (`sendPostedEvents`, deferred delete handling) is essential to many assertions.
- **Integration role:** Acts as a core conformance/guardrail suite for animation engine changes in QtBase; catches regressions in timing driver logic, lifecycle handling, and property update semantics.
- **Risks:**
  - Fragile to private API changes and internal scheduling details.
  - Time-sensitive assertions may be flaky on slow/loaded environments despite synthetic driver.
  - Global mutable state (`QUnifiedTimer` speed modifier, interpolator registry) could leak across tests if cleanup fails.
  - Warning-message string matching can break on wording changes.
- **Study notes:**
  - Read alongside `QUnifiedTimer`/`QAnimationDriver` internals to understand queued-start double `sendPostedEvents()` rationale.
  - Pay attention to tests that model historical crash classes (`deletedInUpdateCurrentTime`, interruption/deletion races).
  - When extending tests, preserve cleanup guards (`qScopeGuard`, deferred-delete flushes) to avoid cross-test contamination.

