# Research: sources/desktop/qtbase/tests/auto/tools/qmakelib/tst_qmakelib.cpp

Source group: `group-016620-d2d8274fa76d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/tools/qmakelib/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qmakelib`.
- **Important symbols/config**: Single entry `tst_qmakelib`.
- **Dependencies**: Build-system output naming consistency.
- **Integration role**: Keeps local/test build artifacts out of VCS for this test dir.
- **Risks**: If target name changes, stale artifacts may become tracked.
- **Study notes**: Minimal housekeeping file; no runtime behavior.

### `sources/desktop/qtbase/tests/auto/tools/qmakelib/CMakeLists.txt`
- **Purpose**: Defines the `tst_qmakelib` Qt auto-test target.
- **Important symbols/config**:
  - `qt_internal_add_test(tst_qmakelib ...)`
  - Pulls qmake library `.cpp` sources directly into the test.
  - Defines: `PROEVALUATOR_FULL`, `PROEVALUATOR_SETENV`, `PROPARSER_DEBUG`, `QT_USE_QSTRINGBUILDER`.
  - Links `Qt::CorePrivate`; on Windows also `advapi32`.
- **Dependencies**: Qt internal build APIs, qmake library sources, Qt Test infra.
- **Integration role**: Assembles parser/evaluator/unit tests into one executable with internal qmake implementation compiled in.
- **Risks**:
  - Tight coupling to qmake internals and private Qt APIs.
  - Direct source inclusion can break with refactors in qmake library paths/APIs.
- **Study notes**: Good entry point for understanding exactly which qmake internals are under test.

### `sources/desktop/qtbase/tests/auto/tools/qmakelib/evaltest.cpp`
- **Purpose**: Data-driven behavioral tests for qmake evaluator semantics (assignment, expansion, control flow, built-ins, file/path/system functions).
- **Important symbols/config**:
  - Scenario builders: `addAssignments`, `addExpansions`, `addControlStructs`, `addReplaceFunctions`, `addTestFunctions`.
  - `proEval_data()` registers hundreds of evaluator cases.
  - `proEval()` runs parse + evaluate + message/state verification.
  - Helpers: `formatValue`, `skipNoise`, `compareState`.
  - `EVAL_DRIVE` macro for Windows path expectations.
  - `"UNDEF"` sentinel convention for undefined vars in expected-state scripts.
- **Dependencies**: `QMakeParser`, `QMakeEvaluator`, `QMakeGlobals`, `QMakeVfs`, `ProFileCache`, `QMakeTestHandler`.
- **Integration role**: Core semantic regression suite; validates both success/failure status and final variable map/messages.
- **Risks**:
  - Very brittle expected outputs/messages; tiny behavior changes can cascade failures.
  - Heavy OS-specific branching (Windows vs non-Windows quoting/path behavior).
  - Contains acknowledged “questionable” semantics and legacy-compat edge cases.
- **Study notes**:
  - Read by feature family (operators, loops, built-ins) rather than linearly.
  - `##:` placeholders are rewritten to real input-file paths before message matching.
  - `compareState` parses a mini expected-output Pro block, not ad-hoc string compares.

### `sources/desktop/qtbase/tests/auto/tools/qmakelib/parsertest.cpp`
- **Purpose**: Verifies qmake parser token stream generation and diagnostics for valid/invalid grammar inputs.
- **Important symbols/config**:
  - `TokenStream` helper + macros `TS`, `H`, `I`, `S`, `HS` to build expected bytecode-like token output.
  - Scenario groups: `addParseOperators`, `addParseValues`, `addParseConditions`, `addParseControlStatements`, `addParseBraces`, `addParseCustomFunctions`, `addParseAbuse`.
  - `proParser_data()` aggregates parser test matrix; `proParser()` executes and compares tokenized output and messages.
- **Dependencies**: `QMakeParser`, `QMakeVfs`, token constants from `proitems.h`, shared `QMakeTestHandler`.
- **Integration role**: Parser-level contract tests that catch grammar/tokenization regressions before evaluator logic.
- **Risks**:
  - Expected token offsets/layout are low-level and fragile against parser internal representation changes.
  - Includes legacy/quirky accepted forms; behavior can be surprising but intentional for compatibility.
- **Study notes**:
  - Distinguishes hard errors vs warnings with `ok` boolean and expected message text.
  - Useful map of qmake grammar edge cases (continuations, escaping, brace/condition/operator abuse).

### `sources/desktop/qtbase/tests/auto/tools/qmakelib/tst_qmakelib.cpp`
- **Purpose**: Test harness implementation and non-parser/evaluator unit tests (ProString, ProStringList, IoUtils, quoting), plus message handler behavior.
- **Important symbols/config**:
  - Lifecycle: `initTestCase()` prepares testdata env/properties/output dir; `cleanupTestCase()` removes build dir.
  - Utility tests: `quoteArgUnix/Win`, `pathUtils`, `ioUtilRelativity`, `ioUtilResolve`, `proString`, `proStringList`.
  - `QMakeTestHandler::print`/`doPrint` enforce ordered expected-message matching.
  - `QTEST_MAIN(tst_qmakelib)` test entrypoint.
- **Dependencies**: `ioutils.h`, QtCore/QtTest, qmake types (`ProString`, `ProKey`, handler interfaces).
- **Integration role**: Binds all test groups and provides cross-file shared runtime behavior (env vars, properties, output directory discipline).
- **Risks**:
  - Recursive directory deletion in setup/teardown is destructive if paths are miscomputed.
  - Some expectations are platform-conditional and can drift with shell/path behavior changes.
- **Study notes**:
  - `m_prop` seeds evaluator property expansions (e.g., `$$[P1]` and host data properties).
  - Handler design is strict: any unexpected message marks test failure immediately.

### `sources/desktop/qtbase/tests/auto/tools/qmakelib/tst_qmakelib.h`
- **Purpose**: Declares the test class and shared custom message handler used by parser/evaluator tests.
- **Important symbols/config**:
  - `tst_qmakelib` slots for all data/runner pairs (`*_data`, test funcs).
  - Private helper declarations for building parser/evaluator test rows.
  - Shared state: `m_env`, `m_prop`, `m_indir`, `m_outdir`.
  - `QMakeTestHandler` subclass overrides `message`/`fileMessage`.
- **Dependencies**: `qmakeevaluator.h`, `QObject`, `QProcessEnvironment`, `QTest`.
- **Integration role**: Contract between split implementation files (`evaltest.cpp`, `parsertest.cpp`, `tst_qmakelib.cpp`) and Qt Test meta-object discovery.
- **Risks**:
  - Centralized declaration means signature drift breaks test discovery/compilation across multiple source files.
- **Study notes**:
  - Good index for navigating this suite: method names map directly to feature clusters.

