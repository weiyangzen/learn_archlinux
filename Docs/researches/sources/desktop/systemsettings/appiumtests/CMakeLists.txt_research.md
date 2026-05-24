# Research: sources/desktop/systemsettings/appiumtests/CMakeLists.txt

Source group: `group-017548-bae2e3493c95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/systemsettings/appiumtests/CMakeLists.txt`

**Purpose**
- Conditionally wires a GUI accessibility/Appium-style test (`apptest.py`) into CTest for Linux test builds.

**Important symbols / configuration**
- Early exits unless both:
  - `BUILD_TESTING` is enabled
  - `CMAKE_SYSTEM_NAME` matches `Linux`
- `find_package(SeleniumWebDriverATSPI)` locates the Linux accessibility-backed Selenium/Appium server tooling.
- `set_package_properties(...)` marks dependency as `OPTIONAL` with metadata.
- Guard:
  - If `SeleniumWebDriverATSPI` is missing **and** `KDECI_BUILD` is not set, it returns (test not registered).
- Registers test:
  - `add_test(NAME apptest COMMAND selenium-webdriver-at-spi-run .../apptest.py)`
  - `set_tests_properties(apptest PROPERTIES TIMEOUT 120)`

**Dependencies**
- CMake/CTest.
- `SeleniumWebDriverATSPI` package and runtime wrapper command `selenium-webdriver-at-spi-run`.

**Integration role**
- Connects Python UI test script into CI/local test pipeline with platform/dependency gating.
- CI path appears more strict/forced via `KDECI_BUILD` behavior (does not silently skip when dependency missing).

**Risks**
- Behavior differs between CI and local runs due to `KDECI_BUILD` check.
- Linux-only gating means no coverage on non-Linux platforms.
- Hard timeout (`120s`) can be tight under slow CI load.

**Study notes**
- This is a thin orchestration layer: all behavioral assertions live in `apptest.py`.
- Useful pattern for optional GUI-test dependencies without failing default local builds.

---

### FILE: `sources/desktop/systemsettings/appiumtests/apptest.py`

**Purpose**
- End-to-end UI smoke/navigation test for launching `systemsettings`, searching, keyboard navigation, and opening “User Feedback”.

**Important symbols / configuration**
- `KDE_VERSION: Final = 6` used for `kquitapp6`.
- `setUpClass` creates `webdriver.Remote` session at `http://127.0.0.1:4723`.
- Appium capabilities:
  - `"app": "systemsettings"`
  - implicit timeout: `10000` ms
  - forced environment including:
    - `LC_ALL=en_US.UTF-8`
    - `QT_FATAL_WARNINGS=1`
    - extensive `QT_LOGGING_RULES` suppression list
- `tearDown`: on failure, saves screenshot `failed_test_shot_apptest_#{test_id}.png`.
- `tearDownClass`:
  - calls `kquitapp6 systemsettings`
  - polls `pidof systemsettings` up to 10 seconds
  - then `driver.quit()`
- Test cases:
  - `test_0_open`: asserts menu button exists (`Show menu`)
  - `test_1_search`: enters “User Feed”, checks unfocused/focused list item transitions via keyboard DOWN/RETURN, then checks `"Plasma:"` is visible.

**Dependencies**
- Python stdlib: `subprocess`, `time`, `unittest`, `typing.Final`.
- Third-party: `appium-python-client`, Selenium (`ActionChains`, `Keys`).
- External runtime: Appium server compatible with AT-SPI bridge and a launchable `systemsettings`.

**Integration role**
- Implements the test invoked by CTest wrapper in the sibling CMake file.
- Validates accessibility-tree discoverability and keyboard interaction paths, not just process launch.

**Risks**
- Selector brittleness: relies on exact accessible names (`"Search"`, `"User Feedback"`, `"Plasma:"`, `"Show menu"`).
- Locale sensitivity mitigated by `LC_ALL=en_US.UTF-8`, but still tied to English UI labels.
- `QT_FATAL_WARNINGS=1` may cause aborts on warnings, increasing flake potential.
- Teardown order quits app before `driver.quit()`; failures in subprocess calls can mask later cleanup.
- Implicit waits can hide slow-state issues; only two scenarios covered.

**Study notes**
- Good reference for AT-SPI/Appium locator strategy (`NAME` + XPath state predicates).
- Keyboard-navigation assertion pattern (pre-focus and post-focus checks) is explicit and useful for accessibility regressions.


