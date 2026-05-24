# Research: sources/desktop/powerdevil/po/hu/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013269-00947b43576d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/hu/kcm_mobile_power.po`
- **Purpose:** Hungarian localization for the mobile PowerDevil KCM (battery info, screen timeout, suspend timing, device battery labels, power profile labels).
- **Important symbols/configuration:** Header metadata (`POT-Creation-Date: 2026-03-08`, `PO-Revision-Date: 2024-01-05`, `Plural-Forms: nplurals=2`). References map to `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML UI files.
- **Dependencies:** KDE i18n/gettext pipeline, Plasma Settings mobile power module, QML/C++ source string extraction.
- **Integration role:** Supplies runtime UI text for battery/device/power profile controls in the mobile settings panel.
- **Risks:** `Power Save`, `Balanced`, `Performance`, and “Power Profile” related entries are untranslated (`msgstr ""`), so users may see English mixed into Hungarian UI.
- **Study notes:** Obsolete entries (`#~`) show historical UI changes; useful for tracking naming migrations (Display→Screen, locking/sleep wording evolution).

## FILE: `sources/desktop/powerdevil/po/hu/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Hungarian localization for the full Power Management profiles configuration KCM (global thresholds, per-profile behavior, script hooks, brightness/dimming, sleep modes).
- **Important symbols/configuration:** Extensive `msgctxt` usage for accessibility and disambiguation; many pluralized time units in `DurationPromptDialog.qml`; one fuzzy entry at `ui/main.qml` (“Configure Advanced Settings…”).
- **Dependencies:** KDE KCM UI (QML + C++ models like `PowerButtonActionModel`, `SleepModeModel`, `PowerProfileModel`), gettext plural/context handling.
- **Integration role:** Provides most user-facing text for configuring AC/Battery/Low-battery profiles and critical battery actions.
- **Risks:** Fuzzy strings can ship with uncertain translation quality; long caution strings (including energy-consumption warnings) are policy-sensitive and must stay semantically exact.
- **Study notes:** File is structurally rich for reverse-mapping product behavior from strings alone (inactivity flow, lid-close exceptions, script run conditions, peripheral battery handling).

## FILE: `sources/desktop/powerdevil/po/hu/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Hungarian localization for the Plasma battery applet (status, battery health, inhibition controls, power profile status/messages, tray actions).
- **Important symbols/configuration:** Many accessibility-focused strings in `InhibitionItem.qml`; pluralized app-request messages; thermal/lap-detection profile constraints in `PowerProfileItem.qml`.
- **Dependencies:** Plasma applet QML components (`BatteryItem`, `InhibitionItem`, `PowerProfileItem`, `main.qml`) and PowerDevil backend state.
- **Integration role:** Drives tray/popup text for battery state, manual sleep/lock blocking, and app-driven inhibition/power-profile requests.
- **Risks:** Multiple `#, fuzzy` entries and at least one untranslated value (`Allow` has empty `msgstr`) can degrade UX and accessibility consistency.
- **Study notes:** Obsolete block is large; useful for understanding recent redesign from older inhibition phrasing to newer per-app allow/block workflow.

## FILE: `sources/desktop/powerdevil/po/hu/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Hungarian localization for the Brightness & Color applet (display/keyboard brightness, Night Light, Dark Mode toggle, keyboard color).
- **Important symbols/configuration:** Status taxonomy in `NightLightItem.qml` (suspended/unavailable/phase transitions); title/action strings in `main.qml` and popup sections.
- **Dependencies:** Plasma Workspace brightness/color applet QML and KDE i18n contexts.
- **Integration role:** Supplies tray and popup text for brightness, night light scheduling transitions, and theme-related controls.
- **Risks:** Untranslated entries remain (`Dark Mode`, `Switch to %1`, `Theme`), causing partial English UI in Hungarian locale.
- **Study notes:** Good file to study how user-facing status messaging is split between concise tray text and more descriptive popup labels.

## FILE: `sources/desktop/powerdevil/po/hu/plasma_runner_powerdevil.po`
- **Purpose:** Hungarian localization for the PowerDevil KRunner plugin (keywords and action/result strings for suspend/hibernate/brightness commands).
- **Important symbols/configuration:** Keyword strings are functional triggers (`power`, `sleep`, `screen brightness <percent value>`, plus variants with required trailing spaces); command descriptions and action labels are included.
- **Dependencies:** KRunner query matching behavior, PowerDevil runner implementation (`PowerDevilRunner.cpp`), gettext context handling.
- **Integration role:** Enables localized command discovery/execution in KRunner for power and brightness actions.
- **Risks:** Translating trigger keywords can impact discoverability if users expect English commands; trailing-space keyword entries are fragile and must remain exact.
- **Study notes:** Obsolete entries indicate removed runner capabilities (older power profile/governor commands), useful for feature timeline analysis.

## FILE: `sources/desktop/powerdevil/po/hu/powerdevil.po`
- **Purpose:** Core Hungarian localization for PowerDevil daemon messages: shortcuts, notifications, low/critical battery alerts, power-source transitions, and device-specific battery warnings.
- **Important symbols/configuration:** Covers many backend modules (`actions/bundled/*`, `powerdevilcore.cpp`, brightness agents). Includes actionable notification buttons (`Shut Down Now`, `Sleep Now`, `Cancel`).
- **Dependencies:** PowerDevil daemon, KDE notification/action framework, global shortcut registration, hardware state providers.
- **Integration role:** Main translation surface for runtime daemon behavior and critical user safety messaging around battery and sleep/shutdown decisions.
- **Risks:** At least one currently active string has empty translation (`The battery in “%1” is running low.`), and some entries are fuzzy, which can lead to mixed-language critical alerts.
- **Study notes:** Large obsolete history captures migration from older KDE4-era wording and features; valuable for compatibility and terminology drift studies.

