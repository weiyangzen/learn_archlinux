# Research: sources/desktop/powerdevil/po/sl/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013311-7f732d9bf2aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/sl/kcm_mobile_power.po`
- **Purpose:** Slovenian localization for the mobile-focused PowerDevil KCM (`plasma-settings` side), covering battery info UI, timeout choices, device battery type labels, and power profile labels.
- **Important symbols/config:** Header metadata (`POT-Creation-Date: 2026-03-08`, `Language: sl`, Slovenian `Plural-Forms` with 4 forms). Uses many `msgctxt` markers for disambiguation (e.g., power profile combobox, `%1%` formats).
- **Dependencies:** Source strings come from `mobilepower.cpp`, `PowerProfileModel.cpp`, and QML files (`ui/BatteryPage.qml`, `ui/Graph.qml`, `ui/main.qml`).
- **Integration role:** Feeds runtime i18n for mobile battery/power settings UI in KDE/Plasma; ties C++ models + QML presentation to Slovenian text.
- **Risks:** Mixed style consistency risks (e.g., “Informacija” vs potentially more natural plural forms), and placeholder-sensitive strings (`%1`, `%1%`) can break UI meaning if altered.
- **Study notes:** Obsolete entries (`#~`) show prior wording/history; useful for migration diffs and detecting renamed UI concepts.

## `sources/desktop/powerdevil/po/sl/kcm_powerdevilprofilesconfig.po`
- **Purpose:** Slovenian localization for the advanced power profiles configuration KCM (AC/Battery/Low Battery behavior, suspend modes, brightness timers, script hooks, charge limits).
- **Important symbols/config:** Extensive `msgctxt` for accessibility and UI semantics (`@label`, `@info:status`, `@accessible:name`), pluralized duration units, and “Custom…” options.
- **Dependencies:** Strings map to C++ models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`, `PowerKCM`) plus QML config pages (`GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, etc.).
- **Integration role:** Localizes the primary policy-editing surfaces that drive PowerDevil profile behavior and user-facing warnings/compliance text.
- **Risks:** High placeholder/plural complexity (`msgid_plural`, `%1`) increases regression risk; mistranslation can alter safety messaging (critical battery actions) or accessibility cues.
- **Study notes:** Contains explicit unsupported-action warnings, indicating runtime capability checks in backend; old `#~` entries reveal iterative redesign of inactivity/script UX.

## `sources/desktop/powerdevil/po/sl/plasma_applet_org.kde.plasma.battery.po`
- **Purpose:** Slovenian localization for Plasma Battery applet UI: battery states, health, inhibition controls, power profile switching, and tray/status messages.
- **Important symbols/config:** Rich contextual strings for accessibility and policy language (manual blocking of sleep/lock, app inhibition reasons, profile activation failures). Includes plural app-request messages.
- **Dependencies:** QML components (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `CompactRepresentation.qml`, `main.qml`), plus backend-provided states/reasons.
- **Integration role:** User-facing operational layer for live power state control in Plasma shell (status icon, popup controls, quick actions).
- **Risks:** Regulatory/safety phrasing appears explicit (energy-consumption warning), so wording drift is risky; inhibition strings are nuanced and easy to mistranslate semantically.
- **Study notes:** Applet bridges both battery telemetry and policy overrides; obsolete strings document evolution from simpler block/unblock UX to richer per-app control language.

## `sources/desktop/powerdevil/po/sl/plasma_applet_org.kde.plasma.brightness.po`
- **Purpose:** Slovenian localization for Brightness & Color applet (display brightness, keyboard backlight/color, dark mode toggle, Night Light status/control).
- **Important symbols/config:** Status-phase vocabulary for Night Light (`Morning Transition`, `Evening Transition`, scheduled/completion times), brightness percent placeholders, and short labels (“Off/Low/Medium/High/On”).
- **Dependencies:** QML files (`BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `KeyboardColorItem.qml`, `PopupDialog.qml`, `main.qml`).
- **Integration role:** Provides translated strings for quick settings related to luminance/color behavior integrated in Plasma panel.
- **Risks:** Temporal/status strings are state-machine driven; incorrect translation can invert user understanding (scheduled vs active transitions). `%1`/`%1K` placeholders must remain intact.
- **Study notes:** This catalog is smaller but state-dense; good candidate for focused QA with simulated Night Light phases.

## `sources/desktop/powerdevil/po/sl/plasma_runner_powerdevil.po`
- **Purpose:** Slovenian localization for PowerDevil KRunner plugin, including trigger keywords and action descriptions for suspend/hibernate/brightness commands.
- **Important symbols/config:** Keyword-sensitive entries (`power`, `suspend`, `screen brightness ` with trailing space), command pattern placeholder (`<percent value>`), and action titles like “Set Brightness to %1%”.
- **Dependencies:** `PowerDevilRunner.cpp` command parser/matcher and KRunner infrastructure.
- **Integration role:** Enables localized natural-language command discovery/execution from launcher/search interface.
- **Risks:** Keywords are functional, not just decorative; translation mistakes (or removing required trailing spaces) can break matching behavior. Marked context notes are critical.
- **Study notes:** Presence of deprecated `#~` power-profile runner strings suggests scope reduction or feature split in recent versions.

## `sources/desktop/powerdevil/po/sl/powerdevil.po`
- **Purpose:** Core Slovenian localization for PowerDevil daemon/service messages: global shortcuts, notifications, battery warnings, power-source transitions, and app metadata/credits.
- **Important symbols/config:** Includes translator metadata plus many runtime notifications and actionable buttons (`Shut Down Now`, `Hibernate Now`, `Cancel`). Uses percent placeholders and device-name placeholders.
- **Dependencies:** Core C++ components (`powerdevilcore.cpp`, `powerdevilapp.cpp`, brightness controllers/agents, bundled actions like `dpms`, `handlebuttonevents`, `powerprofile`).
- **Integration role:** Central message catalog for daemon-level UX across notifications, shortcut naming, and policy transitions used system-wide.
- **Risks:** Critical-path safety text (low/critical battery countdown actions) must be exact; mistranslation can cause user action delays. Placeholder integrity (`%1`, `%2`) is essential for device-specific alerts.
- **Study notes:** Large `#~` history captures major architectural and wording transitions; useful for tracing removed features and compatibility behavior over PowerDevil generations.

