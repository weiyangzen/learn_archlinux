# Research: sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/ast.po

Source group: `group-010101-4e8915fd2eb3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/ast.po`

- **Purpose**: Asturian (`ast`) localization catalog for timezone IDs and timezone region comments used by GNOME Control Center Date & Time UI.
- **Key structure/symbols**:
  - Standard GNU gettext PO header (`msgid ""` / `msgstr ""`).
  - `Plural-Forms: nplurals=2; plural=(n != 1);`
  - Entries keyed by `timezones.h:<line>` with:
    - Zone IDs (`msgid "America/New_York"`)
    - Supplemental disambiguation comments (`msgid "Eastern Time"` etc.).
  - Has obsolete (`#~`) entries at end (`US/Pacific-New`, `zone.tab`).
- **Configuration signals**:
  - `POT-Creation-Date: 2010-08-16`
  - `PO-Revision-Date: 2010-10-13`
  - `Language: ast`
- **Dependencies**:
  - GNU gettext runtime/tooling.
  - Upstream `timezones.h` extraction set.
  - IANA tz naming conventions/aliases (many historical aliases present, e.g., `Asia/Calcutta`, `America/Atka`).
- **Integration role**:
  - Provides localized display strings for timezone picker/search results and explanatory labels in the datetime panel.
- **Risks / quality issues observed**:
  - Mixed localization quality: many explanatory strings remain in English (`"most locations"`, `"Central Time"`).
  - Apparent mapping mistakes/typos in `msgstr` (examples: `America//Danmarkshavn`, `América//Kentucky/Louisville`, `America/Merida` mapped as `América/Mendoza`, `Islles Aleutianesds`).
  - Legacy/stale timezone aliases retained; could diverge from current tzdata UX expectations.
- **Study notes**:
  - Treat this as a **legacy but largely complete** catalog with inconsistent polishing.
  - If modernizing, prioritize validation scripts for malformed path-like translations and untranslated comment labels before linguistic refinement.

---

### `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/bg.po`

- **Purpose**: Bulgarian (`bg`) PO file for timezone names/descriptions in GNOME datetime settings.
- **Key structure/symbols**:
  - Standard PO layout with heavy use of `#, fuzzy`.
  - Many `msgid` entries translated for zone IDs; many descriptive comment strings left empty (`msgstr ""`).
  - Repeated shared comment `msgid` blocks (e.g., `"most locations"`, `"mainland"`).
- **Configuration signals**:
  - `POT-Creation-Date: 2010-08-16`
  - `PO-Revision-Date: 2008-03-10` (older than POT date)
  - `Language: bg`
- **Dependencies**:
  - gettext compilation/merge workflow (`msgmerge`-style fuzzy markers imply prior template updates).
  - Same upstream `timezones.h` key set and tz alias inventory.
- **Integration role**:
  - Supplies Bulgarian labels in timezone selector; empty/fuzzy entries likely fall back to source English.
- **Risks / quality issues observed**:
  - Significant translation debt: many empty `msgstr` and fuzzy entries in high-visibility descriptive labels.
  - Some suspicious lexical mismatches/typos in zone names (e.g., `Africa/Banjul -> "Банов"`, `Asia/Chongqing -> "Хонконг"`).
  - Inconsistent normalization of region names and transliteration.
- **Study notes**:
  - This file appears **partially maintained** after template growth.
  - Practical impact is mixed-language UI and potentially misleading place names; review should focus first on fuzzy/empty comment lines and obvious wrong mappings.

---

### `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/bn.po`

- **Purpose**: Bangla timezone localization catalog for GNOME datetime panel.
- **Key structure/symbols**:
  - GNU PO header with `Plural-Forms: nplurals=2; plural=(n != 1);`.
  - Many translated zone IDs in Bangla script.
  - Extensive `#, fuzzy` markers and many untranslated descriptive comment entries (`msgstr ""`).
  - Contains translator inline notes/comments (`# not sure`, `# not appropriate imho`), indicating uncertain mappings.
  - Obsolete `#~` SystemV/legacy entries present.
- **Configuration signals**:
  - `POT-Creation-Date: 2010-08-16`
  - `PO-Revision-Date: 2006-01-17` (much older than template)
  - `Language:` header is empty (missing code).
- **Dependencies**:
  - gettext tooling and merge semantics for fuzzy state.
  - `timezones.h` source keys and tzdb legacy alias set.
- **Integration role**:
  - Provides Bangla timezone labels; likely fallback to English for many explanatory lines due to missing translations.
- **Risks / quality issues observed**:
  - Staleness is high (revision significantly predates template), causing broad fuzzy/untranslated surface.
  - Missing `Language` value may affect tooling/QA pipelines that rely on explicit locale metadata.
  - Multiple likely incorrect fuzzy carry-overs (e.g., unrelated prior translation reused for new key).
- **Study notes**:
  - Treat as **old baseline translation** with incomplete merge resolution.
  - Best remediation order: set metadata correctness (`Language`), clear/confirm fuzzy entries, then fill explanatory comment strings for UX consistency.

