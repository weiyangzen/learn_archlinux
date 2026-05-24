# Research: sources/desktop/powerdevil/po/sk/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013310-7927241cb33f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/sk/kcm_mobile_power.po`
- **Purpose:** Slovak localization for the mobile/battery KCM UI (battery info, charge states, device types, screen timeout/profile controls).
- **Important symbols/config:** Standard PO header (`Language: sk`, Slovak plural rule with 3 forms), many `msgctxt` entries for disambiguation, `%1` placeholders and percent formatting (`%1%`, `%1 %`).
- **Dependencies:** Strings are consumed by `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML pages (`ui/BatteryPage.qml`, `ui/main.qml`, `ui/Graph.qml`); relies on KDE i18n/gettext pipeline.
- **Integration role:** Supplies user-facing text for PowerDevil’s mobile-oriented settings pane and battery detail screens.
- **Risks:** `PO-Revision-Date` (2023-07-26) is older than `POT-Creation-Date` (2026-03-08), so newer source strings may be missing/outdated; several obsolete/fuzzy entries indicate churn history.
- **Study notes:** Review wording consistency for power-profile label grammar and ensure old fuzzy entries are not reintroduced during merges.

## `sources/desktop/powerdevil/po/sk/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Slovak localization for the main Power Management profiles/configuration KCM, including advanced settings, battery thresholds, sleep modes, and automation scripts.
- **Important symbols/config:** Heavy use of context tags (`@label`, `@info`, `@accessible`), pluralized time units (ms→years), and multiple `%1` placeholders in dynamic UI labels.
- **Dependencies:** Backed by C++ models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`, `PowerKCM`) and many QML files (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, `RunScriptEdit.qml`).
- **Integration role:** Core localization layer for almost all configurable power policy UX in System Settings.
- **Risks:** High placeholder/context density increases regression risk if translators alter token order incorrectly; source POT is 2026 while translation revision is 2024, suggesting partial lag; visible spelling issues exist in some strings (e.g., malformed Slovak forms in “Run after %1 second” variants).
- **Study notes:** Prioritize QA on accessibility strings and custom-duration flows; verify all `%1`-based strings render naturally in Slovak for both singular/plural.

## `sources/desktop/powerdevil/po/sk/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Slovak localization for the Plasma battery/power applet (status text, inhibition controls, power profile messaging, tray/menu actions).
- **Important symbols/config:** Mix of status strings, app-inhibition explanatory templates, and plural messages for app requests; strong use of contextual comments to preserve short/accessible variants.
- **Dependencies:** QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`, `CompactRepresentation.qml`) in the battery applet.
- **Integration role:** Directly affects daily tray UX: battery state narration, middle-click behavior hints, and performance/power-save request visibility.
- **Risks:** Several strings remain untranslated in English (e.g., “Estimating…”, multiple accessible-only inhibition lines, one plural form for performance request), causing mixed-language UI; translation date (2023-12-02) trails POT (2026-05-22).
- **Study notes:** This file should be a priority for localization completeness checks, especially accessibility-only strings and plural branches.

## `sources/desktop/powerdevil/po/sk/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Slovak localization for the Brightness & Color applet (display/keyboard brightness, Night Light, dark mode toggles).
- **Important symbols/config:** Compact status vocabulary (`Off/Low/Medium/High/On`), `%1%` and `%1K` placeholders, transition-time status messages using `%1`.
- **Dependencies:** QML units (`BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`).
- **Integration role:** Provides localized text for quick settings popup and tray status around brightness/night-color behavior.
- **Risks:** Revision (2023-12-09) is older than POT (2026-01-18), so newer feature strings may be untranslated; some Slovak phrasing appears awkward in status lines (grammatical polish risk).
- **Study notes:** Validate UX clarity for scheduled transition messages and ensure terminology consistency with the battery applet.

## `sources/desktop/powerdevil/po/sk/plasma_runner_powerdevil.po`
- **Purpose:** Slovak localization for PowerDevil’s KRunner plugin keywords/actions (sleep/hibernate/brightness commands).
- **Important symbols/config:** Critical keyword strings (`power`, `sleep`, `hibernate`, `screen brightness `) including trailing-space-sensitive entries and placeholder forms (`<percent value>`, `%1%`).
- **Dependencies:** `PowerDevilRunner.cpp`; tightly coupled to command matching logic in KRunner.
- **Integration role:** Enables discoverability/execution of power actions from launcher search in Slovak locale.
- **Risks:** Keyword translation quality directly affects command matching; some keywords are misspelled/non-diacritic forms, which may be intentional for typing convenience but can reduce linguistic consistency; POT (2025-11-17) newer than PO (2023-12-02).
- **Study notes:** Test runtime matching for all translated trigger words, especially trailing-space variants and parameterized brightness commands.

## `sources/desktop/powerdevil/po/sk/powerdevil.po`
- **Purpose:** Primary Slovak localization for the PowerDevil daemon/service layer: notifications, shortcut names, battery warnings, AC/battery transitions, and critical-action prompts.
- **Important symbols/config:** Large shared message catalog with action contexts (`@action:inmenu`, `@action:button`), device-name placeholders (`%1 %2`, `%1% Remaining`), and notification text sequences for timed critical battery actions.
- **Dependencies:** Used across daemon C++ sources (`powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled actions, brightness agents/controllers).
- **Integration role:** Backbone localization for runtime notifications and global shortcuts, not just settings UI.
- **Risks:** PO revision (2023-11-11) predates POT (2026-04-28), so likely drift in newly added runtime messages; this file has high blast radius because it touches warnings and shutdown/sleep prompts.
- **Study notes:** Regression-test critical battery workflows and shortcut labels after updates; ensure placeholder safety in user-facing emergency notifications.

