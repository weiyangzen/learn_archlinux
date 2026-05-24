# Research: sources/base-system/glibc/localedata/locales/gl_ES@euro

Source group: `group-002387-3144d3c21370`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/localedata/locales/gl_ES`
- **Purpose:** Base Galician (Spain) locale; mostly Spanish structural conventions with Galician text for messages/time/address.
- **Important symbols/config:** `LC_MESSAGES` (`yesstr "si"`, `nostr "non"`), EUR monetary fields, comma decimal in `LC_NUMERIC`, localized weekdays/months in `LC_TIME`.
- **Dependencies:** `copy "es_ES"` for `LC_COLLATE`/`LC_CTYPE`; `copy "i18n"` for `LC_PAPER`/`LC_MEASUREMENT`.
- **Integration role:** Acts as the canonical Galician source that variant locales (e.g., `gl_ES@euro`) reuse.
- **Risks:** Numeric grouping disabled (`grouping -1`), legacy date patterns (`%d//%m//%y`) may differ from modern app expectations.
- **Study notes:** Good example of partial override model: inherit broad behavior, replace user-facing language strings.

### `sources/base-system/glibc/localedata/locales/gl_ES@euro`
- **Purpose:** Euro variant wrapper for Galician Spain locale.
- **Important symbols/config:** Minimal definitions; almost every category `copy "gl_ES"` except `LC_COLLATE` from `es_ES`.
- **Dependencies:** Hard dependency on `gl_ES`; indirect dependencies of `gl_ES` apply.
- **Integration role:** Compatibility alias/variant entrypoint for locale selection with `@euro`.
- **Risks:** If `gl_ES` changes, this variant silently changes too; little independent behavior.
- **Study notes:** Demonstrates glibc locale layering via copy-only variant files.

### `sources/base-system/glibc/localedata/locales/gu_IN`
- **Purpose:** Gujarati locale for India with script-specific digits and localized time/messages/name/address.
- **Important symbols/config:** `outdigit <U0AE6>..<U0AEF>`, `map to_inpunct` for Gujarati digit input, Gujarati `LC_TIME`, `yesstr "હા"`.
- **Dependencies:** `copy "i18n"` in `LC_CTYPE`; `copy "iso14651_t1"` collation; heavy reuse of `hi_IN` for monetary/numeric/paper/telephone/measurement.
- **Integration role:** Extends Hindi/India infrastructure while swapping language/script-facing categories.
- **Risks:** Mixed provenance (“copied from hi_IN”) can propagate non-Gujarati conventions; transliteration limited to combining rules.
- **Study notes:** Key file for understanding glibc alternate-digit I/O (`%Id` parsing behavior).

### `sources/base-system/glibc/localedata/locales/gv_GB`
- **Purpose:** Manx Gaelic locale for UK (marked unofficial/experimental).
- **Important symbols/config:** Localized `LC_TIME`, GBP monetary format, Manx address/language names.
- **Dependencies:** `copy "i18n"` (`LC_CTYPE`, paper/measurement), `copy "iso14651_t1"` collation.
- **Integration role:** Adds minority-language regional support while keeping international defaults for generic categories.
- **Risks:** Explicit “UNOFFICIAL; EXPERIMENTAL” comment; potential linguistic/orthographic instability.
- **Study notes:** Useful for auditing how glibc hosts community-contributed locales with caution flags.

### `sources/base-system/glibc/localedata/locales/ha_NG`
- **Purpose:** Hausa locale for Nigeria with custom collation for hooked letters and digraph ordering.
- **Important symbols/config:** Complex `LC_COLLATE` definitions (`ɓ/ɗ/ƙ`, `sh`, `ts`, `ƴ` variants), Hausa `LC_TIME`, `yesstr "i"`, `nostr "aʼa"`.
- **Dependencies:** Base behavior from `en_NG` for CTYPE/monetary/numeric/telephone/paper/measurement/name.
- **Integration role:** Major language-specific contribution is sorting; other national defaults inherited from English Nigeria.
- **Risks:** `FIXME` markers; comments indicate uncertainty and borrowed address notes (mentions South Africa), raising quality concerns.
- **Study notes:** Strong reference for CLDR-to-glibc collation translation patterns.

### `sources/base-system/glibc/localedata/locales/hak_TW`
- **Purpose:** Hakka Chinese locale for Taiwan (UTF-8 oriented).
- **Important symbols/config:** Custom `hanzi` class in `LC_CTYPE`; ROC era rules in `LC_TIME`; TWD monetary; Chinese-formatted date/time and honorifics.
- **Dependencies:** `copy "i18n"` for CTYPE baseline/paper/measurement; `copy "iso14651_t1"` for collation.
- **Integration role:** Provides language-specific East Asian formatting including era-based calendaring.
- **Risks:** Numeric grouping is `4` (nonstandard vs many systems expecting 3); may surprise parsers/UI assumptions.
- **Study notes:** Valuable for studying era handling (`%EC%Ey`) and script-specific character class extension.

### `sources/base-system/glibc/localedata/locales/he_IL`
- **Purpose:** Hebrew locale for Israel, successor to legacy `iw_IL`.
- **Important symbols/config:** ILS (`₪`) monetary config, Hebrew weekday/month names, Hebrew yes/no (`כן`/`לא`), multiple international dial prefixes in `int_select`.
- **Dependencies:** `copy "i18n"` CTYPE/paper/measurement; `copy "iso14651_t1"` collation.
- **Integration role:** Canonical Hebrew-locale entry aligned with updated ISO language code (`he`).
- **Risks:** Mixed historical conventions (e.g., AM/PM Latin tokens, old-style date formats) may not match modern Hebrew UX norms.
- **Study notes:** Includes explicit migration context from `iw` to `he`, important for legacy compatibility analysis.

### `sources/base-system/glibc/localedata/locales/hi_IN`
- **Purpose:** Hindi locale for India; foundational locale reused by several Indian-language locales.
- **Important symbols/config:** Devanagari `outdigit` and `to_inpunct` mapping, INR with Indian monetary grouping `3;2`, Hindi `LC_TIME` and messages.
- **Dependencies:** `copy "i18n"` CTYPE/paper/measurement; `copy "iso14651_t1"` collation.
- **Integration role:** Acts as a regional template (`gu_IN`, `hne_IN` reuse multiple categories).
- **Risks:** `LC_NUMERIC` grouping is plain `3`, while monetary uses Indian grouping `3;2`; app behavior may diverge between numeric and currency displays.
- **Study notes:** Core file for Indian locale inheritance and script-digit input/output behavior.

### `sources/base-system/glibc/localedata/locales/hif_FJ`
- **Purpose:** Fiji Hindi locale (Latin-script oriented) for Fiji.
- **Important symbols/config:** Localized weekday names transliterated in Latin script; `FJD`/`FJ$` monetary; Hindi-like messages (`Haan`/`Nahi`).
- **Dependencies:** `copy "i18n"` CTYPE/paper/measurement; `copy "iso14651_t1"` collation; `copy "hi_IN"` numeric.
- **Integration role:** Lightweight adaptation combining Fiji regional data with Hindi-derived linguistic choices.
- **Risks:** Incomplete ISO fields (`lang_ab`/`lang_lib` empty), comments cite Wikipedia; metadata quality may be uneven.
- **Study notes:** Good example of newly-added locale with partial standards coverage and pragmatic reuse.

### `sources/base-system/glibc/localedata/locales/hne_IN`
- **Purpose:** Chhattisgarhi locale for India, largely derived from Hindi.
- **Important symbols/config:** Most categories copied from `hi_IN`; customized `LC_TIME`, `LC_MESSAGES`, `LC_NAME`, partial `LC_ADDRESS`.
- **Dependencies:** Strong dependency on `hi_IN` across CTYPE/collate/monetary/numeric/paper/telephone/measurement.
- **Integration role:** Regional language overlay with minimal independent infrastructure.
- **Risks:** `LC_ADDRESS` lacks some language code fields present in other locales; consistency gaps possible.
- **Study notes:** Illustrates “clone-and-localize” approach used for closely related language locales.

### `sources/base-system/glibc/localedata/locales/hr_HR`
- **Purpose:** Croatian locale for Croatia with modernized updates (revision 2.4, 2022).
- **Important symbols/config:** Advanced Croatian collation (č/ć, dž, lj, nj, đ, š, ž including titlecase variants), EUR monetary, grammatical month handling (`mon` genitive + `alt_mon` nominative).
- **Dependencies:** `copy "i18n"` CTYPE/paper/measurement; `copy "iso14651_t1"` collation base.
- **Integration role:** High-quality language-specific collation and date grammar reference for Slavic locales.
- **Risks:** Collation complexity increases maintenance risk and regression potential in sort behavior.
- **Study notes:** Strong example of CLDR-informed tailoring plus locale-specific grammatical date forms.

### `sources/base-system/glibc/localedata/locales/hrx_BR`
- **Purpose:** Hunsrik/Hunsrickisch locale for Brazil (new, revision 0.1 in 2026).
- **Important symbols/config:** Reuses `pt_BR` for collation/monetary/numeric/telephone; custom messages (`ia`/`nee`) and Hunsrik `LC_TIME`.
- **Dependencies:** `copy "pt_BR"` in key regional categories; `copy "i18n"` for ctype/paper/measurement.
- **Integration role:** Early-stage minority-language locale leveraging Portuguese-Brazil standards.
- **Risks:** New locale with minimal custom tailoring; empty `lang_ab`; potential orthography/standardization churn.
- **Study notes:** Useful to track recent locale onboarding style and metadata completeness expectations.

### `sources/base-system/glibc/localedata/locales/hsb_DE`
- **Purpose:** Upper Sorbian locale for Germany with custom collation and localized text categories.
- **Important symbols/config:** Tailored collation for `č/ć/ě/ch/ł/ř/š/ž/ź` and `dź` digraph; Sorbian messages and names.
- **Dependencies:** `copy "iso14651_t1"` collation base; `copy "de_DE"` for monetary/numeric/paper/telephone/measurement.
- **Integration role:** Language-specific sorting atop German regional defaults.
- **Risks:** File comments note CLDR/index inconsistencies; implemented policy choice may differ from some user expectations.
- **Study notes:** Good case for documenting decisions when standards/data sources conflict.

### `sources/base-system/glibc/localedata/locales/ht_HT`
- **Purpose:** Haitian Creole locale for Haiti.
- **Important symbols/config:** Localized month/day names; comma decimal; narrow no-break space thousands separator (`" "`); HTG monetary; Creole address fields.
- **Dependencies:** `copy "i18n"` CTYPE/paper/measurement; `copy "iso14651_t1"` collation.
- **Integration role:** Provides complete end-user localization rather than heavy inheritance from another national locale.
- **Risks:** Use of narrow NBSP separators may break software expecting ASCII space/comma-only grouping.
- **Study notes:** Helpful for testing Unicode whitespace handling in numeric/monetary parsing/rendering.

### `sources/base-system/glibc/localedata/locales/hu_HU`
- **Purpose:** Hungarian locale for Hungary with very detailed multi-character collation logic.
- **Important symbols/config:** Extensive `LC_COLLATE` for Hungarian digraph/trigraph letters (`cs`, `dz`, `dzs`, `gy`, `ly`, `ny`, `sz`, `ty`, `zs`) plus accent handling (`ö/ő`, `ü/ű`) and case/compound weighting; custom transliterations in `LC_CTYPE`.
- **Dependencies:** `copy "iso14651_t1"` collate base and `copy "i18n"` for CTYPE/paper/measurement.
- **Integration role:** One of glibc’s most complex collation tailorings; reference for advanced language-specific sort semantics.
- **Risks:** High complexity is error-prone and hard to audit; subtle tokenization/order regressions are possible.
- **Study notes:** Prime candidate for targeted collation tests and documentation review before any edits.

### `sources/base-system/glibc/localedata/locales/hy_AM`
- **Purpose:** Armenian locale for Armenia with Armenian-script time/messages/address metadata.
- **Important symbols/config:** AMD symbol `֏`, Armenian month/day names including `alt_mon`/`mon`, Armenian yes/no.
- **Dependencies:** `copy "iso14651_t1"` collation, `copy "i18n"` CTYPE/measurement/paper.
- **Integration role:** Baseline Armenian regional locale; comments discuss potential dialect-specific future variants.
- **Risks:** Contains typos and FIXME-like issues (e.g., “IMORTANT”, `postal_fmt` has suspicious `5e`, `%C` token); quality debt likely.
- **Study notes:** High-value file for cleanup pass; preserve intent around dialect note while fixing obvious format defects carefully.

### `sources/base-system/glibc/localedata/locales/i18n`
- **Purpose:** Global fallback/template locale implementing ISO-style defaults for all locale categories.
- **Important symbols/config:** `LC_CTYPE` from `i18n_ctype`; huge `LC_COLLATE` symbol taxonomy then `copy "iso14651_t1"`; generic monetary (`XDR`, unknown defaults `-1`), ISO-like time/date (`%F`, `%T`), metric measurement.
- **Dependencies:** Core includes/copies: `i18n_ctype`, `translit_neutral`, `iso14651_t1`.
- **Integration role:** Foundational building block inherited by many locales for baseline behavior and transliteration/collation infrastructure.
- **Risks:** Central dependency means regressions here cascade widely; large symbol surface increases maintenance complexity.
- **Study notes:** Treat as infrastructure, not locale-specific content; changes require broad cross-locale regression testing.

