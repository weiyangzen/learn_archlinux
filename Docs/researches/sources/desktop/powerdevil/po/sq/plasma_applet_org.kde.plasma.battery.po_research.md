# Research: sources/desktop/powerdevil/po/sq/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013312-f1266f04ffa6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/sq/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** Albanian (`sq`) localization catalog for the Plasma Battery applet UI (battery state, inhibition controls, power profile messaging, menu actions).
- **Important symbols/configuration:**
  - Header metadata shows very old translation revision (`PO-Revision-Date: 2009-10-21`) vs very recent template extraction (`POT-Creation-Date: 2026-05-22`).
  - `Plural-Forms: nplurals=2; plural=n != 1;` defines Albanian plural handling.
  - Heavy use of `msgctxt` for semantic disambiguation (accessibility text, button actions, profile labels, placeholders like `%1`).
  - Many entries are empty `msgstr ""`; several marked `#, fuzzy`.
- **Dependencies:** Tied to runtime strings emitted from QML files (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`) and KDE i18n formatting (`kde-format`, `kde-kuit-format`).
- **Integration role:** Supplies translated UI/tooltip/accessibility strings for the battery plasmoid; affects user-visible power-management controls and regulatory-facing energy-consumption notices.
- **Risks:**
  - Large untranslated surface likely causes English fallback in Albanian UI.
  - Fuzzy entries may carry semantically stale translations after source-string changes.
  - Placeholder/context-sensitive strings (`%1`, plural, accessible variants) are error-prone if translated incorrectly.
  - Long warning strings include explicit regulatory framing; mistranslation may create compliance/usability issues.
- **Study notes:** Prioritize reviewing fuzzy + empty entries in inhibition/power-profile flows first, because those strings drive control semantics (“Allow/Unblock”, sleep/lock behavior) and accessibility messaging.

## `sources/desktop/powerdevil/po/sq/plasma_runner_powerdevil.po`

- **Purpose:** Albanian localization for the PowerDevil KRunner plugin (power/suspend commands and screen brightness command syntax/help text).
- **Important symbols/configuration:**
  - Old translation revision (`2010-03-18`) against newer template (`2025-11-17`).
  - Keyword-oriented `msgctxt` entries (e.g., `power`, `suspend`, `sleep`, `hibernate`, `screen brightness <percent value>`), including strings that must end with a space.
  - Includes both action labels (“Sleep”, “Hibernate”) and parser/help text.
  - Contains obsolete (`#~`) historical keyword forms and multiple fuzzy items.
- **Dependencies:** Bound to `PowerDevilRunner.cpp` command matching and result presentation in KRunner.
- **Integration role:** Directly impacts discoverability and correctness of localized power commands; parser-facing phrases influence whether users can trigger actions in Albanian.
- **Risks:**
  - Untranslated/fuzzy command keywords can break expected localized command entry behavior.
  - Special-format keyword constraints (“placeholder at end”, “should end with a space”) are easy to violate in translation.
  - Some existing translations remain English, reducing localization quality and possibly confusing users.
- **Study notes:** Validate all keyword strings that participate in parsing separately from display-only labels; command grammar strings are higher risk than descriptive text.

## `sources/desktop/powerdevil/po/sq/powerdevil.po`

- **Purpose:** Core Albanian localization for the PowerDevil daemon and related power-management actions/notifications/shortcuts.
- **Important symbols/configuration:**
  - Header indicates very old `PO-Revision-Date: 2009-08-09` with much newer source extraction (`POT-Creation-Date: 2026-04-28`).
  - Covers wide surface: global shortcut names, daemon metadata/credits, battery low/critical notifications, AC/battery transition messages, shutdown/hibernate/sleep countdown actions.
  - Context-rich strings include `%1` placeholders, role/context tags (`@action:button`, `@title`, device-specific battery alerts).
  - Many untranslated strings and some fuzzy translations.
- **Dependencies:** References multiple C++ components (`powerdevilcore.cpp`, `powerdevilapp.cpp`, bundled actions, brightness controllers/agent), KDE notification/action frameworks, and shortcut registration paths.
- **Integration role:** Provides localization for system-level power UX across daemon startup metadata, notifications, and user-triggerable emergency actions.
- **Risks:**
  - Missing translations in critical battery/shutdown prompts may degrade clarity in urgent scenarios.
  - Placeholder-bearing alerts (`%1% Remaining`, `%1 %2`) require strict formatting accuracy.
  - Fuzzy maintainer/role strings are low functional risk, but action/button fuzzies are higher risk.
- **Study notes:** Triage by operational criticality: low/critical battery warnings and “Shut Down/Hibernate/Sleep Now/Cancel” actions first, then shortcut names and informational strings.

