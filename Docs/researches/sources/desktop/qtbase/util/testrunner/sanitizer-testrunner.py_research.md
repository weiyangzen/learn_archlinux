# Research: sources/desktop/qtbase/util/testrunner/sanitizer-testrunner.py

Source group: `group-017492-18af918532ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/util/testrunner/README`
- **Purpose:** High-level contract for `qt-testrunner.py`: wrap Qt test execution to reduce flaky CI outcomes by parsing XML results and selectively retrying failed test functions.
- **Important behavior documented:** enable via `TESTRUNNER=/path/to/qt-testrunner.py` before `ctest`; auto-adds `-o file.xml`; on repeated execution it preserves prior outputs and increases verbosity.
- **Dependencies/assumptions:** assumes Qt tests emit parseable XML logs and that CI (`Coin`) invokes tests through `ctest` with `TESTRUNNER`.
- **Integration role:** user/developer-facing operational doc and entrypoint to companion test suite `qtbase/tests/auto/util/testrunner/tst_qt_testrunner.py`.
- **Risks/limits:** README describes intended behavior but not edge-case constraints (special wrappers, non-XML tests, Android handling) that exist in code.
- **Study notes:** treat this as behavior summary; verify exact semantics in `qt-testrunner.py` and its test suite.

### `sources/desktop/qtbase/util/testrunner/qt-testrunner.py`
- **Purpose:** Robust Qt-test wrapper that classifies crashes vs test failures, parses XML to identify failing `TestFunction`(+`DataTag`), retries full run on crash signals, then retries failed cases individually.
- **Key symbols/configuration:**
- `TestResult(func, tag)` and `WhatFailed(qfatal_message, failed_tests)` model parsed failures.
- Exit protocol: `0` pass/flaky-pass, `1` wrapper error, `2` persistent test failure, `3` crash/re-run crash.
- `VERBOSE_ARGS` and `VERBOSE_ENV` applied on last testcase rerun for richer diagnostics.
- `NO_RERUN_FUNCTIONS` blocks rerun of fixture lifecycle functions.
- `NON_XML_GENERATING_TESTS` disables extra `-o` args and per-test reruns for known incompatible tests.
- `TEST_RUNNER_WRAPPERS` and Android special path (`androidtestrunner`, `--apk/--aab` basename extraction).
- Env integration: `COIN_CTEST_RESULTSDIR`, `QT_TESTRUNNER_TESTING`, `QT_TESTRUNNER_DEBUG_NO_UNIQUE_OUTPUT_FILENAME`.
- **Dependencies:** stdlib only (`argparse`, `subprocess`, `xml.etree.ElementTree`, `logging`, etc.); relies on QtTest XML schema (`<TestCase>`, `<TestFunction>`, `<Incident>`, `<Message type="qfatal">`).
- **Integration role:** intended as `TESTRUNNER` shim in Qt CI; interoperates with CMake/ctest command lines and platform wrapper scripts.
- **Risks/edge cases observed in code:**
- `--dry-run` is declared TODO and not implemented.
- `--timeout` has no `type=` conversion, so CLI value is a string; `subprocess.run(timeout=...)` expects numeric.
- `WhatFailed.failed_tests` default is a mutable list in a defaulted field pattern (maintenance hazard).
- Crash-path message concatenation bug: `"..." + what_failed.failed_tests` would raise `TypeError` if hit.
- `--` parsing TODO means wrapper can still misinterpret downstream args in some layouts.
- **Study notes:** core logic is “full-run crash screening -> parse XML -> selective rerun”; read `main()`, `parse_log()`, and `rerun_failed_testcase()` together to understand state transitions.

### `sources/desktop/qtbase/util/testrunner/sanitizer-testrunner.py`
- **Purpose:** Minimal wrapper for sanitizer jobs: ignore ordinary test FAIL results, but fail on crashes or AddressSanitizer signature in stderr.
- **Important symbols/configuration:**
- `detect_ASAN = r"^==[0-9]+==ERROR: AddressSanitizer"`.
- Hidden `-f <file>` mode parses an existing stderr file instead of running a subprocess.
- Crash detection rule: subprocess return code outside `[0,127]` is treated as crash.
- **Dependencies:** stdlib (`re`, `subprocess.Popen`, `logging`); stderr-stream scanning.
- **Integration role:** alternative runner for sanitizer-focused CI lanes where stability/sanitizer signal matters more than test assertion failures.
- **Risks/limits:**
- Regex only catches a specific ASan header format; other sanitizer/tool outputs may be missed.
- In normal mode, only stderr is scanned for sanitizer issues; stdout-only diagnostics would be ignored.
- Non-crash failing exit codes (`1..127`) are intentionally ignored, which can hide functional regressions by design.
- **Study notes:** this is intentionally “thin”; it is policy logic, not a full retry/orchestration system like `qt-testrunner.py`.

