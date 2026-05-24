# Research: sources/desktop/plasma-desktop/po/sv/plasmaactivitymanager.po

Source group: `group-012305-6859d8d0cb25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/sv/plasmaactivitymanager.po`

### Purpose
Swedish (`sv`) localization catalog for Plasma Activity Manager UI strings. It maps English source messages to Swedish translations used in activity sorting/time-ago labels and activity switching actions.

### Important symbols / configuration
- PO header metadata:
  - `Language: sv`
  - `Plural-Forms: nplurals=2; plural=n != 1;` (critical for correct singular/plural selection)
  - `POT-Creation-Date: 2025-11-17`
  - Older translation revision date (`PO-Revision-Date: 2016-04-10`)
- Key translated message domains:
  - Relative usage time labels from `sortedactivitiesmodel.cpp` (minutes/hours/days/months/year+)
  - Activity switcher commands from `switcherbackend.cpp`
- Pluralized entries use `msgid_plural` + `msgstr[0]/[1]` with `%1` placeholder.

### Dependencies
- KDE/Qt i18n pipeline (Gettext PO format + `kde-format` extraction markers).
- Runtime code in:
  - `sortedactivitiesmodel.cpp`
  - `switcherbackend.cpp`
- Correct placeholder substitution (`%1`) from calling code.

### Integration role
Provides user-facing Swedish text in Plasma Desktop’s activity management UX. It directly affects:
- Human-readable recency grouping labels in activity lists.
- Keyboard/command UI labels for walking through activities forward/reverse.

### Risks / quality concerns
- Translation age mismatch: header indicates old revision despite recent POT date; may be partially outdated vs current source.
- Wording consistency risk: Swedish strings use “Använd för ... sedan” (“used for ... ago”), which may be linguistically awkward compared to expected “Använd ... sedan”/“Användes ... sedan”.
- Placeholder/plural correctness must be preserved; any `%1` or plural-form mismatch would cause broken or unnatural UI text.
- Obsolete entry (`#~ msgid "Used a long time ago"`) indicates removed source string; safe but signals historical drift.

### Study notes
- This file is purely localization data, not business logic.
- For behavior analysis, follow referenced source lines in `sortedactivitiesmodel.cpp`/`switcherbackend.cpp`.
- Good candidate for l10n QA pass: recency phrasing naturalness, plural forms, and consistency with other Swedish Plasma catalogs.

