# Research: sources/desktop/powerdevil/po/kk/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013278-8a384604f737`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/kk/kcm_powerdevilprofilesconfig.po`

- **Purpose**: Kazakh (`kk`) localization catalog for the PowerDevil KCM (System Settings module), especially profile configuration and advanced power settings UI.
- **Important symbols/configuration**:
  - Header shows `Language: kk`, `Plural-Forms: nplurals=1; plural=0;`.
  - Source anchors reference core models and QML views: `PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, `ui/GlobalConfig.qml`, `ui/ProfileConfig.qml`, `ui/DurationPromptDialog.qml`.
  - Many accelerator-bearing labels (`&Low level:`, `Cr&itical level:`), accessibility strings (`@accessible:name:*`), and pluralized duration units.
- **Dependencies**:
  - KDE i18n/gettext PO pipeline (`kde-format`, `msgctxt`, plural entries).
  - Runtime consumers are PowerDevil KCM QML/C++ components.
- **Integration role**:
  - Supplies translated text for battery thresholds, suspend/display behavior, power-profile switching, run-script triggers, and related-settings links.
- **Risks**:
  - Large number of empty `msgstr` entries means heavy fallback to English.
  - Old `PO-Revision-Date` (2011) vs recent `POT-Creation-Date` (2026-02-07) indicates substantial drift.
  - Some `#, fuzzy` entries are likely semantically stale.
  - Placeholder/accelerator correctness (`%1`, `%`, `&`, singular/plural units) is critical to avoid UI breakage.
- **Study notes**:
  - Prioritize translation of warnings, accessibility labels, and action labels first (high UX/safety impact).
  - Validate fuzzy and legacy `#~` history to avoid reusing outdated terminology.

---

## `sources/desktop/powerdevil/po/kk/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: Kazakh localization for Plasma’s battery/power applet (`org.kde.plasma.battery`) including tray text, inhibition controls, and power-profile UI.
- **Important symbols/configuration**:
  - QML references: `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `CompactRepresentation.qml`, `main.qml`.
  - Covers charging states, battery health, inhibition reasons, manual block/allow controls, profile modes (`Power Save`, `Balanced`, `Performance`), and tooltip/status lines.
  - Includes pluralized app-request messages and `%1` substitutions for percentages/time/app names.
- **Dependencies**:
  - KDE Plasma applet i18n integration and PowerDevil/Power Profiles backend state exposed to QML.
- **Integration role**:
  - User-facing status and controls in panel popup/tooltips; communicates safety/energy implications and app-level inhibition conflicts.
- **Risks**:
  - Many untranslated/fuzzy strings; key new features (battery health, inhibition wording, profile availability diagnostics) may remain English.
  - Accessibility text and regulation-sensitive wording (energy-consumption warnings) are partially untranslated, risking compliance/clarity issues.
  - Old `PO-Revision-Date` (2013) vs `POT-Creation-Date` (2026-05-22) suggests large untranslated delta.
- **Study notes**:
  - Highest-priority pass: inhibition states, failure/error strings, profile activation failures, and thermal/performance limitation messages.
  - Verify context-heavy strings that differ only by sleep vs locking to prevent mistranslation.

---

## `sources/desktop/powerdevil/po/kk/plasma_runner_powerdevil.po`

- **Purpose**: Kazakh localization for the PowerDevil KRunner plugin command keywords and action descriptions.
- **Important symbols/configuration**:
  - Source: `PowerDevilRunner.cpp`.
  - Keyword entries for `power`, `suspend`, `sleep`, `hibernate`, `hybrid sleep`, `screen brightness <percent value>`, `dim screen`.
  - Context notes enforce syntax constraints (placeholder at end, trailing spaces in some keywords).
- **Dependencies**:
  - KRunner query parser behavior; gettext catalog lookup for command labels/descriptions.
- **Integration role**:
  - Controls discoverability/usability of power commands in KRunner and descriptive text for actions like sleep/hibernate/brightness set.
- **Risks**:
  - Several keywords untranslated or left English; localized users may miss command discoverability.
  - Syntax-sensitive strings (trailing space, placeholder positioning) can break parsing if translated incorrectly.
  - Very old revision date (2010) vs POT 2025-11-17 implies outdated coverage.
- **Study notes**:
  - Treat keyword entries as partly technical tokens: translate only where runner supports localized triggers, preserve required spacing/placeholders.
  - Recheck fuzzy brightness strings (`Set Brightness to %1%`, keyword variants) for parser compatibility.

---

## `sources/desktop/powerdevil/po/kk/powerdevil.po`

- **Purpose**: Main Kazakh localization catalog for the PowerDevil daemon/core: notifications, shortcut labels, battery/AC events, and runtime power actions.
- **Important symbols/configuration**:
  - References multiple core modules: `powerdevilcore.cpp`, `powerdevilapp.cpp`, brightness agents, bundled actions (`dpms`, `handlebuttonevents`, `powerprofile`).
  - Includes global shortcut names, low/critical battery flows, countdown/action buttons (`Shut Down Now`, `Hibernate Now`, `Sleep Now`, `Cancel`), external device battery warnings, AC plug/unplug notifications.
  - Contains many obsolete `#~` historical strings showing evolution from older KDE4-era wording.
- **Dependencies**:
  - KDE Frameworks i18n + PowerDevil daemon event/notification pipeline.
  - Tight coupling to action IDs and notification UX in Plasma session.
- **Integration role**:
  - Primary localization surface for operational power-management behavior and user warnings across the desktop session.
- **Risks**:
  - Numerous fuzzy and untranslated current strings can degrade critical warning clarity.
  - Old PO revision (2013) vs POT 2026-04-28: significant drift in modern features/wording.
  - Safety-critical text (critical battery actions and timers) must be accurate; mistranslation can cause user misunderstanding of imminent suspend/shutdown.
- **Study notes**:
  - Prioritize critical-path strings: low/critical battery notifications, immediate action buttons, AC state transitions, shortcut names.
  - Audit `%1` placeholders and quoted device-name strings (`“%1”`) for formatting fidelity.


