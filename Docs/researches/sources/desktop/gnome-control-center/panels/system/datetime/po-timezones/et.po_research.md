# Research: sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/et.po

Source group: `group-010105-a7eddc884e7d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/et.po`

- **Purpose**: Estonian gettext catalog for timezone labels/descriptions used by GNOME Date & Time UI.
- **Important symbols/configuration**:
  - Standard PO header exists, but metadata is old (`PO-Revision-Date: 2004-02-17`) and `Language:` is empty.
  - Entries map `msgid` timezone IDs and disambiguation comments (`"most locations"`, `"Central Time - ..."`) to `msgstr`.
  - Many `#, fuzzy` markers and many empty `msgstr` values for comment lines.
  - Contains obsolete entries (`#~`), showing historical timezone key churn.
- **Dependencies**: GNU gettext tooling, `timezones.h` extraction references, GNOME control-center datetime panel loading compiled locale catalogs.
- **Integration role**: Supplies user-facing Estonian timezone names in picker/search; comment strings help distinguish same-offset regions.
- **Risks**:
  - High staleness and incomplete localization coverage; likely English fallback for many disambiguation strings.
  - Fuzzy mappings can surface wrong labels.
  - Old/alias timezone IDs (e.g., legacy names) may drift from current tzdata expectations.
- **Study notes**: Treat this file as low-quality baseline; prioritize fuzzy/empty entries and metadata normalization first.

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/fa.po`

- **Purpose**: Persian (`fa`) timezone localization catalog for GNOME Date & Time.
- **Important symbols/configuration**:
  - Header is newer (`PO-Revision-Date: 2010-09-23`), `Language: fa`, RTL script content, and `Plural-Forms` defined.
  - Mix of fully translated, fuzzy, and untranslated comment entries.
  - Uses translated region prefixes (e.g., Africa/America rendered in Persian script) plus transliterated city names.
- **Dependencies**: Gettext PO/MO pipeline, `timezones.h` msgid source, GNOME panel locale loading and RTL text rendering.
- **Integration role**: Provides Persian-facing timezone strings and explanatory qualifiers in timezone selection UI.
- **Risks**:
  - Multiple fuzzy entries and blanks on comment strings reduce disambiguation quality.
  - Visible transliteration/typo inconsistencies can confuse users.
  - RTL + punctuation/slash formatting may render unevenly if UI widgets are not bidi-safe.
- **Study notes**: Good coverage foundation but needs QA pass focused on fuzzy entries, geographic term consistency, and typo cleanup.

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/fi.po`

- **Purpose**: Finnish timezone localization catalog for GNOME Date & Time.
- **Important symbols/configuration**:
  - Header includes explicit translator TODO about place-name/diacritic consistency.
  - `Language: fi`, plural rule set, broad coverage of both timezone IDs and disambiguation comments.
  - Very few unresolved/fuzzy artifacts relative to other files; includes localized long-form explanatory strings.
- **Dependencies**: Gettext tooling, `timezones.h` extraction references, GNOME datetime panel localization consumption.
- **Integration role**: High-completeness Finnish display layer for timezone browsing, with strong support for region disambiguation text.
- **Risks**:
  - Translator-noted consistency risk (accents/exonyms) may create mixed naming style.
  - Some translations are semantic adaptations (good for readability) but should be checked against current tzdata naming updates.
- **Study notes**: Likely the best reference file in this group for style/completeness; use it as a QA benchmark when improving weaker locales.

