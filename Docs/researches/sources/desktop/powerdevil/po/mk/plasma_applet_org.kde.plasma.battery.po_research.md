# Research: sources/desktop/powerdevil/po/mk/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013286-3062dc1919a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/po/mk/plasma_applet_org.kde.plasma.battery.po`

- **Purpose**: Macedonian (`mk`) localization catalog for the Plasma battery/power applet UI (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`).
- **Important symbols/configuration**:
  - Header metadata: `Language: mk`, `Plural-Forms: nplurals=3; ...`, old `PO-Revision-Date: 2010-01-31` vs new `POT-Creation-Date: 2026-05-22`.
  - Heavy use of `msgctxt` to disambiguate UI meaning (`@action:button`, `@info`, accessibility-only text, power-profile context).
  - Placeholders that must be preserved exactly: `%1`, `%1%`, and plural blocks (`msgid_plural` + `msgstr[0..2]`).
  - `#, fuzzy` flags indicate uncertain/outdated translations.
  - `#~` obsolete entries show historical UI strings removed from active catalog.
- **Dependencies**:
  - GNU gettext PO toolchain.
  - KDE i18n extraction/format handling (`kde-format`, `kde-kuit-format` with tags like `<nl/>`, `<command>`).
  - Runtime QML sources referenced in comments for source-location mapping.
- **Integration role**:
  - Supplies localized strings for battery state, charging estimates, sleep/screen-lock inhibition, and power profile controls in Plasma.
  - Accessibility and regulatory text (energy-consumption warning) depend on accurate translation and context preservation.
- **Risks**:
  - Large untranslated surface (`msgstr ""`) likely causes fallback to English in mk locale.
  - Fuzzy entries may produce semantically wrong text (e.g., charging/discharging labels).
  - Placeholder or KUIT markup damage would break formatting or runtime rendering.
  - Very old revision date suggests drift from current UX terminology and policy language.
- **Study notes**:
  - Prioritize translating active non-obsolete entries first, especially status/action/error/accessibility strings.
  - Validate plural forms with real counts for `%1 applications...`.
  - Run `msgfmt --check`/l10n QA to catch placeholder and markup issues.
  - Keep translations short where source explicitly requests minimized length.

## `sources/desktop/powerdevil/po/mk/plasma_runner_powerdevil.po`

- **Purpose**: Macedonian localization for the PowerDevil KRunner plugin command vocabulary and action descriptions (`PowerDevilRunner.cpp`).
- **Important symbols/configuration**:
  - KRunner keyword strings are semantic command triggers (`power`, `suspend`, `sleep`, `hibernate`, `dim screen`, `screen brightness <percent value>`).
  - Context notes impose strict forms, including required trailing space in some keywords (`"screen brightness "`, `"dim screen "`).
  - Placeholder-sensitive strings: `%1%`, `%1` parameterized command variants.
  - Header mismatch: `PO-Revision-Date: 2008-12-23` vs `POT-Creation-Date: 2025-11-17`, indicating major staleness.
- **Dependencies**:
  - Gettext/KDE localization pipeline.
  - KRunner parser behavior depends on exact localized keywords and spacing.
  - PowerDevil runner capabilities (suspend, hibernate, brightness) exposed through these strings.
- **Integration role**:
  - Directly affects discoverability and invocation of power actions from launcher search in mk locale.
  - Provides user-facing action labels/help text for command results.
- **Risks**:
  - Untranslated keywords can degrade command matching for Macedonian users.
  - Incorrectly translated command tokens or lost trailing spaces can break parsing/intention matching.
  - Fuzzy/outdated entries around brightness syntax may cause confusing UX.
  - Obsolete `#~` entries indicate prior feature vocabulary changes; reusing them blindly could reintroduce wrong terms.
- **Study notes**:
  - Treat keyword entries as functional tokens, not only UI prose; test actual KRunner queries after translation.
  - Preserve placeholders, punctuation, and spacing constraints exactly.
  - Confirm consistency between imperative command terms and action labels (`Sleep`, `Suspend to RAM`, etc.).
  - Use QA checks plus manual smoke tests for command phrases like `screen brightness 50`.

