# Research: sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/hi.po

Source group: `group-010107-00b6430910b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/he.po`

- **Purpose**
  - Hebrew localization catalog for timezone IDs and timezone-region helper labels used by the GNOME datetime/timezone selector.

- **Important symbols/configuration**
  - Standard gettext PO structure: `msgid` (source key) to `msgstr` (Hebrew string).
  - Header metadata includes `POT-Creation-Date: 2010-08-16`, older `PO-Revision-Date: 2008-10-15`, `Plural-Forms: nplurals=2`.
  - Uses translator flags like `#, fuzzy`; many entries also have empty `msgstr` (untranslated), especially descriptive comment labels.

- **Dependencies**
  - Depends on gettext PO loading and the source key set referenced as `timezones.h:*`.
  - Depends on stable matching of timezone identifiers/aliases (e.g., `Asia/Calcutta`, `America/Atka`).

- **Integration role**
  - Supplies localized display text for timezone picker entries in the GNOME Control Center datetime panel.
  - Includes both canonical zone IDs and human-readable region notes (county/province hints).

- **Risks**
  - High untranslated/fuzzy surface can cause mixed-language UI.
  - Some fuzzy mappings appear semantically wrong (e.g., timezone description keys mapped to unrelated older strings).
  - Very old revision date vs POT date suggests drift and stale aliases likely not fully reconciled.

- **Study notes**
  - Prioritize audit of `fuzzy` and empty `msgstr` entries first.
  - Validate semantic descriptions (not just transliteration of zone IDs).
  - Compare against newer locale files to reduce legacy alias noise.

---

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/hi.po`

- **Purpose**
  - Hindi localization for timezone identifiers and explanatory labels in the same datetime/timezone UI path.

- **Important symbols/configuration**
  - Complete gettext PO header with `Language: hi`, revision `2010-12-06`, `Plural-Forms: nplurals=2`.
  - Contains broad coverage of `msgid`/`msgstr` pairs with far fewer visible empty entries than `he.po`.
  - Includes long descriptive strings for regional distinctions (e.g., US/Canada/Mexico subregions).

- **Dependencies**
  - Same gettext + `timezones.h` key dependency.
  - Relies on zone alias compatibility (legacy names retained in source keys).

- **Integration role**
  - Likely one of the more complete locale catalogs for Hindi users in timezone selection UI.

- **Risks**
  - Quality issues in specific translations/transliterations can mislead users even when non-empty:
    - Example patterns: probable typo/mismatch entries (e.g., `America/Cuiaba` rendered close to “Cuba”), possible geography-name transliteration drift.
  - Legacy keys may remain translated while modern canonical keys evolve.

- **Study notes**
  - Treat as mostly complete baseline, then run targeted QA for suspicious transliterations and semantic mismatches.
  - Cross-check duplicated-country zones (e.g., Chile entries) for accidental copy mistakes.

---

## `sources/desktop/gnome-control-center/panels/system/datetime/po-timezones/hr.po`

- **Purpose**
  - Croatian localization catalog for timezone list and timezone annotations.

- **Important symbols/configuration**
  - PO header indicates older revision (`2007-06-04`) than POT date (`2010-08-16`), no explicit `Language:` value set.
  - Heavy presence of `#, fuzzy` and many empty `msgstr` for descriptive labels.
  - Mixture of localized exonyms (`Europa/Beč`) and direct transliterations/English carryover.

- **Dependencies**
  - Gettext runtime and `timezones.h` source key alignment.
  - Correct behavior depends on how UI handles fuzzy/untranslated entries.

- **Integration role**
  - Provides Croatian labels in timezone chooser, but appears partially maintained after template updates.

- **Risks**
  - Outdated and fuzzy-heavy state risks incorrect or fallback-English strings in UI.
  - Some fuzzy replacements suggest wrong carry-over from unrelated entries.
  - Missing translations for regional disambiguation comments reduce usability where multiple zones share similar names.

- **Study notes**
  - Prioritize de-fuzzing and filling empty descriptive labels.
  - Reconcile old Croatian naming conventions with current timezone nomenclature.
  - Header cleanup (`Language`, translator metadata consistency) would improve maintainability.

