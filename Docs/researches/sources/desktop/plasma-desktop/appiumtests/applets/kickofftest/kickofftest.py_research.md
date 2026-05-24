# Research: sources/desktop/plasma-desktop/appiumtests/applets/kickofftest/kickofftest.py

Source group: `group-011733-31af603e6403`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/appiumtests/applets/kickofftest/kickofftest.py`

### Purpose
End-to-end UI regression test suite for the Plasma Kickoff applet (`org.kde.plasma.kickoff`) using Appium + Selenium-style interactions. It validates keyboard navigation behavior and search flows (calculator result, app launch) in a real `plasmawindowed` runtime.

### Important symbols and configuration
- `WIDGET_ID = "org.kde.plasma.kickoff"`: target applet under test.
- `KDE_VERSION = 6`: used to call `kquitapp6`.
- `KickoffTests.setUpClass()`:
  - Starts `kactivitymanagerd` via imported helper.
  - Appium capabilities:
    - `environ: {"LC_ALL": "en_US.UTF-8"}` (locale-sensitive UI text stabilization).
    - `app: "plasmawindowed -p org.kde.plasma.desktop org.kde.plasma.kickoff"`.
    - `timeouts: {'implicit': 10000}`.
  - Connects to Appium server at `http://127.0.0.1:4723`.
- `tearDownClass()`:
  - Terminates `plasmawindowed`, quits driver, stops auxiliary daemon.
- `tearDown()`:
  - On failure, captures screenshot + dumps page source to stderr.

### Dependencies
- Python stdlib: `unittest`, `subprocess`, `time`, etc.
- External libraries:
  - `appium` (`webdriver`, `AppiumOptions`, `AppiumBy`)
  - `selenium` (`ActionChains`, `Keys`, `WebDriverWait`, `NoSuchElementException`)
- Local helper module:
  - `desktoptest.name_has_owner`
  - `desktoptest.start_kactivitymanagerd`
- Runtime/system tools:
  - `plasmawindowed`
  - `kquitapp6`
  - Appium server (`127.0.0.1:4723`)
  - D-Bus-visible KDE apps/services (e.g., `plasma.emojier`)

### Integration role
Part of Plasma Desktop applet automation coverage. It exercises:
- Focus graph transitions across favorites grid, category list, app list, tab bar, and power/session controls.
- Search provider integration:
  - Calculator expression result rendering.
  - Application discovery/launch and process-owner verification (`org.kde.plasma.emojier`).

### Risks and fragility points
- Strong dependence on English UI strings (`"Search"`, `"Applications"`, `"Frequently Used"`, `"Session"`, `"Sleep"`, `"Emoji Selector"`), mitigated only partially by locale forcing.
- Accessibility tree selectors are structure-sensitive (XPath on `table_cell`, `list_item`, class-name literals like `"[list item | 80235]"`), likely brittle across UI refactors.
- Potential key action bug smell: `key_down(Keys.SHIFT)...key_up(Keys.ALT)` looks mismatched (ALT released though SHIFT pressed).
- Environment assumptions: installed Emoji Selector app, running Appium server, available KDE session tooling.
- Implicit wait + explicit waits mix can hide timing issues and produce flaky behavior.

### Study notes
- Test ordering is intentional via numeric prefixes (`test_1_`, `test_2_`, `test_3_`) and likely relied upon for predictable progression.
- `test_1_keyboard_navigation` is the highest-value behavioral contract: it documents expected directional-key semantics between Kickoff regions.
- Failure artifacts (`failed_test_shot_*`, `page_source`) are primary debugging entry points; keep them when triaging CI failures.

