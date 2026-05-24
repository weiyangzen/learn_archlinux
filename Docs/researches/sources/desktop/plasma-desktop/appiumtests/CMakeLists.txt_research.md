# Research: sources/desktop/plasma-desktop/appiumtests/CMakeLists.txt

Source group: `group-011731-1679bd9b1e04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/appiumtests/CMakeLists.txt`

**Purpose**
- Gates and wires up Plasma Desktop GUI/Appium-style tests for Linux test environments.
- Registers one top-level test (`emojiertest`) and includes additional test suites via subdirectories.

**Important symbols/configuration**
- Early exit unless `BUILD_TESTING` is enabled and `CMAKE_SYSTEM_NAME` matches `Linux`.
- `find_package(SeleniumWebDriverATSPI)` with package metadata (`DESCRIPTION`, `PURPOSE`, `URL`, `TYPE OPTIONAL`).
- Conditional skip when ATSPI driver is missing, except in CI (`ENV{KDECI_BUILD}` defined), where configuration proceeds.
- Adds subtrees: `applets`, `desktop`, `kcms`.
- Test registration:
  - Command: `selenium-webdriver-at-spi-run .../emojiertest.py --failfast`
  - Properties: `TIMEOUT 300`, env `TEST_WITH_KWIN_WAYLAND=0`.

**Dependencies**
- CTest/CMake test infra.
- `SeleniumWebDriverATSPI` server/runtime tooling (`selenium-webdriver-at-spi-run`).
- Linux accessibility stack implied by ATSPI backend.

**Integration role**
- Acts as the entry point for this test suite in build/test orchestration.
- Ensures optional local-dev behavior (skip silently without dependency) while still allowing CI paths.

**Risks**
- CI behavior could fail later if ATSPI package is absent but `KDECI_BUILD` forces continuation.
- Hardcoded environment `TEST_WITH_KWIN_WAYLAND=0` may hide Wayland-specific regressions.
- Single fixed timeout (300s) may be flaky under slow runners.

**Study notes**
- Compare with subdirectory `CMakeLists.txt` to see whether they apply similar dependency/timeout patterns.
- Trace where `KDECI_BUILD` is set in CI scripts to understand expected dependency provisioning.

---

### `sources/desktop/plasma-desktop/appiumtests/emojiertest.py`

**Purpose**
- End-to-end UI smoke/behavior tests for `plasma-emojier` using Appium + ATSPI bridge.

**Important symbols/configuration**
- `KDE_VERSION = 6` used to call `kquitapp6 plasma.emojier` at teardown.
- `setUpClass`:
  - App capability: `"app": "plasma-emojier"`.
  - Implicit timeout capability: `{'implicit': 10000}`.
  - Connects to Appium server at `http://127.0.0.1:4723`.
- `tearDown` captures screenshot on failure.
- Tests:
  - `test_0_open`: verifies `"All"` and `"Search"` elements exist on startup.
  - `test_1_open_category`: clicks `"All"` then `"grinning face"`, asserts clipboard is `"😀"`.
  - `test_2_recent_usage`: checks `"Recent"` contains `"grinning face"` after prior selection.

**Dependencies**
- Python `unittest`, `subprocess`, `time`.
- `appium` Python client (`webdriver`, `AppiumOptions`, `AppiumBy`).
- Running Appium/ATSPI server on localhost port 4723.
- KDE tooling (`kquitapp6`) and `plasma-emojier` app availability.

**Integration role**
- Executed by CTest via `selenium-webdriver-at-spi-run`.
- Provides regression coverage for startup stability, emoji selection-to-clipboard flow, and recent-item persistence in-session.

**Risks**
- Uses visible-name locators (`AppiumBy.NAME`), which are brittle under UI text/localization changes.
- `time.sleep(1)` introduces timing flakiness; no explicit wait for clipboard/event completion.
- Clipboard assertion may be environment-sensitive (clipboard backend/session state).
- `tearDownClass` always calls `kquitapp6`; failure there can mask earlier test outcomes.

**Study notes**
- Consider replacing static sleep with explicit wait condition on clipboard/content.
- If localization testing is needed, move from name-based selectors to stable accessibility IDs (if available).
- Check whether ATSPI/Appium setup enforces a consistent locale to stabilize element-name matching.

