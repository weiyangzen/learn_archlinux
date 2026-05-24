# Research: sources/desktop/powerdevil/po/si/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013309-50f936d54324`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/si/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: Sinhala (`si`) localization catalog for the Plasma Battery applet UI (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`).
- **Important symbols/configuration**:  
  - `Plural-Forms: nplurals=2; plural=(n != 1);`  
  - Heavy use of placeholders (`%1`, `%2`) and context tags (`msgctxt`) for disambiguation and accessibility.  
  - Contains `kde-kuit-format` markup (`<nl/>`, `<command>...`) that must be preserved.
- **Dependencies**: KDE i18n/gettext pipeline, QML UI strings from PowerDevil/Plasma Battery applet, runtime power-profile and inhibition state providers.
- **Integration role**: Supplies user-facing text for battery state, charging estimates, sleep/screen-lock inhibition, profile mode messaging, and applet menu entries.
- **Risks**:  
  - `PO-Revision-Date` is very old (2009) while POT is current (2026); many `msgstr` are empty, so English fallback is likely.  
  - Placeholder/context mistakes would break clarity in safety-critical or regulatory phrasing (for example the explicit higher-energy-consumption accessibility sentence).  
  - “Minimize length” and status strings are UI-space sensitive; poor translation can truncate badly.
- **Study notes**: Prioritize translation QA for inhibition/power-profile strings, pluralized app-count messages, and all `%1/%2` interpolation paths.

## `sources/desktop/powerdevil/po/si/plasma_runner_powerdevil.po`

- **Purpose**: Sinhala localization for the PowerDevil KRunner plugin command vocabulary and action descriptions (`PowerDevilRunner.cpp`).
- **Important symbols/configuration**:  
  - Keyword entries (`power`, `suspend`, `hibernate`, `screen brightness `, `dim screen `) include parser-sensitive forms; some must end with trailing spaces.  
  - Placeholder format in command hints (`screen brightness <percent value>`) and runtime text (`Set Brightness to %1%`).
- **Dependencies**: KRunner command matching, PowerDevil suspend/brightness backends, KDE localization framework.
- **Integration role**: Enables localized discovery/execution of suspend, hibernate, hybrid sleep, and brightness control commands from launcher search.
- **Risks**:  
  - Empty translations can reduce localized command discoverability.  
  - Trailing-space or placeholder mishandling can break command parsing UX.  
  - Obsolete/fuzzy historical entries (`cpu policy`) indicate drift and potential maintenance noise.
- **Study notes**: Validate which keywords are intended to remain English vs localized aliases; test command-trigger behavior after translation changes.

## `sources/desktop/powerdevil/po/si/powerdevil.po`

- **Purpose**: Main Sinhala localization for PowerDevil daemon/system components: global shortcuts, notifications, device battery alerts, and app metadata.
- **Important symbols/configuration**:  
  - References span core files (`powerdevilcore.cpp`, `powerdevilapp.cpp`, `powerdevilscreenbrightnessagent.cpp`, bundled action modules).  
  - Uses many contexts for shortcut labels (`@action:inmenu`), credits (`@info:credit`), and actionable notifications (`Shut Down Now`, `Sleep Now`, `Cancel`).  
  - Includes many historical `#~` obsolete strings and `#, fuzzy` entries.
- **Dependencies**: PowerDevil core daemon, KDE notification/action framework, hardware state sources (AC/battery/peripheral batteries), shortcut registration.
- **Integration role**: Localizes high-importance system power messaging and controls, including low/critical battery escalation and power-source transitions.
- **Risks**:  
  - POT is recent (2026) but translation baseline is old (2009), with substantial untranslated/fuzzy content.  
  - Critical battery and shutdown/hibernate countdown texts are safety-sensitive; mistranslation or fallback impacts user response quality.  
  - Obsolete backlog can hide active-string gaps during maintenance.
- **Study notes**: Triage by impact: critical battery flows, immediate action buttons, shortcut names, and external device battery alerts first; then clean fuzzy/obsolete debt.

