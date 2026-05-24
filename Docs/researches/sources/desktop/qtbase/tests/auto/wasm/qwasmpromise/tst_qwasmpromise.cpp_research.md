# Research: sources/desktop/qtbase/tests/auto/wasm/qwasmpromise/tst_qwasmpromise.cpp

Source group: `group-016670-302024b94156`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/wasm/qwasmpromise/CMakeLists.txt`

- **Purpose**: Declares and configures the `tst_qwasmpromise` Qt autotest for WASM promise behavior.
- **Important symbols/configuration**:
  - Conditional standalone setup: checks `QT_BUILD_STANDALONE_TESTS` / `QT_BUILDING_QT`.
  - Standalone fallback uses `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - `qt_internal_add_test(tst_qwasmpromise ...)` registers:
    - Source: `tst_qwasmpromise.cpp`
    - Define: `QT_NO_FOREACH`
    - Linked libs: `Qt::Core`, `Qt::Gui`, `Qt::GuiPrivate`
- **Dependencies**: Qt internal build tooling plus core/gui modules; private GUI API dependency indicates this is not public-API-only coverage.
- **Integration role**: Hooks this test into Qt’s internal test matrix and allows running both in-tree and standalone test modes.
- **Risks**:
  - `Qt::GuiPrivate` couples test to private/internal API stability.
  - Build behavior differs between standalone and in-tree modes; CI matrix must include intended path.
- **Study notes**: This file is purely build plumbing; behavioral semantics are all in `tst_qwasmpromise.cpp`.

---

### `sources/desktop/qtbase/tests/auto/wasm/qwasmpromise/tst_qwasmpromise.cpp`

- **Purpose**: Validates `qstdweb::Promise` interop and lifecycle in Qt WASM, including resolve/reject chains, `finally`, nesting, and `Promise::all`.
- **Important symbols/configuration**:
  - `g_testSupport` (`emscripten::val`): JS-side harness object created in `init()` via `EM_ASM`.
  - JS harness exports:
    - `makeTestPromise(param)` storing per-key `resolve`/`reject` closures.
    - `promises`, `resolve`, `reject`, and `waitConditionPromise` scaffolding.
  - Global completion flag: `g_Done`, macro `QWASMDONE()`.
  - `BarrierCallback`: small counter utility for fan-in completion in 1000-promise tests.
  - `qstdweb::Promise::State::numInstances()` assertions verify no leaked promise state objects.
  - `QSKIP("Throw not supported")` marks known unsupported throw-path tests.
- **Dependencies**:
  - Qt Test framework (`QTest`, `QVERIFY`, `QCOMPARE`, `QSKIP`).
  - Emscripten C++/JS bridge (`emscripten::val`, `EM_ASM`).
  - Qt private WASM web bridge (`QtCore/private/qstdweb_p.h`).
- **Integration role**:
  - Exercises Qt’s JS promise bridge under realistic async patterns and high concurrency.
  - Acts as regression coverage for callback ordering, error propagation, and cleanup behavior.
- **Risks**:
  - Asynchronous timing sensitivity (`QTest::qWaitFor`) can be flaky under slow runtimes.
  - Heavy counts (`promiseCount = 1000`) may expose environment-dependent performance variance.
  - Throw-related semantics are intentionally untested (skipped), leaving a known gap.
  - Manual `new bool` in `finallyWithThen` relies on `finally` execution for deletion.
- **Study notes**:
  - Core verification pattern repeats: trigger JS `resolve/reject` -> wait for `g_Done` -> assert `numInstances()==0`.
  - `all()` checks result ordering/content despite reverse completion order, confirming aggregate semantics.
  - `allWithThrow()` confirms first rejection path and single catch invocation behavior.

