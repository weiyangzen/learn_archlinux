# Research: sources/desktop/qtbase/tests/auto/util/testrunner/tst_qt_testrunner.py

Source group: `group-016665-a97131150b97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/util/testrunner/CMakeLists.txt`

- **Purpose**: Conditionally wires `tst_qt_testrunner.py` into Qt CI as a generated test wrapper script.
- **Important symbols/config**
  - `if(DEFINED ENV{COIN_UNIQUE_JOB_ID} AND NOT IOS)`: only enables this test in COIN CI and excludes iOS.
  - `qt_internal_create_test_script(...)`: creates wrapper `tst_qt_testrunner_Wrapper$<CONFIG>.cmake`.
  - `ENVIRONMENT "TESTRUNNER" ""`: explicitly clears `TESTRUNNER` for this run.
- **Dependencies**: Qt internal CMake API (`qt_internal_create_test_script`), CI env var `COIN_UNIQUE_JOB_ID`, `test_working_dir`.
- **Integration role**: Protects local/dev builds from running this infra-oriented test while keeping CI coverage for `qt-testrunner`.
- **Risks**
  - Coverage gap outside CI (local regressions may slip until CI).
  - Implicit reliance on CI env shape (`COIN_UNIQUE_JOB_ID` semantics).
- **Study notes**: This is test-orchestration glue, not behavior logic; main behavior is in Python tests.

---

## `sources/desktop/qtbase/tests/auto/util/testrunner/qt_mock_test-log.xml`

- **Purpose**: Template XML testlog used to simulate QTest outputs for `qt-testrunner` tests.
- **Important symbols/config**
  - Placeholders like `{{always_fail_result}}` and `{{fail_then_pass:2_result}}` are runtime-substituted.
  - Includes multiple `TestFunction` entries and `DataTag` samples (`2`, `5`, `6`) to exercise datatag handling.
- **Dependencies**: Consumed by `write_xml_log()` logic in `tst_qt_testrunner.py` / `qt_mock_test.py`.
- **Integration role**: Provides deterministic, editable fixture for pass/fail/crash matrix testing without real Qt binaries.
- **Risks**
  - Template schema drift vs real QTest XML could reduce realism.
  - Placeholder naming must stay aligned with substitution code.
- **Study notes**: This fixture intentionally mixes simple and datatag incidents to validate parser behavior side-effectively.

---

## `sources/desktop/qtbase/tests/auto/util/testrunner/qt_mock_test.py`

- **Purpose**: Synthetic test executable emulating Qt test binary behavior for robust `qt-testrunner.py` validation.
- **Important symbols/config**
  - Modes:
    - **Single test mode**: `qt_mock_test.py <testname>`
    - **Batch mode**: no args; reads `QT_MOCK_TEST_RUN_LIST`.
  - Core env vars:
    - `QT_MOCK_TEST_STATE_FILE`: persistent failure state for flaky simulation.
    - `QT_MOCK_TEST_XML_TEMPLATE_FILE`: enables XML output templating.
    - `QT_MOCK_TEST_RUN_LIST`: comma-separated tests to execute.
    - `QT_MOCK_TEST_CRASH_CLEANLY=1`: crash after writing output.
  - Key functions:
    - `clean_cmdline()` strips qtest-style flags and extracts `-o ...,xml`.
    - `run_test()` defines behavior matrix (`always_pass/fail/crash`, `fail_then_pass:N`, `fail_then_crash`).
    - `log_xml()` writes XML via imported `write_xml_log`.
- **Dependencies**: Python stdlib (`os/sys/traceback`), helper `write_xml_log` imported from `tst_qt_testrunner`.
- **Integration role**: Acts as controllable fault injector and XML producer/omitter for end-to-end runner semantics.
- **Risks**
  - Tight coupling to test harness (`write_xml_log` import from test module).
  - `clean_cmdline()` has non-obvious control flow; argument parsing fragility is possible.
  - State-file persistence means test isolation depends on caller cleanup.
- **Study notes**: Exit code conventions are intentional: `0` pass, `1` fail, `>=128` crash-like. This is central to testrunner classification tests.

---

## `sources/desktop/qtbase/tests/auto/util/testrunner/tst_qt_testrunner.py`

- **Purpose**: Main unittest suite validating `qt-testrunner.py` behavior across normal runs, crashes, flaky reruns, wrappers, and XML reparse mode.
- **Important symbols/config**
  - Paths: resolves real `qt-testrunner.py`, `qt_mock_test.py`, XML template.
  - Module setup:
    - `setUpModule()` creates temp dir/files and exports test env (`QT_MOCK_TEST_STATE_FILE`, `QT_MOCK_TEST_XML_TEMPLATE_FILE`, `QT_TESTRUNNER_TESTING=1`).
  - Helpers:
    - `run()` enforces same Python interpreter for `.py`.
    - `run_testrunner()` composes invocations (`--log-dir`, `--parse-xml-testlog`, wrapper args).
    - `write_xml_log()` substitutes placeholders and optionally injects `<Message type="...">`.
    - `find_test_logs()` verifies output naming/count.
  - Test classes:
    - `Test_qt_mock_test`: sanity-checks mock executable semantics.
    - `Test_testrunner`: core runner behavior (reruns, no-XML crash classification, qfatal/qwarn handling, wrapper/androidtestrunner naming).
    - `Test_testrunner_with_xml_logfile`: replay mode using existing XML and repeat logic.
  - Exit-code contract under test (inferred from assertions):
    - `0`: pass
    - `2`: failure after rerun policy
    - `3`: crash/invalid-log/no-rerun condition
- **Dependencies**: Python `unittest`, `subprocess`, `glob`, `re`, temp file APIs; POSIX shell for wrapper tests; environment-variable-driven behavior.
- **Integration role**: Regression net for Qt CI test infrastructure reliability, especially flaky/crash interpretation and log-file handling.
- **Risks**
  - Some scenarios still marked `TODO` (partial assertion depth).
  - Environment-heavy tests can be brittle under parallelism or platform variation.
  - A typo in helper name `create_mock_anroidtestrunner_wrapper` is harmless but signals maintainability rough edge.
- **Study notes**: The suite is intentionally layered: first prove mock-test correctness, then rely on it to validate runner logic with `failfast=True` to avoid cascading false failures.

