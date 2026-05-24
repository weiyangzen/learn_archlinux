# Research: sources/desktop/powerdevil/po/csb/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013244-ef0e0da6aaaa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/csb/plasma_applet_org.kde.plasma.battery.po`

- **Purpose:** Kashubian (`csb`) localization catalog for the Plasma battery/power applet UI (battery state, inhibition controls, power profiles, warnings, actions).
- **Important symbols/config:**
  - Header metadata shows very old translation maintenance (`PO-Revision-Date: 2009-12-14`) vs new template extraction (`POT-Creation-Date: 2026-05-22`).
  - `Plural-Forms: nplurals=3; ...` is defined, and plural entries exist for app-count strings.
  - Many entries are `#, fuzzy` or empty `msgstr ""`, especially newer strings (battery health, inactivity blocking UX, power profile warnings).
  - Contains many `#~` obsolete messages from older applet behavior/UI.
- **Dependencies:** GNU gettext PO workflow + KDE i18n tooling (`kde-format`, `kde-kuit-format`, `msgctxt`), and source string keys from QML files (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`).
- **Integration role:** Provides runtime translated text for the `org.kde.plasma.battery` applet; missing/fuzzy translations will fall back to source language and directly affect user-facing power-management UX clarity.
- **Risks:**
  - High localization drift due to old revision date and large untranslated surface.
  - Fuzzy translations may be semantically outdated for safety/compliance-sensitive text (energy-consumption notices, inhibition states).
  - Keyword/UI brevity constraints (`Minimize the length...`, accessibility contexts) increase risk of poor fit if left unreviewed.
- **Study notes:**
  - Prioritize untranslated/fuzzy strings tied to inhibition toggles, performance-mode thermal messaging, and battery-health warnings.
  - Validate plural handling for `%1 applications...` against Kashubian grammar.
  - Obsolete `#~` block is useful for historical terminology but should not be treated as active coverage.

## FILE: `sources/desktop/powerdevil/po/csb/plasma_runner_powerdevil.po`

- **Purpose:** Kashubian localization for the PowerDevil KRunner plugin commands and result labels (sleep/hibernate/hybrid sleep, brightness commands).
- **Important symbols/config:**
  - Old translation revision (`2009-12-13`) vs newer template date (`2025-11-17`).
  - Command keywords are context-sensitive (`msgctxt` explicitly marks KRunner keywords); some must end with trailing space (`"screen brightness "` / `"dim screen "`).
  - Several newer terms are untranslated/fuzzy (`power`, `hybrid sleep`, percent-formatted brightness strings).
  - Plural forms are declared (`nplurals=3`) though this file is mostly command/label text.
- **Dependencies:** KDE/Qt translation pipeline for `PowerDevilRunner.cpp`; KRunner command matching behavior depends on localized keyword strings.
- **Integration role:** Impacts discoverability and invocation of power actions through KRunner in Kashubian locale; poor translations can break command matching expectations.
- **Risks:**
  - Translating command keywords too freely can reduce command usability or conflict with expected search terms.
  - Trailing-space keyword entries are fragile and easy to regress.
  - Fuzzy/untranslated action labels may mix languages in KRunner results.
- **Study notes:**
  - Treat keyword entries as functional interface strings, not only UI prose.
  - Re-test localized command parsing for patterns like `screen brightness <percent value>`.
  - Align capitalization and action phrasing between keyword entries and result entries (`Sleep`, `Hibernate`, `Hybrid sleep`).

