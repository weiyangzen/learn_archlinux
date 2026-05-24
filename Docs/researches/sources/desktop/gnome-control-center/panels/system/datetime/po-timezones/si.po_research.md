# Research: sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/si.po

Source group: `group-010116-b0c83e799b1a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/ru.po`

- **Purpose**: Russian localization catalog for timezone IDs and explanatory labels used by GNOME Control Center’s Date/Time timezone selector.
- **Important symbols/configuration**:
  - Standard GNU gettext PO header (`Project-Id-Version`, `POT-Creation-Date`, `PO-Revision-Date`, translator/team metadata).
  - `Plural-Forms` is defined (`nplurals=3`), though this file is mostly simple string mappings.
  - `#: timezones.h:<line>` references indicate msgids are generated from `timezones.h` timezone tables.
- **Dependencies**:
  - GNU gettext PO tooling.
  - Upstream timezone identifier list (`timezones.h`, ultimately tzdb-derived naming).
  - GNOME datetime panel runtime that loads compiled MO catalogs.
- **Integration role**:
  - Provides localized display names for canonical timezone paths (`Region/City`) plus comment labels (e.g., “most locations”, regional notes).
  - Impacts user-facing search/disambiguation in timezone picker.
- **Risks / quality observations**:
  - Data is old (POT 2010), so timezone naming/political naming can be stale.
  - Several likely translation quality issues/typos (example patterns: mistransliterations, inconsistent wording, occasional awkward grammar).
  - Some legacy aliases remain translated; if upstream removes/renames aliases, drift can appear.
- **Study notes**:
  - Treat as mostly complete coverage with spot-cleanup needs.
  - Best maintenance path: run `msgmerge` against current POT, then targeted linguistic QA for obvious typo/inconsistency hotspots.

---

### `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/si.po`

- **Purpose**: Sinhala localization catalog for timezone chooser strings.
- **Important symbols/configuration**:
  - PO metadata shows strong age gap: `PO-Revision-Date` 2006 vs `POT-Creation-Date` 2010.
  - Many entries marked `#, fuzzy`.
  - Many comment-label entries have empty `msgstr ""` (untranslated).
- **Dependencies**:
  - Same gettext + `timezones.h` pipeline as other locale files.
  - Relies on translator QA to resolve fuzzy matches and fill missing labels.
- **Integration role**:
  - Intended to localize timezone IDs and descriptive disambiguation text for Sinhala users.
  - In current state, mixed localization quality means UI may show untranslated English or incorrect carry-over strings.
- **Risks / quality observations**:
  - High incompleteness: many untranslated explanatory labels.
  - Fuzzy entries include probable wrong mappings (copied from unrelated strings), risking misleading labels.
  - Inconsistent transliteration and occasional malformed outputs reduce trust/usability.
- **Study notes**:
  - This file needs substantial remediation, not just minor edits.
  - Prioritize: clear all `fuzzy`, fill empty comment-label translations, run `msgfmt --check`, then native-speaker review.

---

### `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/sk.po`

- **Purpose**: Slovak localization catalog for timezone names and descriptive labels in GNOME Date/Time panel.
- **Important symbols/configuration**:
  - Mature PO header metadata with active translator chain up to 2010.
  - `Language: sk` and Slovak `Plural-Forms` are set.
  - Comprehensive mapping of `timezones.h` msgids, including many descriptive comments.
- **Dependencies**:
  - GNU gettext catalog compilation and loading.
  - Upstream timezone msgid source (`timezones.h`).
- **Integration role**:
  - Provides near-complete Slovak UX for timezone browsing and disambiguation.
  - Includes localized descriptors for region-specific variants (“most locations”, province/county clarifiers, etc.).
- **Risks / quality observations**:
  - Generally high completeness, but isolated anomalies likely remain (typo-level or inconsistent localization of a few zone names).
  - Same staleness risk as others due to 2010-era source snapshot.
- **Study notes**:
  - Strong baseline locale; suitable as a reference for structure/completeness.
  - Maintenance should focus on incremental corrections and synchronization with newer timezone POT updates.

