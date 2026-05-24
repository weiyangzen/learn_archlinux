# Research: sources/desktop/qtbase/util/wasm/wasmtestrunner/qt-wasmtestrunner.py

Source group: `group-017505-e3283045304b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/util/wasm/wasmtestrunner/Pipfile`

**Purpose**
- Defines the Python runtime and package environment for `qt-wasmtestrunner`.

**Important symbols/configuration**
- `[[source]]`: uses PyPI (`https://pypi.org/simple`) with SSL verification.
- `[packages]`: `selenium = "*"`, `argparse = "*"`.
- `[requires]`: `python_version = "3.9"`.

**Dependencies**
- Primary external dependency is Selenium for WebDriver control.
- `argparse` is listed even though it is part of Python stdlib in 3.9.

**Integration role**
- Supports local/dev setup for running the WASM test runner script with browser automation.

**Risks**
- Unpinned versions (`"*"`) can cause non-reproducible behavior across environments.
- Adding PyPI `argparse` may be unnecessary and potentially confusing in modern Python.

**Study notes**
- Check whether lockfile usage exists elsewhere for reproducibility.
- Verify Selenium/chromedriver version compatibility during failures.

---

### `sources/desktop/qtbase/util/wasm/wasmtestrunner/README.md`

**Purpose**
- Quick operator guide for running Qt WASM tests via a local web server plus browser/WebDriver.

**Important symbols/configuration**
- Default mode is WebDriver-based and currently documented for Chrome/chromedriver.
- `chromedriver` must be installed and on `PATH`, unless `--chromedriver_path` is provided.

**Dependencies**
- Chrome + chromedriver tooling.
- The runner script (`qt-wasmtestrunner.py`) CLI help is the detailed interface reference.

**Integration role**
- Bridges normal Qt test workflows with browser-executed WASM tests and stdout-style output.

**Risks**
- README is intentionally brief; operational details live in code/`--help`, so onboarding may miss edge cases.

**Study notes**
- Treat this as orientation only; rely on script arguments and implementation for authoritative behavior.

---

### `sources/desktop/qtbase/util/wasm/wasmtestrunner/qt-wasmtestrunner.py`

**Purpose**
- End-to-end runner for Qt WASM tests: serves test assets, launches browser/WebDriver, waits for JS-side completion, and emits test output/exit code.

**Important symbols/configuration**
- `WasmTestRunner`: core orchestration.
- `run_threaded_webserver()` + `get_http_handler_class()`: starts `ThreadingHTTPServer` with COOP/COEP/CORP headers for cross-origin isolation (`SharedArrayBuffer` support).
- `run_wasm_webdriver()`: Selenium path; waits until `document.title == "qtFinished"` and reads `qtTestRunner` JS object for status, output, and exit code.
- `run_wasm_browser()`: direct browser mode (`--use_browser`) parsing stderr console lines with regex.
- `OutputMulticast`, `StdoutOutputSink`, `FileOutputSink`: output fan-out to stdout/files (`-o` supports multiple sinks).
- `BackendProcess`: supervisory parent process launches `--backend` child, enforces timeout handling, and sends `SIGINT` to process tree on abort.
- CLI flags: `html_path`, `--batched_test`, `--timeout`, `--port`, `--use_browser`, `--browser_path`, `--chromedriver_path`, `--tmp_dir`, `-o`, `--format`, `--backend`.

**Dependencies**
- External: `selenium`, `psutil`, Chrome/chromedriver.
- Stdlib: `argparse`, `http.server`, `subprocess`, `threading`, `pathlib`, `re`, `os`, `signal`, `sys`.

**Integration role**
- Acts as a test harness adapter between Qt WASM test pages and CI/test infrastructure expecting process exit codes and stdout logs.

**Risks**
- Assumes page-global JS contract (`qtTestRunner`) exists; missing/changed frontend API will fail at runtime.
- Uses `DesiredCapabilities` pattern that may be version-sensitive with newer Selenium releases.
- Browser-mode log parsing relies on regex over stderr format, which is brittle across browser versions.
- `BackendProcess.communicate(args.timeout)` enforces overall timeout at parent layer; long startup or slow tests can terminate abruptly.
- `Path.resolve()` results are not reassigned in `__init__`, so path normalization is attempted but not stored.

**Study notes**
- Debug flow: verify server reachability and JS `qtTestRunner.status` transitions first.
- For CI stability, focus on chromedriver/Selenium version matrix and header-dependent browser behavior.
- If output is empty, inspect `--batched_test` and `--format` query usage versus test page expectations.

