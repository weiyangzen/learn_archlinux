# Research: sources/desktop/powerdevil/po/te/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013320-3f9f8e25852e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/desktop/powerdevil/po/te/plasma_applet_org.kde.plasma.battery.po
- **Purpose:** Telugu localization catalog for the Plasma Power & Battery applet UI (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`).
- **Important symbols/config:** PO header uses `Language: te`, `Plural-Forms: nplurals=2; plural=(n != 1)`, `POT-Creation-Date: 2026-05-22`; most `msgstr` are empty, so translation is largely incomplete.
- **Dependencies:** KDE i18n pipeline (`kde-format`, `kde-kuit-format`), runtime strings from QML applet components, placeholder tokens like `%1`, and accessibility/context metadata (`msgctxt`, `@info`, `@action:button`).
- **Integration role:** Provides locale text for battery state, charge/health info, sleep/screen-lock inhibition controls, power profile status/errors, and applet menu entries.
- **Risks:** Missing translations fall back to source language; incorrect handling of `%1`/plural pairs can break runtime rendering; accessibility/legal-energy strings (EU-related wording) are sensitive to semantic drift.
- **Study notes:** Large concentration of inhibition/power-profile messaging indicates this applet is both status UI and policy-control surface; obsolete entries (`#~`) show historical strings retained for translator context.

## sources/desktop/powerdevil/po/te/plasma_runner_powerdevil.po
- **Purpose:** Telugu localization for the PowerDevil KRunner plugin command vocabulary and action descriptions (`PowerDevilRunner.cpp`).
- **Important symbols/config:** Keyword strings include strict forms like `screen brightness ` and `dim screen ` with required trailing spaces; context notes specify placeholder placement (e.g., `screen brightness <percent value>`).
- **Dependencies:** KRunner query parsing behavior, KDE localization markers (`kde-format`, `no-c-format`), runtime interpolation (`%1%`) and plural support conventions.
- **Integration role:** Localizes discoverability and execution labels for suspend/hibernate/hybrid sleep and brightness commands shown in launcher search.
- **Risks:** Translating command keywords too freely can break matching/intents; dropping trailing spaces or placeholders alters parser behavior; empty `msgstr` means Telugu users likely see English commands/help.
- **Study notes:** This file is partly UX copy and partly command grammar; translator comments are operational constraints, not just linguistic hints.

## sources/desktop/powerdevil/po/te/powerdevil.po
- **Purpose:** Core Telugu localization for the PowerDevil daemon and related actions/notifications/shortcuts across C++ modules.
- **Important symbols/config:** Header shows very old revision date (`2009-01-16`) vs modern template (`POT-Creation-Date: 2026-04-28`); contains `fuzzy` markers and many untranslated entries; includes translator identity fields already filled.
- **Dependencies:** Strings referenced from multiple subsystems (`actions/bundled/*`, `controllers/*`, `powerdevilcore.cpp`, `powerdevilscreenbrightnessagent.cpp`), KDE notification/action frameworks, global shortcut metadata, and placeholder/context usage (`%1`, `%2`, `@action:button`, device labels).
- **Integration role:** Supplies user-facing text for power events (AC/battery transitions, low/critical battery flows), emergency countdown actions (sleep/hibernate/shutdown), device battery warnings, brightness controls, and app metadata/credits.
- **Risks:** Partial/fuzzy localization can produce mixed-language critical alerts; mistranslation of emergency actions (`Shut Down Now`, `Cancel`) has high UX/safety impact; placeholder/context mistakes can misidentify devices or percentages.
- **Study notes:** Obsolete block (`#~`) indicates significant historical UI churn; this catalog is operationally important because it covers time-sensitive power-state notifications and recovery actions.

