# Research: sources/desktop/qtbase/tests/manual/wasm/qtwasmtestlib/qtwasmtestlib.cpp

Source group: `group-017363-07ab680d1a55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/wasm/qtwasmtestlib/README.md`

- **Purpose**: Describes how to build and host async Qt auto-tests for WebAssembly using `QtWasmTestLib` (C++ test object + JS/HTML runner).
- **Important symbols/configuration**:
  - Test functions are `private slots` on a `QObject`.
  - Every test function must call `completeTestFunction()` exactly once (later calls ignored; missing call causes timeout).
  - Recommended macros: `QWASMSUCCESS`, `QWASMFAIL`, `QWASMCOMPARE`, `QWASMVERIFY`.
  - `initTestCase<QCoreApplication>(argc, argv, testObject)` in `main()`.
  - HTML host calls `runTestCase(entryFunction, log[, containers])`.
- **Dependencies**: Qt (QObject/QCoreApplication), Emscripten-generated JS entry (`test_case.js`), runner script (`qtwasmtestlib.js`), browser DOM.
- **Integration role**: Contract/spec for how C++ test code, generated wasm module, and JS runner interoperate; also documents GUI-container wiring to produce `QScreen`s.
- **Risks**:
  - Forgetting `completeTestFunction()` causes false failures via timeout.
  - Misconfigured HTML (missing scripts/container/log nodes) breaks execution/logging.
  - Async completion after function return can hide lifecycle mistakes if cleanup timing is wrong.
- **Study notes**: This is effectively a minimal protocol doc; pair it with `.h/.cpp/.js` to verify exact callback names and timeout behavior.

## `sources/desktop/qtbase/tests/manual/wasm/qtwasmtestlib/qtwasmtestlib.cpp`

- **Purpose**: Implements C++ side of wasm async test bridge and exports callable bindings to JS test runner.
- **Important symbols/configuration**:
  - Globals: `g_testObject`, `g_currentTestName`, `g_cleanup`.
  - Public API: `initTestCase`, `verify`, `completeTestFunction(...)`.
  - JS-facing API (Embind): `cleanupTestCase`, `getTestFunctions`, `runTestFunction`, `qtWasmFail`, `qtWasmPass`.
  - `QT_WASM_EMSCRIPTEN_ASYNC` adds `emscripten::async()` on `runTestFunction` when `QT_CONFIG(wasm_jspi)` is enabled.
  - `isValidSlot()` filters test methods (private, void, no args, slot, excludes `_data`, init/cleanup names).
  - `runOnMainThread()` + `trampoline()` ensure JS callback (`EM_ASM completeTestFunction(...)`) executes on main runtime thread.
- **Dependencies**: Qt meta-object system (`QMetaObject`, `QMetaMethod`), Emscripten (`bind.h`, `EM_ASM`, thread/main-runtime APIs), optional Qt thread config.
- **Integration role**: Central glue between Qt slot-based tests and browser JS orchestrator; discovers runnable tests, invokes them by name, and reports async completion/results.
- **Risks**:
  - Heavy use of global mutable state limits parallel test execution/reentrancy.
  - `g_testObject` null/lifetime misuse can crash (cleanup timing sensitive).
  - Thread-path under `QT_CONFIG(thread)` conditional: behavior differs across build configs.
  - Typo/comment quality issue (`runnner`, `call be called`) is non-functional but hints low polish in manual test utility.
- **Study notes**: Key flow is `getTestFunctions()` discovery -> `runTestFunction()` invoke -> async `completeTestFunction()` callback to JS; thread-handoff logic is the main nontrivial part.

## `sources/desktop/qtbase/tests/manual/wasm/qtwasmtestlib/qtwasmtestlib.h`

- **Purpose**: Declares test API/macros used by wasm test authors; provides templated `initTestCase` helper and assertion-style helpers.
- **Important symbols/configuration**:
  - `enum TestResult { Pass, Fail, Skip }`.
  - APIs: `formatMessage`, `completeTestFunction`, `initTestCase(QObject*, cleanup)`, `verify`, templated `compare`.
  - Templated `initTestCase<int,char**,...>` captures app + test object in cleanup lambda and explicitly resets test before app.
  - Macros:
    - `QWASMVERIFY(condition)`
    - `QWASMCOMPARE(left, right)`
    - `QWASMSUCCESS()`
    - `QWASMFAIL(message)`
- **Dependencies**: Qt `QObject`; C++ stdlib (`functional`, `string_view`, `shared_ptr`).
- **Integration role**: Author-facing API surface that standardizes pass/fail reporting format and lifecycle setup expected by `.cpp`/JS runner.
- **Risks**:
  - `compare` requires `operator!=`; poor diagnostics for complex/custom types.
  - Macros may evaluate arguments once here, but caller-side side effects in expressions still need care.
  - Contract still relies on users calling completion exactly once.
- **Study notes**: The cleanup-order comment is important: lambda capture destruction order is unspecified, so explicit `reset()` avoids app/test teardown hazards.

## `sources/desktop/qtbase/tests/manual/wasm/qtwasmtestlib/qtwasmtestlib.js`

- **Purpose**: Browser-side async test runner that instantiates wasm module, runs discovered test slots serially, handles timeout/result logging.
- **Important symbols/configuration**:
  - `g_maxTime = 2000` ms timeout per test.
  - `TestFunction` class manages Promise resolve/reject and timeout.
  - Global coordination via `window.currentTestFunction`.
  - `completeTestFunction(testFunctionName, result, details)` dispatches completion from C++ callback path.
  - `runTestCaseImpl(...)`:
    1. `entryFunction(config)` instantiate module.
    2. `instance.getTestFunctions()` parse space-separated names.
    3. Sequentially `runTestFunction` per test and report status.
    4. `instance.cleanupTestCase()`.
  - UI hooks: `testFunctionStarted`, `testFunctionCompleted`, `g_htmlLogElement`.
- **Dependencies**: Browser DOM APIs, ES async/await/Promise, wasm module exports defined by C++ Embind bindings.
- **Integration role**: Orchestrator and reporter for end-to-end manual wasm test runs; enforces single in-flight test and timeout policy.
- **Risks**:
  - Uses `innerHTML` for logs; status/details are injected directly (potential HTML injection if messages are untrusted).
  - Space-delimited parsing of function list assumes names contain no spaces (valid for Qt slot names, but protocol is brittle).
  - Single global `window.currentTestFunction` prevents concurrent test execution and can collide with multiple runners on one page.
  - Fixed timeout may be too short for slow CI/browser conditions.
- **Study notes**: Core protocol boundary is strict naming/callback matching between JS `completeTestFunction(...)` and C++ `EM_ASM` call; mismatch silently drops results due to name check.

