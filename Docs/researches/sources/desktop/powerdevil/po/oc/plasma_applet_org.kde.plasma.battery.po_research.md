# Research: sources/desktop/powerdevil/po/oc/plasma_applet_org.kde.plasma.battery.po

Source group: `group-013296-6188958fd241`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/powerdevil/po/oc/plasma_applet_org.kde.plasma.battery.po`

**Purpose**
- Occitan (`oc`) localization catalog for KDE Plasma’s Power/Battery applet UI (battery status, inhibition controls, power profiles).
- Maps English source strings (`msgid`) from QML files to Occitan translations (`msgstr`).

**Important symbols / configuration**
- PO header metadata:
  - `Language: oc`
  - `Plural-Forms: nplurals=2; plural=(n > 1);`
  - `POT-Creation-Date: 2026-05-22` vs `PO-Revision-Date: 2008-08-05` (large staleness gap).
- Context-aware keys via `msgctxt` (accessibility labels, button semantics, tooltip context, etc.).
- Positional placeholders: `%1` in status/time/profile messages; must be preserved exactly.
- Pluralized entries use `msgid`/`msgid_plural` with `msgstr[0]` and `msgstr[1]`.
- Contains `#, fuzzy` flags and `#~` obsolete entries (legacy strings no longer active).

**Dependencies**
- GNU gettext PO format tooling/validation.
- KDE i18n pipeline (`kde-format`, KI18n), with source references to QML:
  - `BatteryItem.qml`, `InhibitionItem.qml`, `main.qml`, `PowerProfileItem.qml`.
- Runtime fallback behavior depends on KDE localization loading (untranslated strings typically fall back to source language).

**Integration role**
- User-facing translation layer for the battery/power applet in Plasma desktop.
- Covers critical UX text: charging states, sleep/screen-lock inhibition warnings, performance/power-save profile messaging, accessibility-only descriptions, and policy-sensitive energy wording.

**Risks**
- Most active entries are untranslated (`msgstr ""`), so Occitan UX is likely largely English.
- Old revision date suggests drift from current feature set and terminology.
- `fuzzy` entries may be semantically wrong if accepted without review.
- Placeholder/markup breakage risk (`%1`, `<nl/>`, `<command>…</command>`) if translators alter tokens.
- Regulatory/accessibility wording (energy-consumption warning text) needs precise translation consistency.

**Study notes**
- Prioritize completion of non-obsolete empty `msgstr` entries, especially accessibility and warning strings.
- Validate catalog with strict checks (placeholders/plurals/format).
- Review and clear `fuzzy` flags after manual confirmation.
- Keep obsolete `#~` entries out of active translation decisions; use only as historical reference.

