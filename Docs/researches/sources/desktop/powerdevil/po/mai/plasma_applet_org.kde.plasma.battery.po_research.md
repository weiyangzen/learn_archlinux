# Research: sources/desktop/powerdevil/po/mai/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013285-f538bfb67a17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/desktop/powerdevil/po/mai/plasma_applet_org.kde.plasma.battery.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/mai/plasma_applet_org.kde.plasma.battery.po)

- **Purpose**: Maithili localization for the Plasma “Power & Battery” applet UI (battery state, inhibition controls, power profiles, tooltips, menu actions).
- **Important symbols/config**:
  - Header shows `Language: mai`, `Plural-Forms: nplurals=2; plural=(n!=1);`.
  - Source anchors map to QML: `BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`.
  - Extensive use of `msgctxt` for disambiguation and accessibility-only strings.
  - Placeholder-sensitive strings: `%1%`, `%1 wants to... (%2)`, plural blocks.
  - Many `#, fuzzy` entries and many empty `msgstr ""`.
  - `PO-Revision-Date` (2010) is very old vs `POT-Creation-Date` (2026-05-22).
- **Dependencies**: KDE i18n/gettext pipeline; runtime consumers are Plasma QML components in powerdevil/plasma battery applet.
- **Integration role**: Provides localized visible text and a11y text in applet popup, icon tooltip, and controls for sleep/screen-lock inhibition and power profile state.
- **Risks**:
  - Large untranslated surface will fall back to English, mixed-language UX.
  - Fuzzy/outdated translations may be semantically wrong (especially power-state nuance and policy wording).
  - Placeholder/context mistakes can break clarity in critical warnings and app inhibition reasons.
  - Regulatory/a11y strings (energy-consumption warning) are currently untranslated.
- **Study notes**:
  - Prioritize translating non-obsolete active strings first (ignore `#~` initially).
  - Validate `%1/%2`, plural forms, and required trailing punctuation.
  - Recheck all strings with `msgctxt` labels marked accessibility/regulatory for exact meaning.

### [sources/desktop/powerdevil/po/mai/plasma_runner_powerdevil.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/mai/plasma_runner_powerdevil.po)

- **Purpose**: Maithili localization for the PowerDevil KRunner plugin (suspend/hibernate/hybrid sleep and screen brightness commands/results).
- **Important symbols/config**:
  - Keyword strings are explicitly tagged as KRunner keywords (`power`, `suspend`, `sleep`, `screen brightness <percent value>`, `dim screen`).
  - Some keyword entries require format constraints: trailing space (`"screen brightness "`, `"dim screen "`), placeholder text at end (`<percent value>`).
  - Action/result strings include `%1%` interpolation (e.g., brightness set action).
  - `PO-Revision-Date` remains 2010 while template is 2025-11-17.
- **Dependencies**: `PowerDevilRunner.cpp` command parser + KDE KRunner matching behavior; gettext catalog loading.
- **Integration role**: Affects discoverability and usability of power commands in launcher search for Maithili users.
- **Risks**:
  - Untranslated keywords may reduce local-language command matching.
  - Mishandling trailing spaces/placeholder conventions can break parsing expectations.
  - Fuzzy translation on suspend labels may introduce inconsistent terminology across UI surfaces.
- **Study notes**:
  - Treat keyword entries as functional tokens, not only UI text.
  - Keep concise, commonly typed Maithili synonyms if localization strategy allows.
  - Regression-check query examples like `screen brightness 50`.

### [sources/desktop/powerdevil/po/mai/powerdevil.po](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/po/mai/powerdevil.po)

- **Purpose**: Main Maithili localization catalog for PowerDevil daemon/system UI: global shortcuts, battery notifications, AC/battery state changes, suspend/hibernate flows, profile/power-mode messaging.
- **Important symbols/config**:
  - Header: `Plural-Forms: nplurals=2; plural=(n!=1);`, very old revision date (2010) vs POT 2026-04-28.
  - Active strings cover:
    - Shortcut category and actions (`Turn Off Screen`, `Suspend`, brightness controls).
    - Core notifications (`Battery Low/Critical`, `Charging Complete`, 60-second shutdown/sleep timers).
    - Action buttons (`Shut Down Now`, `Hibernate Now`, `Sleep Now`, `Cancel`).
    - Device-specific battery alerts (mouse/keyboard/phone/Bluetooth).
  - Many entries are fuzzy/untranslated; large historical obsolete block (`#~`) present.
- **Dependencies**: PowerDevil core and bundled action modules (`dpms`, `handlebuttonevents`, `keyboardbrightnesscontrol`, `powerprofile`, `powerdevilcore.cpp`, brightness agent).
- **Integration role**: Central translation layer for daemon notifications, policy/shortcut labels, and safety-critical low-battery UX across KDE session.
- **Risks**:
  - Critical battery/suspend warnings may appear untranslated or inconsistently translated.
  - Legacy terms in fuzzy entries may conflict with current terminology (“Sleep” vs “Suspend to RAM”, “Power Save” vs profile naming).
  - Incomplete translation in global shortcuts degrades accessibility and keyboard-driven workflows.
- **Study notes**:
  - Triage by user impact: critical battery + action buttons + shortcuts first.
  - Ensure terminology consistency with applet/runner catalogs to avoid cross-component confusion.
  - Validate plural and timer strings carefully; these are high-visibility and behavior-adjacent.

