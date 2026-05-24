# Research: sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/gl.po

Source group: `group-010106-8c7171f3d347`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/fr.po`

- **Purpose**: French gettext catalog for timezone IDs and explanatory timezone comments used by the GNOME Date & Time panel.
- **Important symbols/configuration**:
  - Standard PO header with `Language: fr`, `Plural-Forms: nplurals=2; plural=(n > 1);`.
  - `msgid` entries are timezone keys (from `timezones.h`), `msgstr` are localized display strings.
  - Includes translator comments and one obsolete entry (`#~ msgid "US/Pacific-New"`).
- **Dependencies**:
  - Gettext PO toolchain.
  - Upstream `timezones.h` extraction source and IANA tz naming conventions.
- **Integration role**:
  - Supplies French labels in timezone selection UI; comments like `"most locations"` become user-facing disambiguation text.
- **Risks**:
  - At least one untranslated active string (`"Mexican Central Time - Bahia de Banderas"` has empty `msgstr`).
  - Aging catalog metadata (`POT-Creation-Date`/revisions around 2010) suggests possible drift from modern tz database naming.
  - Minor consistency issues (mixed transliteration/orthography choices).
- **Study notes**:
  - Coverage is broadly high versus `gl.po`.
  - Contains many legacy timezone aliases (`Asia/Calcutta`, `US/*`, `Etc/*`) indicating backward-compatibility surface.

---

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/gl.po`

- **Purpose**: Galician timezone localization catalog for the same Date & Time timezone dataset.
- **Important symbols/configuration**:
  - Header is weak/incomplete: `Language:` empty, `Last-Translator:` empty, old `PO-Revision-Date: 2006`.
  - Heavy use of `#, fuzzy`; many `msgstr ""` for comment strings and several mismapped fuzzy translations.
  - Includes obsolete `#~ SystemV/*` and `US/Pacific-New` entries.
- **Dependencies**:
  - Same gettext + `timezones.h` source dependency.
  - Relies on translator QA to resolve fuzzy status before reliable runtime display.
- **Integration role**:
  - Intended to provide Galician labels, but quality gaps mean many strings will likely fall back to source English or incorrect localized text.
- **Risks**:
  - High correctness risk: fuzzy/wrong mappings (example patterns: unrelated replacement strings).
  - High completeness risk: many disambiguation comments untranslated, reducing usability in ambiguous timezone regions.
  - Metadata staleness vs 2010 template indicates potential maintenance abandonment.
- **Study notes**:
  - This file is the clear outlier and likely needs full refresh/merge with current POT plus focused reviewer pass.

---

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/gu.po`

- **Purpose**: Gujarati localization of timezone names and explanatory region strings for GNOME timezone selection.
- **Important symbols/configuration**:
  - Header is complete: `Language: gu`, `Plural-Forms: nplurals=2; plural=(n != 1);`, recent-for-file revision (`2010-12-06`).
  - Near-complete `msgid`/`msgstr` coverage, including many explanatory comment entries.
  - No visible active fuzzy/untranslated blocks in provided content.
- **Dependencies**:
  - Standard gettext tooling and `timezones.h` source extraction.
  - Consumes same legacy + canonical tz identifiers as other locale catalogs.
- **Integration role**:
  - Provides full Gujarati UI labels for timezone picker, including region disambiguators.
- **Risks**:
  - Like other files, age implies possible mismatch with current tz naming/geo-political terminology.
  - Some transliterations/wording may be stylistically inconsistent, but much lower risk than `gl.po`.
- **Study notes**:
  - Appears substantially more maintained and production-ready than `gl.po`.
  - Good candidate as a “high-coverage locale” reference when auditing missing entries in other languages.

