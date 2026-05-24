# Research: sources/desktop/plasma-desktop/po/ro/plasmaactivitymanager.po

Source group: `group-012232-b81988c6bc89`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/po/ro/plasmaactivitymanager.po`

### Purpose
Romanian (`ro`) gettext catalog for the Plasma Activity Manager UI strings. It localizes user-facing activity recency labels and activity-switching action names used by `plasma-desktop`.

### Important Symbols / Configuration
- Header metadata:
  - `Project-Id-Version: plasma-desktop`
  - `POT-Creation-Date: 2025-11-17 11:53+0000` (template timestamp)
  - `PO-Revision-Date: 2020-08-31...` (translation revision appears older than POT)
  - `Plural-Forms: nplurals=3; plural=...` (Romanian plural logic)
- Key localized message groups:
  - Relative-time usage labels from `sortedactivitiesmodel.cpp`:
    - “Used some time ago”, “Used more than a year ago”
    - Pluralized month/day/hour/minute strings using `%1`
    - Context markers (`msgctxt`) for unit disambiguation
  - Activity switching actions from `switcherbackend.cpp`:
    - “Walk through activities”
    - “Walk through activities (Reverse)”

### Dependencies
- GNU gettext PO format and KDE i18n pipeline (`kde-format` flags).
- Runtime code in:
  - `sortedactivitiesmodel.cpp`
  - `switcherbackend.cpp`
- Correct substitution handling for `%1` placeholders and plural index mapping (`msgstr[0..2]`).

### Integration Role
This file is part of the `po/ro` locale bundle consumed at build/package time so Plasma Activity Manager UI surfaces Romanian text for recency/group labels and activity traversal actions.

### Risks
- **Staleness risk**: `PO-Revision-Date` predates `POT-Creation-Date`; newer source strings may be untranslated elsewhere.
- **Plural correctness risk**: Romanian has 3 plural forms; any mismatch between code count usage and PO plural slots can produce awkward grammar.
- **Placeholder integrity**: `%1` must remain intact in all plural variants to avoid runtime formatting issues.

### Study Notes
- `msgctxt` is important here because similar English phrases (“Used %1 ... ago”) are unit-specific and may need different Romanian forms.
- Time-recency UX text appears split between coarse buckets (“some time ago”, “more than a year ago”) and precise pluralized units.
- This catalog is narrowly scoped to activity manager/switcher strings, not a general Plasma translation file.

