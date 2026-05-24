# Research: sources/desktop/qtbase/tests/auto/corelib/tools/qsharedpointer/tst_qsharedpointer.cpp

Source group: `group-016075-0d9dd92bc06e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/tools/qsharedpointer/.gitignore`
- **Purpose:** Ignores the generated `tst_qsharedpointer` test binary in this directory.
- **Important config:** Single ignore entry: `tst_qsharedpointer`.
- **Integration role:** Keeps local test builds from polluting git status.
- **Risks:** Name is qmake/legacy-style; if build output names or paths change (e.g., CMake multi-config), this may miss artifacts.
- **Study notes:** Minimal file; useful as a hint that this test historically produced a local executable with that name.

## `sources/desktop/qtbase/tests/auto/corelib/tools/qsharedpointer/CMakeLists.txt`
- **Purpose:** Declares the `tst_qsharedpointer` Qt autotest target.
- **Important symbols/configuration:** Conditional standalone setup (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`), `qt_internal_add_test(...)`, source list (`forwarddeclared.cpp`, `nontracked.cpp`, `wrapper.cpp`, `tst_qsharedpointer.cpp`), links `Qt::CorePrivate` and `Qt::TestPrivate`.
- **Dependencies:** Qt internal test infrastructure + private QtCore/QtTest APIs.
- **Integration role:** Defines which translation units are compiled; notably does **not** include `externaltests.cpp`.
- **Risks:** Use of private libs means sensitivity to internal API changes.
- **Study notes:** This test intentionally mixes TUs with different `QT_SHAREDPOINTER_TRACK_POINTERS` behavior via source partitioning.

## `sources/desktop/qtbase/tests/auto/corelib/tools/qsharedpointer/externaltests.cpp`
- **Purpose:** Implements `QTest::QExternalTest`, a helper to generate temporary Qt projects, run `qmake`, compile, link, and optionally run snippet code.
- **Important symbols/configuration:**  
  - Timeouts: `QMakeTimeout`, `CompileTimeout`, `RunTimeout`.  
  - Stage tracking via `QExternalTest::Stage` and `failedStage`.  
  - `makespec()` using `DEFAULT_MAKESPEC`.  
  - `QExternalProcess` (Unix) reopens `/dev/tty` for forwarded channels.  
  - Dynamic source/project generation (`project.cpp`, `user_code.cpp`, `project.pro`).  
  - Build tool probing order: `jom`, `nmake`, `mingw32-make`, `gmake`, `make`.  
  - Env knob: `QTEST_EXTERNAL_RUN` (`valgrind`/`debug`/default run target).
- **Dependencies:** `QProcess` (guarded by `QT_CONFIG(process)`), filesystem/temp APIs, `QLibraryInfo` for qmake path, platform-specific Unix syscalls.
- **Integration role:** Supports compile/link/run negative/positive external snippet tests; referenced by disabled test block in `tst_qsharedpointer.cpp`.
- **Risks:**  
  - qmake-centric and toolchain-heuristic behavior can be brittle on modern CMake-first setups.  
  - PATH fallback to `qmake` may vary by environment.  
  - Process timeout/termination logic may still leave flaky behavior in slow CI.
- **Study notes:** Valuable for legacy API-contract testing (especially “must fail to compile” cases), but appears currently dormant in this suite.

## `sources/desktop/qtbase/tests/auto/corelib/tools/qsharedpointer/externaltests.h`
- **Purpose:** Declares `QTest::QExternalTest` public interface.
- **Important symbols/configuration:**  
  - `Stage` enum (`FileStage` → `RunStage`).  
  - `QtModule` bitflags and `Q_DECLARE_FLAGS(QtModules, QtModule)`.  
  - `ApplicationType` enum (`AutoApplication`, `QCoreApplication`, etc.).  
  - Execution API: `tryCompile/tryLink/tryRun` and `*Fail` variants.  
  - Diagnostics API: `failedStage`, `exitCode`, stdout/stderr, `errorReport`.
- **Dependencies:** Qt container/value types (`QList<QByteArray>`, `QStringList`).
- **Integration role:** Abstraction boundary over the private implementation in `externaltests.cpp`.
- **Risks:** Module enum includes historically older modules (e.g., QtWebKit/Phonon), indicating compatibility baggage.
- **Study notes:** Good map of intended external-test capabilities even when currently unused.

## `sources/desktop/qtbase/tests/auto/corelib/tools/qsharedpointer/forwarddeclared.cpp`
- **Purpose:** Implements a forward-declared-type lifecycle test helper.
- **Important symbols/configuration:**  
  - Local `ForwardDeclared` definition with destructor incrementing `forwardDeclaredDestructorRunCount`.  
  - `forwardPointer()` allocates `QSharedPointer<ForwardDeclared>` on heap.
- **Dependencies:** `qsharedpointer.h`, corresponding header declarations.
- **Integration role:** Enables dropping the last shared reference in a different TU (`tst_qsharedpointer::dropLastReferenceOfForwardDeclared`).
- **Risks:** Global counter-based checks are simple but assume serial test execution.
- **Study notes:** Confirms correct destruction behavior with incomplete types across translation units.

## `sources/desktop/qtbase/tests/auto/corelib/tools/qsharedpointer/forwarddeclared.h`
- **Purpose:** Declares forward-declared test interface without requiring full type definition.
- **Important symbols/configuration:**  
  - `class ForwardDeclared;`  
  - Forward declaration of `QSharedPointer<T>` with `QT_NAMESPACE` handling.  
  - `extern int forwardDeclaredDestructorRunCount;` and `forwardPointer()`.
- **Dependencies:** Namespace macros only; avoids full Qt includes.
- **Integration role:** Ensures API usage with incomplete type compiles in consumer TU.
- **Risks:** Namespace juggling (`using namespace QT_NAMESPACE`) can be fragile if included in unusual contexts.
- **Study notes:** Classic minimal header to exercise incomplete-type support boundaries.

## `sources/desktop/qtbase/tests/auto/corelib/tools/qsharedpointer/nontracked.cpp`
- **Purpose:** Contains tests compiled **without** pointer-tracking macro to validate mixed-ODR/runtime behavior.
- **Important symbols/configuration:**  
  - Namespace `NonTracked` with `Data`/`DerivedData` counters.  
  - `dynamicCastFailureNoLeak()` regression test (QTBUG-28924 context).  
  - Explicit commentary about ODR effects and debug-mode false positives.
- **Dependencies:** `qsharedpointer.h`, `QTest`, `nontracked.h`.
- **Integration role:** Called from tracked main test TU to verify interoperability when some code is built without tracking.
- **Risks:** ODR-sensitive behavior can hide certain failures in debug builds (noted in file comments).
- **Study notes:** Important for understanding why this suite is split across multiple source files.

## `sources/desktop/qtbase/tests/auto/corelib/tools/qsharedpointer/nontracked.h`
- **Purpose:** Declares `NonTracked::dynamicCastFailureNoLeak()`.
- **Important symbols/configuration:** Single function declaration in namespace `NonTracked`.
- **Dependencies:** None beyond standard preprocessing.
- **Integration role:** Bridge between main test TU and non-tracked TU.
- **Risks:** Minimal.
- **Study notes:** Tiny interface, but critical for cross-TU macro-behavior coverage.

## `sources/desktop/qtbase/tests/auto/corelib/tools/qsharedpointer/tst_qsharedpointer.cpp`
- **Purpose:** Primary exhaustive autotest suite for `QSharedPointer`/`QWeakPointer`.
- **Important symbols/configuration:**  
  - Global `#define QT_SHAREDPOINTER_TRACK_POINTERS` before including `qsharedpointer.h`.  
  - `tst_QSharedPointer` test object with broad slot coverage: construction, casting (static/dynamic/object), weak/strong semantics, null behavior, custom deleters, `create(...)` variadics, thread stress, `QVariant` conversion, `QEnableSharedFromThis`, owner comparisons.  
  - Internal layout probe `refCountData(...)` with `static_assert(sizeof(QSharedPointer<T>) == sizeof(Dummy))`.  
  - Safety hook `QtSharedPointer::internalSafetyCheckCleanCheck()` under `QT_BUILD_INTERNAL`.  
  - Disabled `#if 0` block for invalid-construct external compile/run checks (would use `QExternalTest`).
- **Dependencies:** QtTest + private comparison helpers, QtCore internals (`qvolatile_p.h`), threading/random/container APIs, helper files (`forwarddeclared`, `nontracked`, `wrapper`), and platform resource APIs on Unix.
- **Integration role:** Canonical regression/behavior suite for smart-pointer correctness and API contracts in QtCore tools.
- **Risks:**  
  - Relies on private/internal details (layout and internal safety API), so breakage can come from internal refactors.  
  - Thread stress tests with randomized sleeps may be timing-sensitive/flaky on constrained CI.  
  - Disabled invalid-construct suite leaves compile-time negative-case coverage dormant.
- **Study notes:**  
  - Good entry points: `basics`, `downCast/upCast`, `dynamicCast*`, `customDeleter*`, `sharedFromThis`, `ownerComparisons`.  
  - `mixTrackingPointerCode` + separate TUs are key to understanding pointer-tracking compatibility guarantees.

## `sources/desktop/qtbase/tests/auto/corelib/tools/qsharedpointer/wrapper.cpp`
- **Purpose:** Implements helper compiled with tracking macro explicitly undefined.
- **Important symbols/configuration:** Undefines `QT_SHAREDPOINTER_TRACK_POINTERS` before including `qsharedpointer.h`; defines `Wrapper` ctor/dtor and `Wrapper::create()`.
- **Dependencies:** QtCore `qsharedpointer.h`, `wrapper.h`.
- **Integration role:** Used by `mixTrackingPointerCode()` to validate interaction between tracked and non-tracked code paths.
- **Risks:** Macro-state dependence across TUs can be subtle; this file is intentionally crafted to exploit that difference.
- **Study notes:** Mirrors `nontracked.cpp` strategy but focused on object wrapper transfer rather than cast regression.

## `sources/desktop/qtbase/tests/auto/corelib/tools/qsharedpointer/wrapper.h`
- **Purpose:** Declares `Wrapper` with a public `QSharedPointer<int>` field and factory.
- **Important symbols/configuration:** Forward declaration of `QSharedPointer<T>` inside `QT_BEGIN_NAMESPACE`/`QT_END_NAMESPACE`; `Wrapper::create()`.
- **Dependencies:** No heavy includes; relies on forward declarations.
- **Integration role:** Minimal type used to move shared pointers across a TU compiled with different tracking macro settings.
- **Risks:** Public data member (`ptr`) keeps helper simple but intentionally non-encapsulated.
- **Study notes:** Supports ABI-light interop scenario for the tracking-mix tests.

