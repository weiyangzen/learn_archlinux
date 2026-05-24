# Research: sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/pt_BR.po

Source group: `group-010115-e16d7e3f5235`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/pl.po`

**Purpose**
Polish (`pl`) gettext catalog for timezone IDs and descriptive timezone comments used by GNOME Date/Time UI.

**Important symbols/config**
- Standard PO header fields are present, with `PO-Revision-Date: 2017-08-23`.
- No plural rules declared (likely unnecessary here since strings are mostly labels, not count-dependent).
- Entries are mapped from `timezones.h` via `#: timezones.h:<line>`.
- Uses comment-context strings like `#. comment for time zone ...` for disambiguating region descriptions.

**Dependencies**
- Gettext PO toolchain (`msgfmt`, `msgmerge`) and generated `timezones.h` source key set.
- Upstream IANA tz identifiers as `msgid` values.

**Integration role**
Provides localized timezone names/descriptions in the GNOME control center datetime panel for Polish users.

**Risks**
- Mostly complete, but some likely lexical/typographic issues remain (example-level: inconsistent place name handling, occasional odd transliterations).
- Because POT base is old (`2010-08-16`), potential drift against newer tzdb aliases/new zones is possible if upstream extraction changed elsewhere.

**Study notes**
- This file appears relatively mature versus others in this group.
- Good baseline for style consistency checks when fixing other locales.

---

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/pt.po`

**Purpose**
European Portuguese (`pt`) timezone localization catalog for GNOME datetime panel.

**Important symbols/config**
- Header includes `Plural-Forms: nplurals=2; plural=(n != 1);`.
- Revision is old (`2010-08-30`).
- Contains active translations plus obsolete entries marked `#~` (SystemV/legacy zones).

**Dependencies**
- Same gettext + `timezones.h` key extraction pipeline.
- tzdb alias set reflected as many historical IDs.

**Integration role**
Portuguese (Portugal) labels in timezone selector and comment text.

**Risks**
- Quality issues likely present:
  - Apparently wrong string mapping: `msgid "iso3166.tab"` -> `msgstr "Fecha aba"` (looks unrelated).
  - Suspect mistranslation: `Asia/Kathmandu` mapped to `Ásia/Áden`.
  - Mixed untranslated/translated style and occasional inconsistent proper-name handling.
- Old revision date suggests limited maintenance and possible stale terminology.

**Study notes**
- Prioritize QA pass with `msgfmt --check` and targeted semantic review for obvious mistranslations.
- Obsolete `#~` entries indicate historical churn; verify current runtime does not rely on removed IDs.

---

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/pt_BR.po`

**Purpose**
Brazilian Portuguese (`pt_BR`) timezone localization catalog for GNOME datetime panel.

**Important symbols/config**
- Header includes `Plural-Forms: nplurals=2; plural=(n > 1);`.
- Revision is old (`2010-09-03`).
- Large direct mapping list from `timezones.h`; includes many translated comment lines and many English-preserved lines.

**Dependencies**
- Gettext pipeline and tz key source list from `timezones.h`.
- Depends on alias-heavy timezone dataset (legacy + canonical).

**Integration role**
Displays timezone names/comments in pt-BR in system settings.

**Risks**
- Noticeable inconsistency and probable defects:
  - Typos in translated labels (example: `Áfrca/Bamaco`).
  - Mixed language output (many comment strings left in English).
  - Inconsistent canonical formatting (spaces/underscores, localized renames, occasional misspellings like `Gambridge Bay`).
- Plural rule `n > 1` may be locale-policy-sensitive; verify against project-wide gettext conventions.

**Study notes**
- Needs normalization pass: spelling, locale style guide, and consistency for geographic names.
- Keep canonical tz IDs intact in `msgid`; avoid accidental semantic changes in `msgstr`.

---

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/ro.po`

**Purpose**
Romanian (`ro`) timezone catalog for GNOME datetime panel.

**Important symbols/config**
- Header is outdated and incomplete:
  - `PO-Revision-Date: 2007-02-05` while POT is `2010-08-16`.
  - `Language:` field is empty.
- Many entries flagged `#, fuzzy`.
- Large number of untranslated comment strings (`msgstr ""`) and partially stale zone mappings.

**Dependencies**
- Standard gettext tooling and `timezones.h` extracted keys.
- Heavy dependence on historic tz aliases increases merge complexity for stale catalogs.

**Integration role**
Intended to provide Romanian timezone UI labels, but current completeness is low.

**Risks**
- High localization quality risk:
  - Numerous fuzzy/missing translations.
  - Potentially incorrect carry-over mappings (fuzzy substitutions to unrelated IDs).
  - Staleness versus source POT and timezone dataset.
- User-facing output likely falls back to English for many descriptive strings.

**Study notes**
- This file is a strong candidate for full refresh via `msgmerge` then systematic translation cleanup.
- Start with fuzzy resolution and mandatory header fixes (`Language`, revision metadata) before stylistic edits.

