# Research: sources/desktop/powerdevil/po/cs/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013243-b3c3c95d4991`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/cs/kcm_mobile_power.po`
- **Purpose:** Czech localization for the mobile-oriented PowerDevil KCM (battery info, device list, screen timeout/suspend controls, power profile selector).
- **Important symbols/configuration:** `msgctxt` used for profile combo labels and formatted placeholders (`%1 %`, `%1%`, `%1 %2`); header defines Czech plural rules (`nplurals=3`).
- **Dependencies:** Strings are sourced from `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML UI (`ui/BatteryPage.qml`, `ui/main.qml`, `ui/Graph.qml`); consumed by KDE i18n/gettext runtime.
- **Integration role:** Provides localized UI text for battery status/details and quick power behavior controls in Plasma settings/mobile shell.
- **Risks:** Low; appears largely complete. Main risk is terminology consistency with other power-related catalogs (e.g., “Power Save”, “Suspend” variants).
- **Study notes:** Good reference for battery technology/device-type vocabulary and `%` formatting conventions in QML-facing strings.

## `sources/desktop/powerdevil/po/cs/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Czech localization for advanced PowerDevil profile configuration KCM (AC/Battery/Low Battery policies, sleep modes, brightness, scripts, charge limits).
- **Important symbols/configuration:** Heavy use of `msgctxt` for accessibility labels, warnings, and action semantics; extensive pluralized duration units; includes `Custom…` and per-state script trigger text.
- **Dependencies:** Backed by C++ models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`) plus large QML surface (`GlobalConfig.qml`, `ProfileConfig.qml`, etc.).
- **Integration role:** Text layer for the most policy-heavy power settings UI; directly affects comprehensibility of safety/energy-impact warnings and automation behavior.
- **Risks:** Multiple untranslated `msgstr ""` entries and one `#, fuzzy` entry; POT date (2026-02-07) is newer than many translated/new strings. This can degrade UX and accessibility text quality in Czech.
- **Study notes:** Prioritize review of empty/fuzzy entries in `GlobalConfig.qml`/`ProfileConfig.qml`, especially warnings and accessible-name strings.

## `sources/desktop/powerdevil/po/cs/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Czech localization for Plasma battery applet (status lines, inhibition controls, power profile controls, errors/tooltips).
- **Important symbols/configuration:** Includes inhibition-state messaging variants (manual block, app block, allow/unblock), pluralized app-request lines, profile mode labels, and accessibility-only status text.
- **Dependencies:** QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`); integrates with PowerDevil and profile backends.
- **Integration role:** User-facing runtime status/controls in panel applet; key for daily power-state visibility and quick interventions.
- **Risks:** PO revision is old relative to POT (`2024-08-30` vs `2026-05-22`), with fuzzy and empty translations in newly added inhibition/accessibility strings; risk of mixed-language UI.
- **Study notes:** Audit untranslated strings around inhibition and profile availability (`Automatic`, TLP/power-profiles-daemon hints), since they carry operational guidance.

## `sources/desktop/powerdevil/po/cs/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Czech localization for Plasma Brightness & Color applet (display brightness, keyboard backlight/color, Night Light, Dark Mode toggle).
- **Important symbols/configuration:** Status taxonomy for Night Light phases/states; placeholders `%1%`, `%1K`, and scheduled/transition time strings.
- **Dependencies:** QML files (`BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`); tied to display/backlight/Night Light services.
- **Integration role:** Controls and status feedback for brightness/color pipeline in the panel applet.
- **Risks:** Several untranslated/fuzzy entries (notably Dark Mode and Night Light scheduling/status strings), plus older PO revision vs newer POT.
- **Study notes:** Verify terminology consistency for “Night Light”, transitions, and “Configure…” actions to avoid mixed Czech/English states in quick settings.

## `sources/desktop/powerdevil/po/cs/plasma_runner_powerdevil.po`
- **Purpose:** Czech localization for KRunner PowerDevil runner commands (sleep/hibernate/hybrid and brightness command discovery/actions).
- **Important symbols/configuration:** Keyword-sensitive strings (`power`, `sleep`, `screen brightness `, `dim screen `); trailing-space contexts are intentional for parser matching; includes command description/help text.
- **Dependencies:** `PowerDevilRunner.cpp` command matcher and action provider; KRunner query pipeline.
- **Integration role:** Enables localized discoverability/wording for power commands in launcher search.
- **Risks:** Some newer strings remain untranslated (`msgstr ""`), which can reduce clarity; keyword translation quality can affect command discoverability if users search in Czech.
- **Study notes:** Treat keyword entries as behavioral config, not just display text; preserve placeholders and trailing spaces exactly.

## `sources/desktop/powerdevil/po/cs/powerdevil.po`
- **Purpose:** Main Czech catalog for PowerDevil daemon/core notifications, shortcut names, device labels, low/critical battery warnings, and app metadata.
- **Important symbols/configuration:** Global shortcut/action labels, critical-battery countdown actions, device-specific battery alerts, activity-policy inhibition notices; includes translator metadata and obsolete history entries.
- **Dependencies:** Wide C++ surface (`powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled actions, brightness agents/controllers); feeds desktop notifications and shortcut UI.
- **Integration role:** Central localization for daemon-level behavior/messages seen across Plasma (notifications, shutdown/suspend prompts, hardware events).
- **Risks:** Contains fuzzy/untranslated entries (e.g., some newer notification text such as AC-running status), which may cause mixed-language critical warnings.
- **Study notes:** High-priority review area because these strings are safety/urgency-facing (critical battery actions, power-cord guidance, suspend/hibernate prompts).

