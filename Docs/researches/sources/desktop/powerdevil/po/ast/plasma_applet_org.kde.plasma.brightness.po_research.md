# Research: sources/desktop/powerdevil/po/ast/plasma_applet_org.kde.plasma.brightness.po

Source group: `group-013232-c14a8bad288e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/ast/kcm_mobile_power.po`

- **Purpose:** Asturian (`ast`) localization catalog for Plasma Mobile power KCM UI (battery info page, device list, screen timeout/suspend settings, power profile selector).
- **Important symbols/configuration:** PO header defines `Plural-Forms: nplurals=2; plural=n != 1;`; source anchors include `mobilepower.cpp`, `PowerProfileModel.cpp`, `ui/BatteryPage.qml`, `ui/main.qml`.
- **Dependencies:** Consumes strings emitted by KDE i18n in C++/QML (`kde-format`, `msgctxt` for disambiguation); tied to Plasma Mobile/powerdevil build-time l10n pipeline.
- **Integration role:** Provides runtime translations for labels/status values like charge state, battery technology, and timeout presets in mobile power settings.
- **Risks:** Many `msgstr` entries are empty, so UI will partially fall back to source language; mixed completion can degrade UX consistency.
- **Study notes:** Context-rich entries (`msgctxt`) are critical (e.g., power profile combobox vs generic wording); keep `%1` placeholder and percent-format entries exact.

## FILE: `sources/desktop/powerdevil/po/ast/kcm_powerdevilprofilesconfig.po`

- **Purpose:** Asturian translations for desktop Power Management KCM profile/advanced settings (AC/Battery/Low Battery behavior, suspend modes, brightness, scripts, battery thresholds).
- **Important symbols/configuration:** Extensive `msgctxt` usage for accessibility and UI semantics (`@label`, `@info:status`, `@accessible:name`); pluralized duration units in `DurationPromptDialog.qml`.
- **Dependencies:** Bound to multiple source models/UI files (`PowerButtonActionModel.cpp`, `PowerProfileModel.cpp`, `SleepModeModel.cpp`, `ui/*.qml`); requires accurate plural handling for time/unit controls.
- **Integration role:** Localizes nearly all user-facing configuration text for policy controls and warnings in the Power KCM.
- **Risks:** Very high untranslated volume (`msgstr ""`) means major fallback to English; accessibility text being untranslated weakens assistive UX quality.
- **Study notes:** This file is policy-heavy; translation mistakes can miscommunicate destructive actions (shutdown/hibernate) or battery protection thresholds.

## FILE: `sources/desktop/powerdevil/po/ast/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** Asturian localization for Plasma battery applet (tray popup/status, inhibition controls, power profiles, battery health/time messaging).
- **Important symbols/configuration:** References `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`; includes plural forms for app-request counts; contains several `#, fuzzy` markers.
- **Dependencies:** Depends on powerdevil/plasma-workspace runtime signals for charging state, inhibition state, profile availability, thermal/lap-detection messaging.
- **Integration role:** Drives end-user wording for interactive tray flows (block/allow sleep inhibition, profile activation feedback, status line text).
- **Risks:** Fuzzy and empty translations can produce inaccurate or stale wording in critical behavior descriptions (sleep/screen-lock blocking); regulatory-style energy-consumption warnings must remain precise.
- **Study notes:** Inhibition strings are nuanced by scenario (manual block, app block, combined block); keep context boundaries intact to avoid semantic drift.

## FILE: `sources/desktop/powerdevil/po/ast/plasma_applet_org.kde.plasma.brightness.po`

- **Purpose:** Asturian localization for Brightness & Color applet (display brightness, keyboard backlight/color, dark mode toggle, Night Light status/transitions).
- **Important symbols/configuration:** Source anchors include `BrightnessItem.qml`, `NightLightItem.qml`, `DarkModeItem.qml`, `PopupDialog.qml`, `main.qml`; includes `%1%`, `%1K`, and scheduled-time placeholders.
- **Dependencies:** Integrates with color/brightness/night-light subsystems in plasma-workspace; uses contextual labels for status phases and actions.
- **Integration role:** Localizes quick controls and status narration for brightness and color temperature workflows.
- **Risks:** Several untranslated/fuzzy entries reduce clarity of status messages (especially transition/suspension states); placeholder integrity is important for spoken/accessibility strings.
- **Study notes:** Distinguish “status” vs “action” strings (e.g., suspended state vs suspend button) to avoid reversed meaning.

## FILE: `sources/desktop/powerdevil/po/ast/plasma_runner_powerdevil.po`

- **Purpose:** Asturian translation file for the PowerDevil KRunner plugin (keywords + action descriptions for sleep/hibernate/brightness commands).
- **Important symbols/configuration:** Keyword-centric entries with strict formatting constraints (e.g., trailing-space keywords `"screen brightness "` / `"dim screen "` and placeholder form `"screen brightness <percent value>"`).
- **Dependencies:** Coupled to `PowerDevilRunner.cpp` parser behavior and KRunner matching; translations can affect discoverability and command triggering.
- **Integration role:** Enables localized command vocabulary and result labels for power actions from launcher search.
- **Risks:** Empty keyword translations may force English-only invocation; incorrect spacing/placeholder translation can break intent matching semantics.
- **Study notes:** Treat keyword strings as semi-technical tokens, not just prose; preserve exact token shape where comments instruct.

## FILE: `sources/desktop/powerdevil/po/ast/powerdevil.po`

- **Purpose:** Core Asturian catalog for powerdevil daemon messages, notifications, and global shortcut labels.
- **Important symbols/configuration:** Covers actions (`dpms`, button events, keyboard/screen brightness controls), daemon metadata (`powerdevilapp.cpp`), and runtime notifications in `powerdevilcore.cpp`.
- **Dependencies:** Connected to daemon event flow (battery level changes, AC plug/unplug, critical-action countdowns, extra battery, device battery alerts) and KGlobalAccel shortcut metadata.
- **Integration role:** Provides localized text for both background notifications and shortcut/action names exposed in settings and system UI.
- **Risks:** Many untranslated operational messages can leave mixed-language emergency prompts (critical battery, immediate shutdown/sleep actions), impacting user comprehension under stress.
- **Study notes:** Notification strings include actionable buttons (`Shut Down Now`, `Cancel`, etc.); translation quality here is higher priority than cosmetic labels.

