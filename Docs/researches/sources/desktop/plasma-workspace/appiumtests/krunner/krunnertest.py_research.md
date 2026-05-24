# Research: sources/desktop/plasma-workspace/appiumtests/krunner/krunnertest.py

Source group: `group-012419-4270c5c95262`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/appiumtests/krunner/CMakeLists.txt`

**Purpose**
- Registers an automated UI test named `krunnertest` in CTest for the KRunner Appium/Selenium test script.

**Important symbols/configuration**
- `add_test(NAME krunnertest COMMAND selenium-webdriver-at-spi-run .../krunnertest.py)`: wraps execution through the AT-SPI Selenium runner.
- `set_tests_properties(... ENVIRONMENT "USE_CUSTOM_BUS=1")`: forces a custom D-Bus session bus for test isolation.

**Dependencies**
- CTest/CMake test infrastructure.
- `selenium-webdriver-at-spi-run` executable available in test environment.
- Python script at `appiumtests/krunner/krunnertest.py`.

**Integration role**
- Acts as the CI/CTest entrypoint connecting Plasma workspace test orchestration to the Python UI test.

**Risks**
- Hard dependency on external runner binary; missing tool causes test registration success but runtime failure.
- `USE_CUSTOM_BUS=1` behavior depends on surrounding harness support; misconfigured bus can cause flaky startup/teardown.

**Study notes**
- This file is minimal and delegates almost all behavior to the Python test and the AT-SPI runner.
- Test isolation intent is explicit via custom bus env var.

---

## FILE: `sources/desktop/plasma-workspace/appiumtests/krunner/krunnertest.py`

**Purpose**
- End-to-end accessibility-driven UI smoke test for KRunner: launch, verify core controls, evaluate expression result, and close UI with Escape.

**Important symbols/configuration**
- `KDE_VERSION: Final = 6`: used to build `kquitapp6` command in teardown.
- `setUpClass()`:
  - Appium capability `app="krunner"` launches target app.
  - `environ` sets `LC_ALL=en_US.UTF-8` (stable text locale) and suppresses Qt AT-SPI warning logs.
  - `timeouts={"implicit": 10000}` sets implicit element wait.
  - Connects to local Appium server `http://127.0.0.1:4723`.
- `test_0_open()`:
  - Locates accessibility names `"Configure"` and `"Search"`.
  - Sends `99999+99999`, waits for result label `"199998"`.
  - Sends `ESCAPE` and waits for Configure button invisibility (proxy for UI dismissal).
- `tearDown()`:
  - Captures screenshot on failure: `failed_test_shot_krunnertest_#<testid>.png`.
- `tearDownClass()`:
  - Calls `kquitapp6 krunner`, polls `pidof krunner` up to 10s, then quits WebDriver.

**Dependencies**
- Python: `unittest`, `subprocess`, `time`, `typing`.
- Appium Python client (`appium.webdriver`, `AppiumOptions`, `AppiumBy`).
- Selenium components (`ActionChains`, `Keys`, `WebDriverWait`, expected conditions).
- Runtime services/binaries: Appium server, AT-SPI-enabled desktop session, `kquitapp6`, `pidof`, KRunner app.

**Integration role**
- Functional GUI regression check in Plasma workspace’s Appium test suite.
- Validates accessibility-name based discoverability and a simple calculation runner path.

**Risks**
- String-literal UI locators (`"Configure"`, `"Search"`, `"199998"`) are brittle to i18n/theme/UI text changes; locale pin mitigates only partially.
- Mixed implicit wait (10s) + explicit wait (5s) can create timing ambiguity/flakiness.
- Teardown assumes process name and `kquitapp6` availability; environment mismatch can leave dangling process/driver.
- Failure screenshot naming includes `#`; usually valid, but may be inconvenient in some tooling/shell contexts.

**Study notes**
- Test is intentionally a lightweight smoke test, not deep feature coverage.
- Accessibility name usage indicates AT-SPI-oriented test strategy rather than pixel/UI-structure coupling.
- Polling loop in teardown is a practical guard to avoid race conditions before `driver.quit()`.

