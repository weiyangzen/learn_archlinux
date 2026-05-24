# Research: sources/desktop/powerdevil/po/hi/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013265-c4ae140573bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/powerdevil/po/hi/kcm_mobile_power.po`

- **Purpose**: Hindi localization catalog for the **mobile power KCM** (battery info, screen timeout controls, suspend timing, power profile labels) used by Plasma Mobile power settings UI.
- **Important symbols/config**:
  - PO header ties domain to `plasma-mobile`; `POT-Creation-Date: 2026-03-08`.
  - References indicate source surfaces: `mobilepower.cpp`, `PowerProfileModel.cpp`, `ui/BatteryPage.qml`, `ui/Graph.qml`, `ui/main.qml`.
  - Includes translator context (`msgctxt`) for ambiguous strings like power profiles and `%1%` formatting.
- **Dependencies**:
  - KDE i18n/gettext pipeline (`kde-format`, PO tooling).
  - Runtime QML/C++ components in PowerDevil mobile KCM that look up these keys.
- **Integration role**: Provides localized text for battery device typing, charging states, technology names, and timeout options shown in mobile settings.
- **Risks**:
  - Nearly all `msgstr` entries are empty, so Hindi UI will mostly fall back to source language.
  - Context-sensitive strings (`%1 %`, `%1%`, “(Charging)”) are formatting-critical; incorrect translation later can break readability.
- **Study notes**:
  - Good file to map mobile KCM UX surface area quickly from message IDs alone.
  - Cross-check with corresponding POT/English catalogs before translation completion.

---

### `sources/desktop/powerdevil/po/hi/kcm_powerdevilprofilesconfig.po`

- **Purpose**: Hindi localization for the **desktop Power Management profiles KCM** (AC/Battery/Low-battery profiles, suspend behavior, brightness, charge limits, automation scripts).
- **Important symbols/config**:
  - Header: `Project-Id-Version: powerdevil`, `POT-Creation-Date: 2026-02-07`.
  - Strongly structured by UI modules: `GlobalConfig.qml`, `ProfileConfig.qml`, `DurationPromptDialog.qml`, `RunScriptEdit.qml`, `TimeDurationComboBox.qml`.
  - Contains many pluralized units (`second(s)`, `day(s)`, etc.) and accessibility strings (`@accessible:name`).
- **Dependencies**:
  - KDE translation system with plural handling (`nplurals=2`).
  - PowerDevil KCM logic models (`PowerButtonActionModel`, `PowerProfileModel`, `SleepModeModel`) that populate comboboxes and warnings.
- **Integration role**: Main localization layer for advanced policy configuration (critical actions, dim/off timers, lid/power-button actions, script hooks).
- **Risks**:
  - `msgstr` appears entirely empty; large untranslated surface including safety-critical battery warnings.
  - High density of length-sensitive labels (“caution: watch for string length”) can cause UI truncation once translated.
  - Accessibility text untranslated -> degraded screen-reader UX in Hindi locale.
- **Study notes**:
  - This file is effectively a spec of all configurable policy knobs in modern PowerDevil KCM.
  - Prioritize translation of critical-battery and action-selection strings first for user safety clarity.

---

### `sources/desktop/powerdevil/po/hi/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: Hindi localization for the **Plasma battery applet** (status, inhibition controls, power profile status, menu actions, notifications).
- **Important symbols/config**:
  - Header is old (`PO-Revision-Date: 2021-08-13`) while POT is recent (`2026-05-22`) -> clear drift.
  - Mix of translated, fuzzy, and empty entries; many new inhibition/accessibility phrases introduced.
  - Contains active strings plus many obsolete (`#~`) historical entries.
- **Dependencies**:
  - QML components: `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `CompactRepresentation.qml`, `main.qml`.
  - Interaction with PowerDevil inhibition APIs and power profile daemon state reflected through text.
- **Integration role**: User-facing battery tray UI text, including critical interactions (“Unblock/Allow”, mode requests, Night/Power status wording in tooltip/popup).
- **Risks**:
  - Fuzzy and stale translations can miscommunicate control semantics (especially “block/unblock” sleep/screen-lock behavior).
  - Inconsistent terminology (older “Power Management” wording vs newer “Power & Battery”) may confuse users.
  - Obsolete entries increase maintenance noise and review overhead.
- **Study notes**:
  - High-value file for QA because it affects quick actions in system tray.
  - Review fuzzy entries first; they likely changed intent between old and new upstream strings.

---

### `sources/desktop/powerdevil/po/hi/plasma_applet_org.kde.plasma.brightness.po`

- **Purpose**: Hindi localization for **Brightness & Color applet** (display brightness, keyboard backlight/color, dark mode toggle, Night Light status/control).
- **Important symbols/config**:
  - Header: `POT-Creation-Date: 2026-01-18`; `PO-Revision-Date: 2024-12-15`.
  - Coverage includes status phase strings for Night Light (“Morning Transition”, “Night”, scheduled/completion times).
  - Includes accessibility/action contexts for buttons and menu entries.
- **Dependencies**:
  - QML modules: `BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`.
  - Depends on display, keyboard backlight, color temperature, and theme-control backends for runtime state labels.
- **Integration role**: Localized strings for the unified brightness/color popup and tooltip status text in the system tray.
- **Risks**:
  - Entries shown are all empty `msgstr`; Hindi users likely see source language for all brightness/night-light controls.
  - Time/temperature placeholder strings (`%1`, `%1K`) require careful translation to avoid malformed status text.
- **Study notes**:
  - Useful to infer the full feature scope of the modern brightness applet (now includes theme and keyboard color, not just luminance).
  - Prioritize actionable strings (“Suspend”, “Configure…”, status summaries) for quickest UX gain.

---

### `sources/desktop/powerdevil/po/hi/plasma_runner_powerdevil.po`

- **Purpose**: Hindi localization for **KRunner PowerDevil runner** commands (sleep/hibernate/hybrid sleep, dim screen, set brightness via query).
- **Important symbols/config**:
  - Header is old (`PO-Revision-Date: 2021-07-01`) vs POT `2025-11-17`.
  - Contains keyword translations with strict matching semantics (`power`, `sleep`, `screen brightness <percent value>`, trailing-space variants).
  - Includes descriptive runner metadata and action labels (`Set Brightness to %1%`, `Suspend to RAM`).
- **Dependencies**:
  - `PowerDevilRunner.cpp` command parser and matcher.
  - KRunner keyword/token matching behavior; localization affects discoverability and invocation.
- **Integration role**: Enables localized command vocabulary for launching power actions from KRunner.
- **Risks**:
  - Untranslated keywords (e.g., `power`, `hybrid sleep`) reduce usability for Hindi query terms.
  - Keyword formatting constraints (placeholders/trailing spaces) are brittle; incorrect translation can break matching.
- **Study notes**:
  - Distinguish between **displayed action labels** and **search keywords**; both are translated but have different correctness criteria.
  - Regression-test localized command triggering after edits.

---

### `sources/desktop/powerdevil/po/hi/powerdevil.po`

- **Purpose**: Core Hindi localization for the **PowerDevil daemon/system component** (notifications, global shortcut names, device battery alerts, app metadata/credits).
- **Important symbols/config**:
  - Header is significantly stale (`PO-Revision-Date: 2021-07-10`) vs POT `2026-04-28`.
  - References span daemon internals and bundled actions: `powerdevilcore.cpp`, `powerdevilapp.cpp`, `actions/bundled/*`, `controllers/*`, `powerdevilscreenbrightnessagent.cpp`.
  - Contains many safety/critical notification texts (“Battery Critical”, timed shutdown/hibernate/sleep prompts, “Cancel” action).
- **Dependencies**:
  - PowerDevil runtime notification system and shortcut registration.
  - Hardware/state providers (AC plug events, battery levels, peripheral battery reports).
  - KDE i18n stack for runtime message formatting.
- **Integration role**: Localization backbone for daemon-level UX and system notifications seen outside specific applets/KCMs.
- **Risks**:
  - Large untranslated/fuzzy portion in high-impact warnings can affect user response to low/critical battery events.
  - Outdated translator metadata and long obsolete tail (`#~`) suggest backlog and potential terminology drift.
  - Critical-action wording must remain unambiguous across sleep/hibernate/shutdown to avoid user error.
- **Study notes**:
  - This is the highest operational-risk catalog in the group due to safety-critical messaging.
  - Prioritize review of timed critical-battery prompts, AC/Battery state change notices, and shortcut labels.

