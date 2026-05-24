# Research: sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/pa.po

Source group: `group-010114-32bd214ea4de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/nn.po`

- **Purpose**: Nynorsk (`nn`) gettext catalog for timezone labels/descriptions used by GNOME Control Center Date & Time panel.
- **Important symbols/config**:
  - Standard PO header metadata (`Project-Id-Version: timezones`, `POT-Creation-Date: 2010-08-16`).
  - `#: timezones.h:<line>` references indicate extraction source keys.
  - `msgid` values are IANA timezone IDs and helper region comments (e.g., “most locations”).
- **Dependencies**:
  - GNU gettext PO toolchain.
  - Upstream timezone key list generated from `timezones.h` (itself aligned to tzdb naming at generation time).
- **Integration role**:
  - Runtime locale lookup layer; if translated, UI can show localized timezone strings.
  - Here, almost all `msgstr` are empty, so runtime will mostly fall back to English/source strings.
- **Risks**:
  - Very stale metadata (`PO-Revision-Date: 2001` vs POT 2010) suggests this file is effectively unmaintained.
  - Empty translations reduce localization quality for `nn`.
  - Legacy aliases in source keys (e.g., older timezone names) can drift from modern tzdb naming.
- **Study notes**:
  - Treat this as a mostly untranslated baseline.
  - Compare against active locales to estimate completion and decide whether to retire/update.

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/or.po`

- **Purpose**: Oriya/Odia (`or`) translation catalog for timezone IDs and descriptive comments in Date & Time UI.
- **Important symbols/config**:
  - Header includes `Language: or`, `Plural-Forms: nplurals=2; plural=(n!=1);`, generator `Lokalize 1.1`.
  - Dense mapping of `msgid` timezone keys to localized `msgstr`.
- **Dependencies**:
  - gettext runtime and compilation (`msgfmt`) pipeline.
  - Source key stability from `timezones.h`.
- **Integration role**:
  - Provides localized display names in timezone picker/search for Odia users.
  - Also localizes disambiguation comments (“Central Time - …”, “most locations”).
- **Risks**:
  - Quality inconsistencies and likely mistranslations (e.g., `GB` rendered as “ଗିଗା-ବାଇଟ”; `Australia/ACT` mapped to an Atlantic-prefixed value).
  - Some strings appear transliterated inaccurately or semantically altered, which can hurt timezone selection accuracy.
  - File age (2010-era source) implies potential mismatch with current tzdb alias set.
- **Study notes**:
  - Needs linguistic QA, especially short codes/abbreviations and country-region semantics.
  - High-value checks: canonical IDs, abbreviations (`GB`, `UTC`, `GMT*`), and region comments used for disambiguation.

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/pa.po`

- **Purpose**: Punjabi (`pa`) gettext catalog for timezone list localization in GNOME datetime panel.
- **Important symbols/config**:
  - Header includes `Language: pa`, `Plural-Forms: nplurals=2; plural=n != 1;`, `Lokalize 1.1`.
  - Extensive `msgid`→`msgstr` coverage for timezone IDs and helper descriptions.
- **Dependencies**:
  - gettext PO/MO workflow and GNOME i18n loading.
  - `timezones.h` extraction references as source-of-truth key inventory.
- **Integration role**:
  - Enables Punjabi timezone browsing and disambiguation in UI.
  - Localizes both timezone IDs and explanatory comments used in selection dialogs.
- **Risks**:
  - Noticeable translation noise/typos and apparent wrong mappings (e.g., `Asia/Ho_Chi_Minh` translated as Chongqing-like text).
  - Inconsistent transliteration can reduce searchability/usability.
  - Staleness risk from older timezone aliases and historical labels.
- **Study notes**:
  - Prioritize QA for high-ambiguity regions (North America, Russia, Australia) and reused descriptors (“most locations”, “mainland”).
  - Validate that canonical timezone IDs remain recognizable and not conflated across entries.

