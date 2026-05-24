# Research: sources/base-system/glibc/localedata/locales/sd_IN@devanagari

Source group: `group-002391-dc8f35dfc8f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `mnw_MM`
- **Purpose:** Mon language locale for Myanmar with native script-heavy `LC_TIME`, yes/no messages, and naming/address data.
- **Key definitions:** Myanmar digit handling via `outdigit <U1040>..<U1049>` and `map to_inpunct`; custom `alt_digits` 00–99; localized `am_pm`, `yesexpr/noexpr`, personal titles.
- **Dependencies:** `LC_CTYPE/PAPER/MEASUREMENT` from `i18n`; `LC_COLLATE` from `iso14651_t1`; `LC_TELEPHONE` from `my_MM`.
- **Integration role:** Full locale used by libc formatting/parsing for Mon UI and data entry in Myanmar.
- **Risks/study notes:** Depends on `my_MM` phone defaults; large `alt_digits` block and regexes are error-prone if edited.

### `mr_IN`
- **Purpose:** Marathi locale for India with detailed Devanagari collation tailoring.
- **Key definitions:** `LC_COLLATE` adds symbols/elements for `anusvara/candrabindu/visarga`, `ळ`, `क्ष`, `ज्ञ`, plus legacy `श्र`; localized Marathi date/time and yes/no.
- **Dependencies:** `LC_CTYPE`, `LC_MONETARY`, `LC_NUMERIC`, `LC_PAPER`, `LC_TELEPHONE`, `LC_MEASUREMENT` from `hi_IN`; base collation `iso14651_t1`.
- **Integration role:** Ensures culturally expected Marathi sort order and display behavior.
- **Risks/study notes:** Mixes CLDR-based rules with legacy glibc behavior (`श्र`), so interoperability with other stacks may differ.

### `ms_MY`
- **Purpose:** Malay locale for Malaysia.
- **Key definitions:** `MYR`/`RM` monetary rules, 24-hour time (`t_fmt_ampm ""`), Monday as `first_weekday 2`, Malay day/month names.
- **Dependencies:** Mostly standalone; `LC_CTYPE`/`COLLATE` from `i18n`/`iso14651_t1`; transliteration includes `translit_combining`.
- **Integration role:** Baseline Malay regional formatting.
- **Risks/study notes:** `LC_NAME` has likely typo/inconsistency (`"Eecik"`, lowercase `"cik"`).

### `mt_MT`
- **Purpose:** Maltese locale for Malta with strong collation customization.
- **Key definitions:** Tailored sorting for `ċ ġ għ ħ ż` and `għ` digraph handling; EUR monetary config; Maltese weekday/month names.
- **Dependencies:** Base collation `iso14651_t1`; several categories from `i18n`.
- **Integration role:** Proper Maltese lexical ordering and regional formats.
- **Risks/study notes:** Digraph treatment (`għ` as one letter) is sensitive; editing reorder blocks can break sort stability.

### `my_MM`
- **Purpose:** Burmese locale for Myanmar.
- **Key definitions:** Myanmar digits in `LC_CTYPE`; extensive `alt_digits`; Burmese `am_pm`; telephone, address, and honorific name fields.
- **Dependencies:** `LC_COLLATE` from `iso14651_t1`; many categories local; others from `i18n`.
- **Integration role:** Core upstream locale that other Myanmar variants reuse (e.g., `mnw_MM`, `shn_MM` for some categories).
- **Risks/study notes:** Comment notes `%OC` needs `strftime` support patch; legacy assumptions may diverge across libc versions.

### `nan_TW`
- **Purpose:** Min Nan Chinese locale for Taiwan in Han script.
- **Key definitions:** Hanzi class in `LC_CTYPE`; ROC era definitions in `LC_TIME`; grouping size `4` in numeric/monetary; Taiwanese Chinese yes/no regex tokens.
- **Dependencies:** Collation from `iso14651_t1`; several categories from `i18n`.
- **Integration role:** Script-native Min Nan formatting with Taiwanese conventions.
- **Risks/study notes:** Era formatting and grouping-by-4 are unusual outside this locale; test UI assumptions.

### `nan_TW@latin`
- **Purpose:** Latin-script Min Nan variant for Taiwan.
- **Key definitions:** Collation adds `o͘` and superscript `ⁿ`; Romanized day/month names and `am_pm`; yes/no in Latin script.
- **Dependencies:** Monetary/numeric/telephone from `zh_TW`; paper/measurement from `nan_TW`; collation base `iso14651_t1`.
- **Integration role:** Romanization-friendly locale for Min Nan users.
- **Risks/study notes:** Mixed inheritance (`zh_TW` + `nan_TW`) can produce cross-style behavior.

### `nb_NO`
- **Purpose:** Norwegian Bokmål locale for Norway.
- **Key definitions:** Rich CLDR-like collation for `Æ Ø Å` and variants (`aa`, diacritics); thin-space thousands separators; Norwegian date/time wording (`kl.`).
- **Dependencies:** Base `iso14651_t1`, `i18n` with custom transliteration for Nordic letters.
- **Integration role:** Primary Norwegian base locale reused by `nn_NO`.
- **Risks/study notes:** Collation and transliteration are tightly coupled; numeric separators use narrow no-break space.

### `nds_DE`
- **Purpose:** Low German locale for Germany.
- **Key definitions:** Localized `LC_TIME` and yes/no strings; country/language names in Low German.
- **Dependencies:** `LC_CTYPE` from `en_DK`; many functional categories from `de_DE`; collation from `iso14651_t1`.
- **Integration role:** Lightweight regional overlay on German defaults.
- **Risks/study notes:** Heavy inheritance means non-time behavior largely German, not fully Low German-specific.

### `nds_NL`
- **Purpose:** Low Saxon locale for Netherlands.
- **Key definitions:** Localized week/month names and yes/no; country/language strings.
- **Dependencies:** `LC_CTYPE` from `en_DK`; monetary/numeric/paper/etc. from `nl_NL`; collation `iso14651_t1`.
- **Integration role:** Dutch-region Low Saxon variant parallel to `nds_DE`.
- **Risks/study notes:** Similar inheritance caveat: substantial behavior comes from Dutch base locales.

### `ne_NP`
- **Purpose:** Nepali locale for Nepal.
- **Key definitions:** Nepali day/month and `पूर्वाह्न/अपराह्न`; `NPR`/`रू` monetary fields; Devanagari strings.
- **Dependencies:** Base `i18n` + `translit_combining`; collation `iso14651_t1`.
- **Integration role:** Full Nepali regional formatting.
- **Risks/study notes:** Uses Latin digits/decimal separators, not Nepali digit `outdigit` mapping.

### `nhn_MX`
- **Purpose:** Central Nahuatl locale for Mexico.
- **Key definitions:** Nahuatl day names and yes/no (`quema`/`ahmo`); Spanish month names; Nahuatl language/country labels.
- **Dependencies:** Monetary/numeric/paper/telephone/measurement/name from `es_MX`; collation from `iso14651_t1`.
- **Integration role:** Hybrid locale where lexical UI is Nahuatl but many regional mechanics stay Mexican Spanish.
- **Risks/study notes:** Mixed-language design is intentional but may surprise applications expecting full translation.

### `niu_NU`
- **Purpose:** Niuean locale for Niue.
- **Key definitions:** Niuean day/month strings; AM/PM in English; yes/no includes macron variants.
- **Dependencies:** Numeric/monetary/paper/measurement/name from `en_NZ`; collation `iso14651_t1`.
- **Integration role:** Core Niuean base used by `niu_NZ` for shared language data.
- **Risks/study notes:** Inherits many NZ English defaults; validate cultural fit for non-time categories.

### `niu_NZ`
- **Purpose:** Niuean locale for New Zealand.
- **Key definitions:** Reuses `LC_TIME` and `LC_MESSAGES` from `niu_NU`; NZ-specific address metadata.
- **Dependencies:** Most infrastructure from `en_NZ`; language pieces from `niu_NU`.
- **Integration role:** Regional fork with minimal duplication.
- **Risks/study notes:** `LC_ADDRESS` lacks explicit `country_name`; relies on partial fields only.

### `nl_AW`
- **Purpose:** Dutch locale for Aruba.
- **Key definitions:** `AWG`/`Afl.` monetary overrides; Aruba date/time variants and telephone prefix.
- **Dependencies:** Most categories copy `nl_NL`; collation via `nl_NL`.
- **Integration role:** Regionalization of Dutch for Aruban currency and telecom.
- **Risks/study notes:** `postal_fmt` contains `%%z` sequence (likely typo); telephone marked `FIXME`.

### `nl_BE`
- **Purpose:** Flemish/Dutch locale for Belgium.
- **Key definitions:** Dutch `LC_TIME`; `LC_NUMERIC/PAPER/TELEPHONE/MEASUREMENT` from `fr_BE`; Belgian country metadata.
- **Dependencies:** Mixed inheritance from `nl_NL`, `fr_BE`, and `iso14651_t1`.
- **Integration role:** Reflects Belgian cross-linguistic formatting conventions.
- **Risks/study notes:** Hybrid sources can produce non-intuitive combinations (Dutch language with French numeric style).

### `nl_BE@euro`
- **Purpose:** Euro variant for Dutch Belgium locale.
- **Key definitions:** Mainly `copy`-through locale; monetary specifically from `fr_BE@euro`.
- **Dependencies:** `nl_BE` and `fr_BE@euro`.
- **Integration role:** Legacy alias for euro-era compatibility.
- **Risks/study notes:** Pure indirection; behavior tracks dependencies entirely.

### `nl_NL`
- **Purpose:** Main Dutch locale for Netherlands.
- **Key definitions:** EUR monetary, comma decimals/dot thousands, Dutch date/time and naming conventions.
- **Dependencies:** Base `i18n`, collation `iso14651_t1`, transliteration combining.
- **Integration role:** Canonical Dutch base reused by Aruba/Belgium/euro variants.
- **Risks/study notes:** Numeric `grouping 3` and no-thousand suppression not used; straightforward modern baseline.

### `nl_NL@euro`
- **Purpose:** Euro variant alias of `nl_NL`.
- **Key definitions:** All categories copied from `nl_NL` except independent identification.
- **Dependencies:** `nl_NL`.
- **Integration role:** Backward-compatible locale naming.
- **Risks/study notes:** Redundant by design.

### `nn_NO`
- **Purpose:** Norwegian Nynorsk locale.
- **Key definitions:** Nynorsk day/month names and some monetary position differences vs Bokmål.
- **Dependencies:** `LC_CTYPE`, `LC_COLLATE`, and many categories from `nb_NO`.
- **Integration role:** Language-layer variant on Bokmål infrastructure.
- **Risks/study notes:** Monetary spacing/sign rules differ from `nb_NO`; verify application expectations.

### `nr_ZA`
- **Purpose:** Southern Ndebele locale for South Africa.
- **Key definitions:** Localized time strings; many `FIXME` placeholders in name/address; yes/no regex only.
- **Dependencies:** Monetary/numeric/paper/telephone/measurement from `en_ZA`; collation `iso14651_t1`.
- **Integration role:** Early-stage localization with partial completion.
- **Risks/study notes:** Incomplete `LC_NAME` and sparse message strings; quality debt documented in changelog.

### `nso_ZA`
- **Purpose:** Northern Sotho locale for South Africa.
- **Key definitions:** Localized weekdays/months; `yes/noexpr` present, but many name fields FIXME.
- **Dependencies:** Core formatting inherited from `en_ZA` for several categories.
- **Integration role:** Similar structure to `nr_ZA` for another SA language.
- **Risks/study notes:** `lang_ab` empty in address; partial metadata completeness issues.

### `oc_FR`
- **Purpose:** Occitan locale for France.
- **Key definitions:** Distinct `alt_mon` vs grammatical `mon` forms; yes/no with `òc`; collation copied from `ca_ES`.
- **Dependencies:** Monetary/numeric/paper/measurement/telephone from `fr_FR`; collation from Catalan locale.
- **Integration role:** Occitan linguistic layer on French regional mechanics.
- **Risks/study notes:** `postal_fmt` includes unusual `%C`; verify compatibility with locale parser expectations.

### `om_ET`
- **Purpose:** Oromo locale for Ethiopia.
- **Key definitions:** Ethiopian regional settings plus Oromo language categories; address explicitly set for Ethiopia.
- **Dependencies:** `LC_COLLATE` copies `am_ET` then `om_KE`; many categories from `ti_ET`; time/messages/name from `om_KE`.
- **Integration role:** Composite locale combining Oromo language with Ethiopian national defaults.
- **Risks/study notes:** Multiple `copy` statements in one category depend on merge semantics; audit for precedence surprises.

### `om_KE`
- **Purpose:** Oromo locale for Kenya with detailed digraph collation.
- **Key definitions:** CLDR-like collation for `ch dh kh ny ph sh`; KES monetary; Oromo day/month names.
- **Dependencies:** Base `iso14651_t1` + i18n transliteration; Kenya-specific numeric/telephone/address fields local.
- **Integration role:** Source locale for Oromo linguistic data reused by `om_ET`.
- **Risks/study notes:** Digraph order is central; accidental reorder changes will break lexical correctness.

### `or_IN`
- **Purpose:** Odia locale for India.
- **Key definitions:** Odia `outdigit` mapping; advanced collation for candrabindu/anusvara/visarga and `କ୍ଷ`, `ୟ`; Indian grouping `3;2`; `alt_digits` 0–99 in Odia.
- **Dependencies:** Monetary/paper/measurement/telephone from `hi_IN`; collation base `iso14651_t1`.
- **Integration role:** Rich script-aware locale for Odia data entry and sorting.
- **Risks/study notes:** High-complexity collation and digit tables; requires careful regression testing.

### `os_RU`
- **Purpose:** Ossetian locale for Russia.
- **Key definitions:** Custom collation for `ӕ/Ӕ` near Cyrillic `а`; Ossetian day/month names; yes/no in Ossetian.
- **Dependencies:** Monetary/numeric/paper/telephone/measurement/name from `ru_RU`.
- **Integration role:** Language overlay on Russian regional infrastructure.
- **Risks/study notes:** Date in identification (`2000-06-29`) conflicts with header comment history; metadata may be stale.

### `pa_IN`
- **Purpose:** Punjabi (Gurmukhi) locale for India.
- **Key definitions:** Gurmukhi digit `outdigit` and parse map; Punjabi day/month, messages, address/name fields.
- **Dependencies:** Monetary/numeric/paper/telephone/measurement from `hi_IN`; collation base `iso14651_t1`.
- **Integration role:** Indian Punjabi localization for script-aware I/O.
- **Risks/study notes:** No custom collation tailoring for Punjabi-specific lexical order beyond base template.

### `pa_PK`
- **Purpose:** Punjabi (Shahmukhi) locale for Pakistan.
- **Key definitions:** Arabic-script time strings, RTL calendar direction (`cal_direction 3`), custom transliteration fixes for script variants.
- **Dependencies:** Monetary/numeric/paper/measurement/name/telephone from `ur_PK`; collation from `en_DK`.
- **Integration role:** Punjabi-in-Arabic-script environment with Urdu regional conventions.
- **Risks/study notes:** Collation inheritance from `en_DK` is likely linguistically weak; metadata comments indicate draft-era decisions.

### `pap_AW`
- **Purpose:** Papiamento locale for Aruba.
- **Key definitions:** Papiamento day/month names, yes/no `sí/nò`, `AWG` monetary with `ƒ`, no thousands grouping (`-1`).
- **Dependencies:** `LC_CTYPE/COLLATE/PAPER/MEASUREMENT/NAME` from `en_DK`.
- **Integration role:** Standalone regional locale after `pap_AN` deprecation.
- **Risks/study notes:** `country_isbn` empty; telephone has FIXME for domestic format.

### `pap_CW`
- **Purpose:** Papiamento locale for Curaçao.
- **Key definitions:** Similar language/time data as `pap_AW` but `ANG` currency and CW country codes.
- **Dependencies:** Same base inheritance style as `pap_AW` (`en_DK` for several categories).
- **Integration role:** Curaçao-specific fork post-Netherlands Antilles split.
- **Risks/study notes:** `country_car` empty; telephone domestic format unresolved.

### `pl_PL`
- **Purpose:** Polish locale for Poland with full diacritic-sensitive collation.
- **Key definitions:** Tailored order for `ą ć ę ł ń ó ś ź ż`; thin-space separators in numeric/monetary; genitive month names and `alt_mon`.
- **Dependencies:** Base `iso14651_t1` + transliteration combining; other categories local or from `i18n`.
- **Integration role:** Canonical Polish locale in glibc.
- **Risks/study notes:** Space-collation handling (`U0020/U00A0`) and special letters are central to search/sort behavior.

### `ps_AF`
- **Purpose:** Pashto locale for Afghanistan with extensive Arabic-script collation tailoring.
- **Key definitions:** Complex CLDR-driven reorder rules, Arabic letter variants, ZWNJ/ZWJ collation handling; Arabic decimal/thousands separators; RTL calendar direction.
- **Dependencies:** Base `iso14651_t1`; local definitions for most categories.
- **Integration role:** High-fidelity Pashto script behavior for sorting/formatting/parsing.
- **Risks/study notes:** Very dense collation logic; any edits require targeted collation regression tests.

### `pt_BR`
- **Purpose:** Brazilian Portuguese locale.
- **Key definitions:** BRL `R$`, comma decimals, dot thousands, Brazilian day/month names, yes/no `sim/não`.
- **Dependencies:** `LC_CTYPE` from `pt_PT`; collation `iso14651_t1`; others local.
- **Integration role:** Main Portuguese-Brazil regional locale.
- **Risks/study notes:** Inherits ctype from European Portuguese; normally fine but worth noting for transliteration behavior.

### `pt_PT`
- **Purpose:** European Portuguese locale.
- **Key definitions:** EUR currency with symbol after amount (`p_cs_precedes 0`), no thousands separator in numeric (`grouping -1`), weekday/month sets.
- **Dependencies:** Base `i18n` + transliteration combining; collation `iso14651_t1`.
- **Integration role:** Parent for `pt_BR` ctype and `pt_PT@euro`.
- **Risks/study notes:** Numeric grouping disabled; can differ from user expectations in some software.

### `pt_PT@euro`
- **Purpose:** Euro alias locale for Portugal.
- **Key definitions:** Mostly copy-through from `pt_PT`.
- **Dependencies:** `pt_PT`.
- **Integration role:** Legacy naming compatibility.
- **Risks/study notes:** Redundant; behavior fully tied to source locale.

### `quz_PE`
- **Purpose:** Cusco Quechua locale for Peru.
- **Key definitions:** Quechua-transliterated Spanish month/day names; yes/no `Arí/Manan`.
- **Dependencies:** Numeric/monetary/paper/measurement/name/telephone from `es_PE`; collation `iso14651_t1`.
- **Integration role:** Language-localized UI strings over Peruvian Spanish regional mechanics.
- **Risks/study notes:** `country_name` absent in address block; partial metadata.

### `raj_IN`
- **Purpose:** Rajasthani locale for India.
- **Key definitions:** Hindi-like date/time lexicon and Devanagari names; name titles localized.
- **Dependencies:** Heavy reuse of `hi_IN` across ctype/collate/monetary/numeric/paper/telephone/measurement.
- **Integration role:** Thin wrapper locale with localized `LC_TIME` and address/name/messages.
- **Risks/study notes:** `LC_COLLATE copy "hi_IN"` (not `iso14651_t1`) means it inherits Hindi’s full collation behavior.

### `rif_MA`
- **Purpose:** Tarifit locale for Morocco.
- **Key definitions:** Latin-script Tarifit time lexicon; MAD monetary; `Wah/Lla` yes/no.
- **Dependencies:** Mostly standalone with `i18n` for ctype/paper/measurement and `iso14651_t1` collation.
- **Integration role:** Modern Amazigh-adjacent regional locale.
- **Risks/study notes:** `grouping 3` with empty thousands separator is uncommon; check formatter handling.

### `ro_RO`
- **Purpose:** Romanian locale for Romania with explicit cedilla/comma transliteration strategy.
- **Key definitions:** Tailored collation for `ă â î ș/ş ț/ţ`; transliteration maps between comma-below and cedilla forms; RON monetary rules.
- **Dependencies:** Base `iso14651_t1` + `i18n` transliteration combining.
- **Integration role:** Canonical Romanian with compatibility workarounds for font/application gaps.
- **Risks/study notes:** Dual handling of old/new diacritics can create cross-system mismatch if normalization differs.

### `ru_RU`
- **Purpose:** Core Russian locale for Russia.
- **Key definitions:** RUB `₽`, narrow no-break space thousands separator, genitive month names (`mon`) + nominative `alt_mon`.
- **Dependencies:** `iso14651_t1` collation, `i18n` ctype.
- **Integration role:** Base for many Cyrillic-region locales (`os_RU`, `sah_RU`, `ru_UA` partly).
- **Risks/study notes:** `int_select "0~10"` is unusual in telephone; verify consumer parsing.

### `ru_UA`
- **Purpose:** Russian locale for Ukraine.
- **Key definitions:** Copies language behavior from `ru_RU`, but uses `UAH`/`₴` and Ukraine address/telephone.
- **Dependencies:** `ru_RU` for ctype/collate/messages/time.
- **Integration role:** Regional variant balancing Russian language with Ukrainian state settings.
- **Risks/study notes:** Numeric separators differ (`decimal ","` and `thousands "."`) from `ru_RU`.

### `rw_RW`
- **Purpose:** Kinyarwanda locale for Rwanda.
- **Key definitions:** `RWF` monetary, Kinyarwanda days/months, localized country/language names.
- **Dependencies:** Base `i18n` and `iso14651_t1`; transliteration combining enabled.
- **Integration role:** Full standalone locale for Rwanda.
- **Risks/study notes:** `LC_MESSAGES` has regexes but no explicit `yesstr/nostr`.

### `sa_IN`
- **Purpose:** Sanskrit locale for India.
- **Key definitions:** Devanagari weekday strings and Hindi-like Gregorian month names; Sanskrit yes/no and honorifics.
- **Dependencies:** Monetary/paper/measurement/telephone from `hi_IN`; collation `iso14651_t1`.
- **Integration role:** Scholarly/language-support locale with practical Indian defaults.
- **Risks/study notes:** Gregorian month naming intentionally borrowed; not lunar-calendar-native behavior.

### `sah_RU`
- **Purpose:** Sakha (Yakut) locale for Russian Federation with custom collation.
- **Key definitions:** Tailored symbols for Yakut letters (`Ҕ Ҥ Һ`) and digraphs (`дь`, `нь`); Sakha month/day sets and yes/no.
- **Dependencies:** Most non-language categories from `ru_RU`; collation based on `iso14651_t1`.
- **Integration role:** High-value minority-language locale built on Russian regional defaults.
- **Risks/study notes:** Collation based on external alphabet reference, not CLDR; may need periodic standard alignment.

### `sat_IN`
- **Purpose:** Santali locale for India.
- **Key definitions:** Santali weekday names but many month/time tokens mirror Hindi patterns; Ol Chiki language/country names in address.
- **Dependencies:** Broad reuse of `hi_IN` for ctype/collate/monetary/numeric/paper/telephone/measurement.
- **Integration role:** Transitional/localized layer with partial Santali lexical content.
- **Risks/study notes:** Script mismatch risk: `LC_TIME` largely Devanagari/Hindi transliterations, not full Santali orthography.

### `sc_IT`
- **Purpose:** Sardinian locale for Italy.
- **Key definitions:** Adds collation for `ç`; Sardinian day/month names with variant slashes in full month names.
- **Dependencies:** Most structural categories from `it_IT`; collation on `iso14651_t1`.
- **Integration role:** Regional Sardinian adaptation on Italian defaults.
- **Risks/study notes:** `mon` entries include alternatives separated by `//`, which may be awkward for UI display.

### `scn_IT`
- **Purpose:** Sicilian locale for Italy (recent, 2024).
- **Key definitions:** Sicilian calendar terms; custom transliteration for `Ḍḍ` sequences; yes/no `se/no`.
- **Dependencies:** `LC_CTYPE` and many categories from `it_IT`; collation `iso14651_t1`.
- **Integration role:** Newer language locale with contemporary contribution source.
- **Risks/study notes:** Transliteration block is minimal and ad hoc; may not cover broader Sicilian orthographic needs.

### `sd_IN`
- **Purpose:** Sindhi locale for India (Arabic script).
- **Key definitions:** Sindhi Arabic day/month strings; messages copied from `ar_EG`; Indian region categories from `hi_IN`.
- **Dependencies:** Monetary/numeric/paper/telephone/measurement from `hi_IN`; messages from `ar_EG`.
- **Integration role:** Mixed Arabic-script Sindhi with Indian administrative defaults.
- **Risks/study notes:** Hybrid dependencies (`ar_EG` + `hi_IN`) can create inconsistent linguistic tone.

### `sd_IN@devanagari`
- **Purpose:** Sindhi Devanagari-script variant for India.
- **Key definitions:** Devanagari Sindhi time strings; many categories copied from `sd_IN`/`hi_IN`.
- **Dependencies:** Monetary/paper/measurement from `sd_IN`; numeric/telephone from `hi_IN`; collation `iso14651_t1`.
- **Integration role:** Script-specific alternative locale for Sindhi users.
- **Risks/study notes:** Inherits some behavior from Arabic-script parent; verify that shared categories are script-neutral.

### `se_NO`
- **Purpose:** Northern Sami locale for Norway with large CLDR-style collation.
- **Key definitions:** Extensive ordering for Sami and related letters (`á č đ ŋ š ŧ ž ø æ å ä ö`, etc.); Norwegian-style monetary/numeric fields; Sami day/month names.
- **Dependencies:** Base `iso14651_t1` and `i18n`; many local overrides.
- **Integration role:** High-complexity collation locale for multilingual Sami environments.
- **Risks/study notes:** Very broad collation scope (includes compatibility letters from neighboring languages); ensure expected ordering for search/index.

### `sgs_LT`
- **Purpose:** Samogitian locale for Lithuania.
- **Key definitions:** Samogitian time lexicon; yes/no `tǡp/nē`; country and language names localized.
- **Dependencies:** Monetary/numeric/paper/telephone/measurement from `lt_LT`; collation `iso14651_t1`.
- **Integration role:** Dialect/language locale on Lithuanian regional settings.
- **Risks/study notes:** Mostly inherited mechanics; language richness concentrated in time/messages/address.

### `shn_MM`
- **Purpose:** Shan locale for Myanmar.
- **Key definitions:** Shan digit range `<U1090>..<U1099>` with input mapping; full Shan time strings and `alt_digits`; yes/no in Shan.
- **Dependencies:** `LC_MEASUREMENT/PAPER/TELEPHONE` from `my_MM`; collation `iso14651_t1`.
- **Integration role:** Script-aware Myanmar minority-language locale.
- **Risks/study notes:** Large numeric tables and Myanmar inheritance require careful testing of input/output conversion.

### `shs_CA`
- **Purpose:** Shuswap locale for Canada.
- **Key definitions:** Time strings in Secwepemctsín; custom collation tweaks around `Æ/æ`; address includes language name.
- **Dependencies:** Most non-time categories from `en_CA`; collation starts from `iso14651_t1`.
- **Integration role:** Indigenous-language overlay on Canadian defaults.
- **Risks/study notes:** Collation comments indicate reliance on older iso14651 definitions; may drift against current tables.

### `si_LK`
- **Purpose:** Sinhala locale for Sri Lanka.
- **Key definitions:** Sinhala collation tweaks (`ං`, `ඃ`, `ඤ` ordering), Sinhala day/month names, LKR monetary settings.
- **Dependencies:** Base `i18n` + `iso14651_t1`; transliteration combining included.
- **Integration role:** Core Sinhala regional locale with script-specific ordering.
- **Risks/study notes:** Collation rule for `U0DA4` label/comment mismatch should be reviewed when touching this section.

### `sid_ET`
- **Purpose:** Sidama locale for Ethiopia.
- **Key definitions:** Sidama-specific `LC_TIME`, `LC_NAME`, and address; many Ethiopia-wide categories inherited.
- **Dependencies:** Collation from `am_ET`; ctype and many regional categories from `ti_ET`; messages from `ti_ET`.
- **Integration role:** Ethiopian composite locale with Sidama language layer.
- **Risks/study notes:** Month names in `LC_TIME` are English forms; likely intentional legacy choice but worth validating against modern Sidama usage.

