# Research: sources/desktop/plasma-desktop/appiumtests/kcms/kcm_plasmasearch_test.py

Source group: `group-011735-8c823b8965bf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/appiumtests/kcms/CMakeLists.txt`

**Purpose**
Defines three CTest entries for KCM Appium UI tests (`kcm_kded`, `kcm_keys`, `kcm_plasmasearch`) run through `selenium-webdriver-at-spi-run`.

**Important Symbols / Config**
- `add_test(NAME ... COMMAND selenium-webdriver-at-spi-run <script>)`
- Per-test `TIMEOUT 120`.
- Environment-heavy setup for `kcm_keys_test`:
  - `LC_ALL=en_US.UTF-8`
  - `TEST_WITH_KWIN_WAYLAND=0`
  - `USE_CUSTOM_BUS=1`
  - `KGLOBALACCELD_PATH`, `KACTIVITYMANAGERD_PATH` from `KDE_INSTALL_FULL_LIBEXECDIR`

**Dependencies**
- CTest + CMake test infrastructure
- `selenium-webdriver-at-spi-run`
- Python test scripts in same directory
- KDE runtime binaries exported via env vars for `kcm_keys_test`

**Integration Role**
Acts as the CI/test harness entrypoint connecting Plasma Desktop’s KCM UI tests into the build/test pipeline with deterministic env constraints.

**Risks**
- Hardcoded timeout may be tight on slower CI.
- Env mismatch (locale, daemon paths, bus setup) can create false negatives.
- Coverage asymmetry: `kcm_plasmasearch_test` has fewer env guards than others.

**Study Notes**
- This file is the canonical map of which KCM UI tests are active.
- `kcm_keys_test` explicitly encodes X11/non-Wayland assumptions; this is a key portability signal.

---

## `sources/desktop/plasma-desktop/appiumtests/kcms/kcm_kded_test.py`

**Purpose**
End-to-end UI test for hidden `kcm_kded` behavior: starting/stopping a service module and toggling autoload persistence.

**Important Symbols / Config**
- Constants: `KDE_VERSION = 6`, `KCM_ID = "kcm_kded"`.
- Helper: `loadedModules(session_bus)` calls D-Bus method `loadedModules` on `org.kde.kded6`.
- `setUpClass`:
  - launches `kcmshell6 kcm_kded` via Appium.
  - injects env (`LC_ALL`, `QT_LOGGING_RULES`, conditional `QT_FATAL_WARNINGS=1`).
  - starts daemon with `start_kded()`.
- Tests:
  - `test_0_start_stop_service`: validates UI state and D-Bus module list contains/omits `plasma_accentcolor_service`.
  - `test_1_toggle_automatically_loading_service`: verifies `kded5rc` `autoload` key via `kreadconfig6`.
- Teardown:
  - clicks `Cancel`, `kquitapp6 kded6`, quits driver.
  - screenshots on failure.

**Dependencies**
- Appium + Selenium EC/WebDriverWait
- PyGObject (`Gio`, `GLib`) for D-Bus
- KDE CLI tools: `kquitapp6`, `kreadconfig6`
- Local helper module `desktoptest.start_kded`

**Integration Role**
Provides regression protection for a less-visible KCM and ties UI actions to real daemon/config state, not just widget presence.

**Risks**
- Uses `"kded5rc"` while testing KDE 6; may be intentional legacy naming but is a maintenance hazard.
- Teardown relies on finding a `Cancel` button; UI text/accessibility changes can strand processes.
- Conditional `QT_FATAL_WARNINGS` behavior depends on CI env vars, producing environment-specific outcomes.

**Study Notes**
- Strong pattern: cross-validating UI with D-Bus and config file side effects.
- `USE_CUSTOM_BUS=1` assertion indicates expectation of isolated session bus in test harness.

---

## `sources/desktop/plasma-desktop/appiumtests/kcms/kcm_keys_test.py`

**Purpose**
Functional UI and persistence test for `kcm_keys`, including reading existing shortcuts, editing custom shortcuts, and creating/removing command-based shortcuts.

**Important Symbols / Config**
- Constants: `KDE_VERSION = 6`, `KCM_ID = "kcm_keys"`, `KGLOBALACCELD_PATH` from env fallback.
- Pre-start daemons in `setUpClass`:
  - starts `kglobalacceld` if D-Bus name absent.
  - starts `kactivitymanagerd` via helper.
- Appium env: locale + Qt logging + conditional fatal warnings.
- `test_1_application_shortcuts`:
  - verifies KRunner and Emoji Selector rows.
  - adds/removes custom shortcut (`Ctrl+.` via `xdotool`) and validates `kglobalshortcutsrc`.
- `test_2_add_new`:
  - opens “Add New” flow (mouse-click workaround using element rect + DPI scaling).
  - creates command desktop entry (`net.local.echo.desktop`), assigns shortcut, validates:
    - `_launch` in `kglobalshortcutsrc`
    - generated desktop file fields (`Exec`, `X-KDE-GlobalAccel-CommandShortcut`)
  - removes shortcut and command; confirms file deletion after apply.
- Main guards:
  - `LC_ALL` must be `en_US.UTF-8`
  - `TEST_WITH_KWIN_WAYLAND=0` (explicitly states Wayland does not update `kglobalshortcutsrc`)

**Dependencies**
- Appium/Selenium
- `desktoptest.name_has_owner`, `desktoptest.start_kactivitymanagerd`
- External tools: `xdotool`, `xrdb`, `kreadconfig6`, `kquitapp6`, ImageMagick `import`
- GLib for user data dir/file inspection

**Integration Role**
High-value integration test spanning UI, KDE daemon lifecycle, D-Bus ownership, shortcut config persistence, and generated desktop entry lifecycle.

**Risks**
- Strong X11 dependence (`xdotool`, `xrdb`, explicit Wayland exclusion); limits backend coverage.
- Accessibility-name selectors are brittle against i18n/text changes.
- Timing fragility (`time.sleep(1)` and short waits) can cause flaky CI.
- Teardown uses `kill()` for `kactivitymanagerd` (non-graceful shutdown).

**Study Notes**
- This is the most system-coupled test in the set; failures may indicate infra/tooling drift, not only KCM regressions.
- Explicit daemon-path envs in CMake are critical for reproducibility.

---

## `sources/desktop/plasma-desktop/appiumtests/kcms/kcm_plasmasearch_test.py`

**Purpose**
Smoke test for `kcm_plasmasearch` ensuring plugin list loads (referencing a historical bug).

**Important Symbols / Config**
- Constants: `KDE_VERSION = 6`, `KCM_ID = "kcm_plasmasearch"`.
- Minimal Appium setup: launches `kcmshell6 kcm_plasmasearch`, implicit timeout 10s.
- `test_0_open` asserts presence of expected UI strings (`Configure KRunner…`, `Applications`, `Remove from favorites`, `File Search`).

**Dependencies**
- Appium + Selenium locator layer
- Accessible UI text in the KCM

**Integration Role**
Low-cost sentinel test for KCM load/content regressions, especially plugin list population issues.

**Risks**
- Pure presence checks; does not validate behavior/state transitions.
- Text-based selectors are brittle under copy or localization changes.
- No explicit environment normalization (locale/backend), unlike other tests.

**Study Notes**
- Best viewed as a guardrail smoke test; deeper plugin/config behavior is out of scope here.
- If this starts flaking, compare env normalization with `kcm_kded_test`/`kcm_keys_test` patterns.

