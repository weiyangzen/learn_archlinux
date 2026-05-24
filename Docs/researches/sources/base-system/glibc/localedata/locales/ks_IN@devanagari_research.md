# Research: sources/base-system/glibc/localedata/locales/ks_IN@devanagari

Source group: `group-002390-d36deda9422c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/localedata/locales/km_KH`
- **Purpose:** Khmer (`km`) locale for Cambodia with extensive custom collation and full formatting categories.
- **Important config/symbols:** Huge `LC_COLLATE` table (custom `collating-element`/`collating-symbol`, Khmer Robat/Nikahit combinations, explicit 4-level weights); Khmer day/month/time strings; `currency_symbol "៛"`.
- **Dependencies/integration:** `LC_CTYPE`/`LC_PAPER`/`LC_MEASUREMENT` copy from `i18n`, transliteration via `translit_combining`; consumed by `localedef` for sorting/formatting behavior.
- **Risks/study notes:** Very high-maintenance hand-written collation; easy to regress canonical-order behavior for combining marks and precomposed sequences. Validate with representative dictionary sort tests and normalization edge cases.

### `sources/base-system/glibc/localedata/locales/kn_IN`
- **Purpose:** Kannada locale for India.
- **Important config/symbols:** Kannada digit support via `outdigit <U0CE6>..<U0CEF>` and `map to_inpunct`; localized `LC_TIME`/`LC_MESSAGES`.
- **Dependencies/integration:** Heavy reuse of `hi_IN` (`LC_MONETARY`, `LC_NUMERIC`, `LC_PAPER`, `LC_TELEPHONE`, `LC_MEASUREMENT`) and `iso14651_t1` collation.
- **Risks/study notes:** Older metadata/comments and mixed inheritance may not reflect modern Kannada conventions everywhere; verify time/date strings and yes/no regex coverage.

### `sources/base-system/glibc/localedata/locales/ko_KR`
- **Purpose:** Korean locale for South Korea with custom ordering and updated 2026 metadata.
- **Important config/symbols:** Very large explicit `LC_COLLATE` order (ASCII, symbols, Hangul, Hanja); `LC_CTYPE` adds `charclass hangul;hanja`; modernized `LC_ADDRESS`/`LC_NAME`.
- **Dependencies/integration:** Mostly self-defined; transliteration includes `translit_hangul`.
- **Risks/study notes:** Manual long collation list is brittle; changes in Unicode/Hanja expectations can drift. Confirm sorting compatibility with expected KS/CLDR behavior.

### `sources/base-system/glibc/localedata/locales/kok_IN`
- **Purpose:** Konkani locale for India.
- **Important config/symbols:** Konkani `LC_TIME`, `LC_MESSAGES`, and naming/address strings; Devanagari content.
- **Dependencies/integration:** Core behavior copied from `hi_IN` plus `iso14651_t1`.
- **Risks/study notes:** Inheritance from `hi_IN` simplifies maintenance but can mask Konkani-specific preferences; check terminology and yes/no expressions.

### `sources/base-system/glibc/localedata/locales/ks_IN`
- **Purpose:** Kashmiri locale (Perso-Arabic script context) for India.
- **Important config/symbols:** Kashmiri weekday/month/time strings; yes/no regex with script-specific initials.
- **Dependencies/integration:** `LC_MONETARY`/`LC_NUMERIC`/other structural categories mostly copied from `hi_IN`; collation from `iso14651_t1`.
- **Risks/study notes:** Script-sensitive rendering/shaping and punctuation need runtime validation; confirm date separator escaping (`//`) behavior in generated locale.

### `sources/base-system/glibc/localedata/locales/ks_IN@devanagari`
- **Purpose:** Kashmiri variant in Devanagari script.
- **Important config/symbols:** Overrides `LC_TIME`, `LC_MESSAGES`, `LC_NAME`, `LC_ADDRESS` in Devanagari; base categories copied from `ks_IN` or `hi_IN`.
- **Dependencies/integration:** Layered variant model (`copy "ks_IN"` then selective overrides).
- **Risks/study notes:** Divergence risk between base `ks_IN` and variant over time; review consistency of yes/no semantics and honorifics across scripts.

### `sources/base-system/glibc/localedata/locales/ku_TR`
- **Purpose:** Kurdish (Latin) locale for Türkiye.
- **Important config/symbols:** Custom Kurdish alphabet collation order (`ç, ê, ı, i, î, ş, û`) with `reorder-after`; Kurdish month/day names.
- **Dependencies/integration:** `LC_CTYPE`/numeric/monetary/etc. mostly inherited from `tr_TR`; collation starts from `iso14651_t1`.
- **Risks/study notes:** Comments note missing CLDR collation guidance; verify alphabetic order expectations and legacy `TODO` placeholders in name/address.

### `sources/base-system/glibc/localedata/locales/kv_RU`
- **Purpose:** Komi locale for Russia.
- **Important config/symbols:** Komi day/month labels; RUB monetary config with narrow no-break space thousands separator.
- **Dependencies/integration:** Uses `ru_RU` for numeric/paper/telephone/measurement; collation copied from `iso14651_t1`.
- **Risks/study notes:** `LC_MESSAGES` regex is minimal and may overmatch; check actual yes/no lexical forms and casing.

### `sources/base-system/glibc/localedata/locales/kw_GB`
- **Purpose:** Cornish locale for UK (marked unofficial/experimental in comments).
- **Important config/symbols:** Cornish day/month names and `LC_MESSAGES`; GBP monetary values.
- **Dependencies/integration:** Mostly self-contained with `i18n` base for ctype/paper/measurement.
- **Risks/study notes:** Explicit warning about unofficial status suggests terminology may be dated; confirm with modern Cornish standards.

### `sources/base-system/glibc/localedata/locales/ky_KG`
- **Purpose:** Kyrgyz locale for Kyrgyzstan.
- **Important config/symbols:** Custom collation tweak for `ё/Ё` near `е`; Cyrillic Kyrgyz time/date; KGS currency.
- **Dependencies/integration:** `LC_COLLATE` extends `iso14651_t1`; ctype from `i18n`.
- **Risks/study notes:** Historical comments (2004) indicate manual fixes; revalidate with current CLDR and local practice (including `country_car "KS"` legacy code).

### `sources/base-system/glibc/localedata/locales/lb_LU`
- **Purpose:** Luxembourgish locale for Luxembourg.
- **Important config/symbols:** Custom transliterations for German umlauts and French accented `E`; localized day/month names.
- **Dependencies/integration:** Monetary/numeric/paper/measurement copied from `de_DE`; collation from `iso14651_t1`.
- **Risks/study notes:** Transliteration choices (`AE/OE/UE`, etc.) are policy-laden; validate expected search/sort behavior in mixed-language text.

### `sources/base-system/glibc/localedata/locales/lg_UG`
- **Purpose:** Luganda locale for Uganda.
- **Important config/symbols:** Rich inline documentation; localized weekdays/months/messages; UGX monetary and Uganda dialing rules.
- **Dependencies/integration:** Base `i18n` for ctype/collate/paper/measurement.
- **Risks/study notes:** Some explanatory comments and symbols mention alternatives (`/-`) not used in effective values; verify semantic consistency with actual fields.

### `sources/base-system/glibc/localedata/locales/li_BE`
- **Purpose:** Limburgish locale for Belgium.
- **Important config/symbols:** Minimal custom content: local `LC_ADDRESS`; `LC_TIME` copied from `li_NL`.
- **Dependencies/integration:** Heavy reuse of `nl_BE`, `en_DK`, `li_NL`, and `iso14651_t1`.
- **Risks/study notes:** Sparse direct localization; check whether Belgium-specific Limburgish conventions are adequately represented.

### `sources/base-system/glibc/localedata/locales/li_NL`
- **Purpose:** Limburgish locale for the Netherlands.
- **Important config/symbols:** Custom `LC_TIME` strings; simple yes/no regex; local address names.
- **Dependencies/integration:** Many categories copied from `nl_NL`; `LC_CTYPE` from `en_DK`; collation from `iso14651_t1`.
- **Risks/study notes:** Legacy metadata and partial localization imply possible dialect/orthography drift.

### `sources/base-system/glibc/localedata/locales/lij_IT`
- **Purpose:** Ligurian locale for Italy.
- **Important config/symbols:** Ligurian day/month/time labels and yes/no regex; Italian monetary/numeric inheritance.
- **Dependencies/integration:** `LC_MONETARY`/`LC_NUMERIC`/paper/measurement from `it_IT`; collation `iso14651_t1`.
- **Risks/study notes:** Orthography appears mixed/legacy in places; verify spellings and abbreviation consistency.

### `sources/base-system/glibc/localedata/locales/ln_CD`
- **Purpose:** Lingala locale for DR Congo.
- **Important config/symbols:** CLDR-aligned collation additions for `Ɛ/ɛ` and `Ɔ/ɔ`; Lingala month/day strings; CDF monetary formats.
- **Dependencies/integration:** Base `i18n` for ctype/paper/measurement; collation extends `iso14651_t1`.
- **Risks/study notes:** Good CLDR traceability, but check `LC_NAME` format (`%m` repeated) and practical regex quality for `LC_MESSAGES`.

### `sources/base-system/glibc/localedata/locales/lo_LA`
- **Purpose:** Lao locale for Laos with deeply customized script collation.
- **Important config/symbols:** Extensive `LC_COLLATE` for Lao consonant+leading-vowel ordering, tone marks, Lao/ASCII digits, Latin fallback; Buddhist-era formatting in `LC_TIME`.
- **Dependencies/integration:** Ctype from `i18n` + translit_combining; many other categories custom.
- **Risks/study notes:** Extremely complex collation is high-risk for maintenance and normalization bugs; validate sort keys for preposed vowels and mixed-script strings.

### `sources/base-system/glibc/localedata/locales/lt_LT`
- **Purpose:** Lithuanian locale for Lithuania.
- **Important config/symbols:** Custom collation symbols for `ą č ę ė į š ų ū ž` with primary-level ordering choices; `alt_mon` vs genitive `mon` in `LC_TIME`.
- **Dependencies/integration:** Collation extends `iso14651_t1`; ctype from `i18n`.
- **Risks/study notes:** File documents explicit CLDR disagreement; verify intended indexing/search behavior against current Lithuanian standards.

### `sources/base-system/glibc/localedata/locales/ltg_LV`
- **Purpose:** Latgalian locale for Latvia.
- **Important config/symbols:** Latgalian day/month names and time formats; yes/no strings.
- **Dependencies/integration:** Broad inheritance from `lv_LV` for collation/ctype/monetary/numeric/telephone/name; local overrides mainly `LC_TIME`/messages/address.
- **Risks/study notes:** Newer locale (2024) but mixed inheritance can hide Latgalian-specific needs beyond time labels.

### `sources/base-system/glibc/localedata/locales/lv_LV`
- **Purpose:** Latvian locale for Latvia.
- **Important config/symbols:** CLDR-style collation reorder for Latvian letters (`ā č ē ģ y ī ķ ļ ņ ō ŗ š ū ž`); localized time and numeric/monetary.
- **Dependencies/integration:** Ctype from `i18n`; collation built on `iso14651_t1`.
- **Risks/study notes:** Explicit handling of `y` position is language-specific and should be regression-tested against dictionary expectations.

### `sources/base-system/glibc/localedata/locales/lzh_TW`
- **Purpose:** Literary Chinese locale for Taiwan (Republic of China context).
- **Important config/symbols:** Custom Hanzi class in `LC_CTYPE`; ROC/Minguo `era` in `LC_TIME`; Chinese `alt_digits`; grouping set to `4` in numeric/monetary.
- **Dependencies/integration:** Collation from `iso14651_t1`; other categories mostly explicit.
- **Risks/study notes:** Unusual grouping-by-4 and era handling can surprise software expecting Gregorian/3-digit grouping; verify application compatibility.

### `sources/base-system/glibc/localedata/locales/mag_IN`
- **Purpose:** Magahi locale for India.
- **Important config/symbols:** Magahi day/month/time strings; `LC_NAME` honorifics; localized address language name.
- **Dependencies/integration:** Strong reuse of `hi_IN` across ctype/collate/monetary/numeric/messages/paper/telephone/measurement.
- **Risks/study notes:** Minimal independent tailoring beyond time/name/address; verify whether modern Magahi conventions require deeper overrides.

### `sources/base-system/glibc/localedata/locales/mai_IN`
- **Purpose:** Maithili locale for India.
- **Important config/symbols:** Maithili lunar month names used in `abmon/mon`; localized weekdays; Devanagari strings.
- **Dependencies/integration:** Most non-time categories copied from `hi_IN`.
- **Risks/study notes:** Comment notes lunar-calendar naming while format patterns remain Gregorian-style; confirm intended use in apps expecting Gregorian month semantics.

### `sources/base-system/glibc/localedata/locales/mai_NP`
- **Purpose:** Maithili locale for Nepal.
- **Important config/symbols:** Reuses `mai_IN` time strings; Nepal-specific address metadata.
- **Dependencies/integration:** Most core categories copied from `ne_NP`; messages/name from `hi_IN`.
- **Risks/study notes:** Hybrid inheritance (`ne_NP` + `mai_IN` + `hi_IN`) may produce mixed conventions; validate combined output paths.

### `sources/base-system/glibc/localedata/locales/mdf_RU`
- **Purpose:** Moksha locale for Russia.
- **Important config/symbols:** Custom collation inserts `Ӑ/ӑ` and `Ӓ/ӓ` after `Я`; Moksha day names; Russian-based numeric/monetary.
- **Dependencies/integration:** Collation extends `iso14651_t1`; many categories copy `ru_RU`/`i18n`.
- **Risks/study notes:** File contains `TODO` for collation and empty `lang_ab`; requires follow-up to meet completeness/quality expectations.

### `sources/base-system/glibc/localedata/locales/mfe_MU`
- **Purpose:** Morisyen locale for Mauritius.
- **Important config/symbols:** Morisyen weekday/month naming; Mauritian rupee settings; yes/no strings.
- **Dependencies/integration:** Base ctype/collate from `i18n`/`iso14651_t1`; other categories mostly custom.
- **Risks/study notes:** Several references indicate external validation targets; verify language forms and `t_fmt_ampm` usage (`%l`/`%P`) in libc consumers.

### `sources/base-system/glibc/localedata/locales/mg_MG`
- **Purpose:** Malagasy locale for Madagascar.
- **Important config/symbols:** Malagasy day/month/messages; MGA currency with comma decimal; numeric grouping disabled (`grouping -1`).
- **Dependencies/integration:** ctype from `i18n` with simple transliteration policy (drop accents when needed).
- **Risks/study notes:** No-thousands-grouping numeric behavior can affect UX expectations; verify this matches target style guides.

### `sources/base-system/glibc/localedata/locales/mhr_RU`
- **Purpose:** Meadow Mari locale for Russia.
- **Important config/symbols:** Mari weekday/month strings; RUB monetary settings; simple yes/no regex.
- **Dependencies/integration:** Uses `ru_RU` for numeric/paper/telephone/measurement; collation from `iso14651_t1`.
- **Risks/study notes:** Collation comment claims ISO order is sufficient; verify with native alphabet expectations and potential special-letter treatment.

### `sources/base-system/glibc/localedata/locales/mi_NZ`
- **Purpose:** Māori locale for New Zealand.
- **Important config/symbols:** Custom collation digraph handling for `ng` and `wh`; Māori time/month/day names.
- **Dependencies/integration:** Many categories inherit from `en_NZ`; ctype from `en_DK`; collation based on `iso14651_t1`.
- **Risks/study notes:** Digraph sorting is language-critical; verify edge cases with mixed-case digraph sequences and tokenization boundaries.

### `sources/base-system/glibc/localedata/locales/miq_NI`
- **Purpose:** Miskito locale for Nicaragua.
- **Important config/symbols:** Custom Miskito month/day labels; AM/PM as `VM/NM`; locale metadata acknowledges ISO language-code constraints.
- **Dependencies/integration:** Broad inheritance from `es_NI` for numeric/monetary/messages/name/address-adjacent behaviors.
- **Risks/study notes:** Comments mark some data “re-visit”; likely provisional terminology and should be reviewed with native-language maintainers.

### `sources/base-system/glibc/localedata/locales/mjw_IN`
- **Purpose:** Karbi locale for India.
- **Important config/symbols:** Karbi day/month/time; numeric grouping `3;2`; explanatory note that yes/no are approximations, fields set to English `yes`/`no`.
- **Dependencies/integration:** Collation from `iso14651_t1`; ctype from `en_GB`; monetary/telephone from `hi_IN`.
- **Risks/study notes:** Explicitly unresolved honorific TODOs and semantic compromise for yes/no indicate incompleteness.

### `sources/base-system/glibc/localedata/locales/mk_MK`
- **Purpose:** Macedonian locale (legacy “Macedonia” naming in metadata).
- **Important config/symbols:** Macedonian day/month/time; MKD currency; yes/no in Cyrillic; locale-specific salutations.
- **Dependencies/integration:** Collation from `iso14651_t1`; ctype from `i18n`; paper/measurement copied from `i18n`.
- **Risks/study notes:** Geopolitical naming and country metadata may be outdated relative to “North Macedonia”; verify policy requirements for territory naming.

### `sources/base-system/glibc/localedata/locales/ml_IN`
- **Purpose:** Malayalam locale for India with advanced script handling.
- **Important config/symbols:** Malayalam digits via `outdigit` + `to_inpunct`; substantial CLDR-inspired collation tailoring (chillus, anusvara equivalence, AU mark handling); localized time/messages/names.
- **Dependencies/integration:** ctype from `i18n`; many non-collation categories borrowed from `hi_IN`; collation extends `iso14651_t1`.
- **Risks/study notes:** Complex custom collation with explicit commentary about rule interpretation is fragile; regression-test chillu/ZWJ and compatibility mappings.

### `sources/base-system/glibc/localedata/locales/mn_MN`
- **Purpose:** Mongolian (Cyrillic) locale for Mongolia.
- **Important config/symbols:** Mongolian Cyrillic transliteration table in `LC_CTYPE`; localized month/day and MNT currency.
- **Dependencies/integration:** Collation uses `iso14651_t1` (CLDR root order note); mostly self-defined formatting.
- **Risks/study notes:** Transliteration choices are opinionated and may not match all romanization standards; verify expected output for search/index pipelines.

### `sources/base-system/glibc/localedata/locales/mni_IN`
- **Purpose:** Manipuri locale for India (Bengali-script oriented here).
- **Important config/symbols:** Manipuri day/month/time in Bengali script; local honorifics in `LC_NAME`.
- **Dependencies/integration:** Core locale mechanics copied from `bn_IN`; messages from `en_IN`.
- **Risks/study notes:** Script choice and heavy `bn_IN` inheritance may not cover Meitei Mayek expectations; review against modern Manipuri usage contexts.

