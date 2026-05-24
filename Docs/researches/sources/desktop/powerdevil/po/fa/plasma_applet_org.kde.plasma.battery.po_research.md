# Research: sources/desktop/powerdevil/po/fa/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013256-40ae75353e6d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/fa/plasma_applet_org.kde.plasma.battery.po`

### Purpose
Persian (`fa`) gettext catalog for KDE Plasma’s battery/power applet UI (PowerDevil integration). It maps source UI strings from QML (`BatteryItem.qml`, `InhibitionItem.qml`, `PowerProfileItem.qml`, `main.qml`) into localized text.

### Important symbols / configuration
- Header metadata:
  - `Project-Id-Version: plasma_applet_battery`
  - `POT-Creation-Date: 2026-05-22`
  - Very old `PO-Revision-Date: 2008-04-18` (likely stale vs current template)
  - `Language: fa`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
- Context-aware entries use:
  - `msgctxt` for disambiguation (accessibility labels, tooltip/power profile contexts, placeholder meaning).
  - `%1` placeholders and `%1%` formatted values.
  - Singular/plural pairs via `msgid` + `msgid_plural` with `msgstr[0]` / `msgstr[1]`.
- Markers indicating translation state:
  - Many empty `msgstr ""` (untranslated).
  - Several `#, fuzzy` entries (needs review; potentially outdated mapping).
  - `#~` obsolete entries retained for history/reference.

### Dependencies
- GNU gettext PO workflow and KDE localization tooling.
- Upstream extracted strings from referenced QML files.
- Runtime formatting expectations from KDE i18n (`kde-format`, `kde-kuit-format`) including placeholder and markup handling.

### Integration role
This file is consumed at runtime/build-time by KDE localization infrastructure to render Persian text for battery status, power profiles, inhibition controls, accessibility-only strings, and related menu actions in the Plasma applet.

### Risks
- High localization incompleteness: many untranslated strings will fall back to source language.
- `fuzzy` translations may be semantically wrong in safety/energy messaging.
- Placeholder/markup mismatch risk (`%1`, `<nl/>`, `<command>`) if translated incorrectly.
- Pluralization quality risk for Persian if plural forms are linguistically imperfect for all cases.
- Regulatory/accessibility text (explicit EU energy-consumption warning) must remain accurate and present.

### Study notes
- Prioritize translating non-obsolete active entries first (ignore `#~` initially).
- Validate all placeholder-bearing strings and `msgctxt` variants carefully.
- Recheck accessibility-only and inhibition/power-profile policy texts for precise meaning.
- Run PO QA (`msgfmt --check`, KDE l10n checks) after edits to catch format/plural/context errors.

