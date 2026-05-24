# Research: sources/base-system/glibc/localedata/locales/sr_RS@latin

Source group: `group-002392-df5a03df1536`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sk_SK`
- **Purpose:** Slovak locale definition for Slovakia with explicit monetary/time/message/address settings.
- **Important symbols/config:** `LC_COLLATE` copies `cs_CZ`; `yesexpr` accepts Slovak initials/diacritics; decimal and monetary separators use comma + narrow no-break space; EUR currency.
- **Dependencies:** `copy "i18n"`, `copy "cs_CZ"`, `translit_combining`.
- **Integration role:** Provides full Slovak behavior while reusing shared collation/ctype rules.
- **Risks/study notes:** Heavy inheritance from Czech collation may hide Slovak-specific edge cases; non-breaking separator characters can cause parsing/rendering surprises.

### `sl_SI`
- **Purpose:** Slovenian locale for Slovenia with a very large explicit collation table.
- **Important symbols/config:** Massive `LC_COLLATE` defines multi-level ordering and many script mappings (Latin/Greek/Cyrillic/Arabic/Kana); numeric/monetary use comma decimal and dot thousands.
- **Dependencies:** Mostly self-contained collation; `LC_CTYPE` uses `i18n` + transliteration.
- **Integration role:** Acts as a high-detail sort-order authority for Slovenian data handling.
- **Risks/study notes:** Extremely large hand-maintained collation is high-maintenance and regression-prone; verify generated sort behavior with locale tests rather than visual inspection.

### `sm_WS`
- **Purpose:** Samoan locale for Samoa.
- **Important symbols/config:** `WST` + `WS$`; English-style numeric separators (`.` decimal, `,` thousands); Samoan month/day names; custom yes/no strings (`ioe`/`leai`).
- **Dependencies:** `LC_COLLATE` from `iso14651_t1`, `LC_NAME` from `en_US`, several `i18n` copies.
- **Integration role:** Regional Samoan formatting with mostly standard collation and shared structural categories.
- **Risks/study notes:** `d_fmt` uses escaped slashes (`%d//%m//%Y`) and source comments cite web pages; worth validating formatting output and data provenance.

### `so_DJ`
- **Purpose:** Somali locale for Djibouti, mostly composed from Somali + Afar-Djibouti pieces.
- **Important symbols/config:** Somali day/month/messages; address identifies Djibouti (`country_num 262`).
- **Dependencies:** `LC_COLLATE/CTYPE/NAME` from `so_SO`; many regional categories from `aa_DJ`.
- **Integration role:** Reuses Somalia language core while inheriting Djibouti regional conventions.
- **Risks/study notes:** Composite design can drift if `so_SO` or `aa_DJ` changes; verify cross-locale consistency after upstream updates.

### `so_ET`
- **Purpose:** Somali locale for Ethiopia.
- **Important symbols/config:** Somali time strings; Ethiopian address metadata (`country_num 231` with note about 210).
- **Dependencies:** `LC_COLLATE` from `am_ET`; most regional categories from `ti_ET`; `LC_NAME` from `so_SO`; `LC_MESSAGES` from `ti_ET`.
- **Integration role:** Hybrid locale combining Somali language content with Ethiopia/Tigrinya system conventions.
- **Risks/study notes:** Message yes/no behavior is not Somali-specific due to `copy "ti_ET"`; mixed-source categories may surprise applications.

### `so_KE`
- **Purpose:** Somali locale for Kenya.
- **Important symbols/config:** Somali month/day/time; Kenya address fields (`country_car EAK`).
- **Dependencies:** Somali core from `so_SO`; regional categories from `om_KE`.
- **Integration role:** Language reuse + Kenya-specific numeric/monetary/telephone conventions.
- **Risks/study notes:** Header says “Somali/ET Specific Data” in section comment (likely copy artifact); watch for inherited Oromo conventions mismatching Somali expectations.

### `so_SO`
- **Purpose:** Base Somali locale for Somalia.
- **Important symbols/config:** Defines Somali monetary (`SOS`), time names, yes/no (`haa`/`maya`), and address metadata.
- **Dependencies:** `LC_COLLATE` from `iso14651_t1`; `LC_CTYPE` from `i18n` + translit; some categories copy `i18n`.
- **Integration role:** Primary Somali donor locale for `so_DJ` and `so_KE` (and partly `so_ET`).
- **Risks/study notes:** Date formats use escaped slash style (`//`); numeric grouping and phone templates should be validated in real apps.

### `sq_AL`
- **Purpose:** Albanian locale for Albania with tailored Albanian collation.
- **Important symbols/config:** Custom digraph collating-elements (`dh`, `gj`, `ll`, `nj`, `rr`, `sh`, `th`, `xh`, `zh`) and `ç`, `ë` ordering; currency `ALL`, 3 fractional digits.
- **Dependencies:** Starts from `iso14651_t1`, then reorders.
- **Integration role:** Canonical Albanian sorting and formatting source used by `sq_MK`.
- **Risks/study notes:** Digraph handling is complex and case-variant heavy; collation correctness should be regression-tested with dictionary lists.

### `sq_MK`
- **Purpose:** Albanian locale for Macedonia/North Macedonia.
- **Important symbols/config:** Currency `MKD` (`den`), thin-space thousands in monetary; custom country/address metadata.
- **Dependencies:** Most language behavior copied from `sq_AL`; paper/telephone/measurement from `mk_MK`.
- **Integration role:** Regional variant layering Macedonian civic conventions on Albanian language data.
- **Risks/study notes:** Territory label uses historical “Macedonia”; watch for naming/policy updates and copied-category drift.

### `sr_ME`
- **Purpose:** Serbian (Cyrillic) locale for Montenegro.
- **Important symbols/config:** EUR monetary profile; Montenegrin lexical variants in weekdays (`недјеља`, `сриједа`); Montenegro address/telephone metadata.
- **Dependencies:** Many categories copied from `sr_RS`; custom `LC_TIME`, `LC_MONETARY`, `LC_ADDRESS`, `LC_TELEPHONE`.
- **Integration role:** Country-specific Serbian variant derived from Serbia baseline.
- **Risks/study notes:** `int_select "99"` is unusual and should be validated; mixed inherited/custom fields may diverge over time.

### `sr_RS`
- **Purpose:** Serbian locale for Serbia (Cyrillic script).
- **Important symbols/config:** Extensive Cyrillic→Latin transliteration map in `LC_CTYPE`; collation copied from `hr_HR`; RSD monetary, Cyrillic yes/no.
- **Dependencies:** `i18n`, `translit_combining`, `hr_HR` for collation.
- **Integration role:** Core Serbian locale and donor for `sr_ME` and `sr_RS@latin`.
- **Risks/study notes:** Collation rationale cites CLDR import behavior; ensure Croatian collation proxy still matches Serbian expectations.

### `sr_RS@latin`
- **Purpose:** Serbian locale variant using Latin script.
- **Important symbols/config:** Latin month/day/messages; `currency_symbol "din"` with `frac_digits 0`; copies many categories from `sr_RS`.
- **Dependencies:** Inherits collation/numeric/paper/telephone/measurement from `sr_RS`.
- **Integration role:** Script variant for same territory with minimal duplication.
- **Risks/study notes:** Monetary settings differ materially from `sr_RS` (zero fractional digits vs 2); verify this is intentional for target use cases.

### `ss_ZA`
- **Purpose:** Swati locale for South Africa.
- **Important symbols/config:** Swati day/month names; many explanatory comments; `LC_MESSAGES` regex only (no yesstr/nostr).
- **Dependencies:** Locale infrastructure from `i18n`; monetary/numeric/paper/telephone/measurement from `en_ZA`.
- **Integration role:** Language layer on South African regional defaults.
- **Risks/study notes:** Multiple `FIXME` placeholders in names/address suggest incomplete sociolinguistic fields.

### `ssy_ER`
- **Purpose:** Saho locale for Eritrea.
- **Important symbols/config:** Saho month/day names, AM/PM terms, address with `lang_term/lang_lib "ssy"`.
- **Dependencies:** Most technical/regional categories copied from `aa_ER`; messages copied from `aa_ET`.
- **Integration role:** Thin Saho overlay on Afar/Eritrea foundation.
- **Risks/study notes:** `lang_ab` is empty; mixed Eritrea/Ethiopia message source may cause non-Saho yes/no behavior.

### `st_ZA`
- **Purpose:** Southern Sotho locale for South Africa.
- **Important symbols/config:** Sotho calendar names and date formats; yes/no regex only.
- **Dependencies:** `en_ZA` for monetary/numeric/paper/telephone/measurement; `i18n` for ctype/collate.
- **Integration role:** Similar architecture to other `*_ZA` locales from Translate.org.za.
- **Risks/study notes:** Several `FIXME` placeholders in `LC_NAME` and address metadata.

### `su_ID`
- **Purpose:** Sundanese locale for Indonesia.
- **Important symbols/config:** Sundanese month/day names with diacritics; Indonesian currency settings (`IDR`, `Rp`); messages `enya/henteu`.
- **Dependencies:** Standard `i18n` + `iso14651_t1`; shared `i18n` for paper/measurement.
- **Integration role:** Standalone Sundanese regional locale with full basic categories.
- **Risks/study notes:** `int_select` contains comma-separated alternatives (`001,008,007,009`), worth confirming consumer compatibility.

### `sv_FI`
- **Purpose:** Swedish locale for Finland.
- **Important symbols/config:** Swedish textual time data but Finnish (`fi_FI`) monetary/numeric/paper/telecom/measurement.
- **Dependencies:** `sv_SE` for ctype/collate/messages; `fi_FI` for many regional categories.
- **Integration role:** Finnish-Swedish hybrid locale.
- **Risks/study notes:** Mixed-source behavior is intentional but subtle; test separators/time punctuation in finance/reporting tools.

### `sv_FI@euro`
- **Purpose:** Swedish-in-Finland euro variant.
- **Important symbols/config:** Same as `sv_FI` except `LC_MONETARY` from `fi_FI@euro`.
- **Dependencies:** Heavily copies `sv_FI`; monetary from `fi_FI@euro`.
- **Integration role:** Legacy variant preserving euro-specific monetary semantics.
- **Risks/study notes:** Variant maintenance depends on parent locales staying aligned; drift risk is mostly in inherited categories.

### `sv_SE`
- **Purpose:** Swedish locale for Sweden with tailored modern collation.
- **Important symbols/config:** Reformed order treats `W` distinct after `V`; custom ordering for `Å/Ä/Ö`; transliteration mappings (`å->aa`, `ä->ae`, `ö->oe` etc.); narrow no-break spaces for numeric/monetary grouping.
- **Dependencies:** Base `iso14651_t1` plus reordering and ctype transliteration.
- **Integration role:** Primary Swedish locale and donor for `sv_FI`.
- **Risks/study notes:** Collation tailoring is standards-sensitive; ensure assumptions match current CLDR/SAOL policy in downstream sorting tests.

### `sw_KE`
- **Purpose:** Swahili locale for Kenya.
- **Important symbols/config:** Swahili calendar names; AM/PM terms (`asubuhi/alasiri`); yes/no strings.
- **Dependencies:** `iso14651_t1` for collation; numeric/monetary/paper/measurement copied from `om_KE`.
- **Integration role:** Base Swahili-Kenya locale and donor for `sw_TZ` ctype/messages/name.
- **Risks/study notes:** `name_fmt` lacks separator between given and middle (`%p%t%g%m%t%f`), likely intentional but worth review.

### `sw_TZ`
- **Purpose:** Swahili locale for Tanzania.
- **Important symbols/config:** Shares Swahili time vocabulary with `sw_KE`; defines Tanzanian currency (`TZS`, `TSh`).
- **Dependencies:** `LC_CTYPE` and several categories copied from `sw_KE`; collation `iso14651_t1`.
- **Integration role:** Tanzania regional specialization of Swahili base.
- **Risks/study notes:** Telephone `int_select "000"` and inherited formatting should be validated against telephony conventions.

### `syr`
- **Purpose:** Syriac-language locale (no territory).
- **Important symbols/config:** Syriac script day/month/yes/no strings via code points; generic monetary `XDR` + `¤`; RTL-script compatible textual data.
- **Dependencies:** `i18n` + `iso14651_t1`; paper/measurement inherited.
- **Integration role:** Script/language support locale for Syriac users independent of country.
- **Risks/study notes:** `LC_ADDRESS` has `%%z` in `postal_fmt` (literal `%z`), likely intentional or typo-sensitive; no country metadata may limit some apps.

### `szl_PL`
- **Purpose:** Silesian locale for Poland.
- **Important symbols/config:** Custom collation with extra letters/diacritics (`ã, ć, ł, ń, õ, ō, ô, ŏ, ś, ź, ż`); Silesian month/day forms including `alt_mon`.
- **Dependencies:** `pl_PL` for ctype and many regional categories; collation extends `iso14651_t1`.
- **Integration role:** Language-specific layer on Polish regional defaults.
- **Risks/study notes:** `LC_MESSAGES` defines regex but not yesstr/nostr; validate if consumers require explicit strings.

### `ta_IN`
- **Purpose:** Tamil locale for India.
- **Important symbols/config:** Native digits via `outdigit <U0BE6>..<U0BEF>` and `map to_inpunct`; Tamil time/messages/names/address; Indian numeric grouping `3;2`.
- **Dependencies:** `LC_MONETARY/PAPER/TELEPHONE/MEASUREMENT` copied from `hi_IN`; collation from `iso14651_t1`.
- **Integration role:** Core Tamil locale and donor for `ta_LK` (partly).
- **Risks/study notes:** Strong dependence on `hi_IN` for non-language categories may bake Hindi/India assumptions into Tamil workflows.

### `ta_LK`
- **Purpose:** Tamil locale for Sri Lanka.
- **Important symbols/config:** Tamil calendar/messages from `ta_IN` style; country metadata for Sri Lanka; 24h time in `LC_TIME`.
- **Dependencies:** `LC_COLLATE/CTYPE/MESSAGES/NUMERIC/NAME` from `ta_IN`; monetary/paper/telecom/measurement from `si_LK`.
- **Integration role:** Sri Lankan Tamil hybrid (Tamil language + Sinhala/Sri Lankan regional settings).
- **Risks/study notes:** Mixed script/cultural sources require output checks for currency symbols, honorifics, and time conventions.

### `tcy_IN`
- **Purpose:** Tulu (Kannada script) locale for India.
- **Important symbols/config:** Kannada-script weekday/month names and honorifics; `lang_term/lang_lib "tcy"`; many comments indicate adapted template.
- **Dependencies:** `LC_CTYPE` from `kn_IN`; monetary/numeric/paper/telephone/measurement from `hi_IN`; collation `iso14651_t1`.
- **Integration role:** Early-stage Tulu support with shared Indian infrastructure.
- **Risks/study notes:** `lang_ab` empty; comments indicate partial/manual adaptation, so quality and linguistic consistency should be reviewed.

### `te_IN`
- **Purpose:** Telugu locale for India.
- **Important symbols/config:** Telugu digits (`U0C66..U0C6F`) + `map to_inpunct`; Telugu day/month names; `AM/PM` in Telugu; Indian grouping `3;2`.
- **Dependencies:** `hi_IN` for monetary/paper/telephone/measurement; collation `iso14651_t1`.
- **Integration role:** Full Telugu locale with script-aware numeric input/output.
- **Risks/study notes:** `nostr` is `"వద్దు"` (literal “don’t/want not”) rather than a direct “no”; verify UX expectations.

### `tg_TJ`
- **Purpose:** Tajik locale for Tajikistan with custom Cyrillic-tailored collation.
- **Important symbols/config:** Reorders Tajik-specific letters (`ғ, ё, ӣ, қ, ӯ, ҳ, ҷ`); yes/no in Tajik; address in Tajik.
- **Dependencies:** `iso14651_t1` base; `LC_NAME` copies `en_DK` (marked FIXME).
- **Integration role:** Provides Tajik alphabet ordering and core locale scaffolding.
- **Risks/study notes:** `TODO/FIXME` remain; `currency_symbol "руб"` conflicts with `TJS`; `LC_TIME` is Russian month/day names, suggesting incomplete localization.

### `th_TH`
- **Purpose:** Thai locale for Thailand with complex Thai collation tailoring.
- **Important symbols/config:** Extensive `LC_COLLATE` adjustments for Thai punctuation/sign behavior and composition sequences; Buddhist era fields (`era*`); Thai currency `฿`.
- **Dependencies:** `iso14651_t1` base plus many reorder rules; `i18n` ctype + translit.
- **Integration role:** Canonical Thai locale for sorting, calendar era handling, and monetary formatting.
- **Risks/study notes:** Collation comments note compromises vs ideal CLDR behavior; high complexity warrants regression tests for dictionary-order correctness.

### `the_NP`
- **Purpose:** Tharu locale for Nepal.
- **Important symbols/config:** Time/month/day entries in Devanagari; many categories copied from `ne_NP`; language metadata set to Tharu.
- **Dependencies:** `ne_NP` for ctype/collate/monetary/paper/telecom/measurement.
- **Integration role:** Tharu language overlay on Nepali regional defaults.
- **Risks/study notes:** `LC_MESSAGES` only English y/n regex; name honorifics still English (`Mr./Mrs.`), indicating partial localization.

### `ti_ER`
- **Purpose:** Tigrinya locale for Eritrea.
- **Important symbols/config:** Eritrean currency `ERN/Nfk` with 0 fractional digits; Tigrinya calendar and yes/no strings; Eritrean address and phone.
- **Dependencies:** Collation from `am_ET`; ctype from `ti_ET`; shared `i18n` for some categories.
- **Integration role:** Primary Eritrean Tigrinya locale; donor for `tig_ER` and partly `ssy_ER`.
- **Risks/study notes:** Mixed ET/ER sources can create subtle inconsistencies (e.g., ctype/collate from other locales).

### `ti_ET`
- **Purpose:** Tigrinya locale for Ethiopia.
- **Important symbols/config:** Most regional categories copied from `am_ET`; Tigrinya-specific messages/name/time and Ethiopian address metadata.
- **Dependencies:** Heavy `copy "am_ET"` reuse across collation/ctype/regional categories.
- **Integration role:** Ethiopian Tigrinya base and donor to other Horn-of-Africa locales.
- **Risks/study notes:** Comments note ISO country-number ambiguity (231 vs 210 historical); verify inherited Amharic conventions fit Tigrinya expectations.

### `tig_ER`
- **Purpose:** Tigre locale for Eritrea.
- **Important symbols/config:** Tigre-specific day/month/time text and address language name `ትግረ`.
- **Dependencies:** Most categories copied from `ti_ER`, with custom `LC_TIME` and `LC_ADDRESS`.
- **Integration role:** Thin Tigre specialization on top of Tigrinya Eritrea infrastructure.
- **Risks/study notes:** `lang_ab` empty; strong reuse means upstream `ti_ER` changes directly affect Tigre behavior.

### `tk_TM`
- **Purpose:** Turkmen locale for Turkmenistan (Latin-based, with Cyrillic transliteration support).
- **Important symbols/config:** Large Cyrillic→Latin transliteration map; custom collation for Turkmen letters (`ç, ä, ž, ň, ö, ş, ü, ý`) and Cyrillic counterparts; yes/no (`hawa/ýok`).
- **Dependencies:** `iso14651_t1` with reorder tailoring; `i18n` + translit_combining.
- **Integration role:** Handles both modern Latin usage and legacy Cyrillic interoperability.
- **Risks/study notes:** `int_curr_symbol "TMM "` is legacy code; TODOs remain in `LC_NAME`, address/telephone; `int_select` contains non-breaking-space sequence (`8 10`) that may break parsers.

### `tl_PH`
- **Purpose:** Tagalog locale for the Philippines.
- **Important symbols/config:** Tagalog month/day names; monetary `PHP`/`₱`; US-style numeric/date base.
- **Dependencies:** `LC_COLLATE` and `LC_MESSAGES` from `fil_PH`; ctype/numeric/paper/name mostly from `en_US`; phone from `en_PH`.
- **Integration role:** Transitional Tagalog locale leveraging Filipino and English infrastructure.
- **Risks/study notes:** Heavy dependency mix (`fil_PH`, `en_US`, `en_PH`) may produce inconsistent language/register behavior.

### `tn_ZA`
- **Purpose:** Tswana locale for South Africa.
- **Important symbols/config:** Tswana calendar names and yes/no regex; South Africa address/country metadata.
- **Dependencies:** `en_ZA` for monetary/numeric/paper/telephone/measurement; `i18n` for ctype/collate.
- **Integration role:** Parallel structure to other Translate.org.za South African locales.
- **Risks/study notes:** `LC_NAME` still placeholder-like (only `name_fmt`); localization completeness is uneven.

### `to_TO`
- **Purpose:** Tongan locale for Tonga.
- **Important symbols/config:** Tongan month/day names with glottal/long-vowel marks; currency `TOP`/`T$`; yes/no strings (`ʻIo`/`ʻIkai`).
- **Dependencies:** `i18n` for ctype/collate/paper/measurement; `LC_NAME` from `en_US`.
- **Integration role:** Standalone Pacific locale with custom calendar/messages/address/phone.
- **Risks/study notes:** `country_post` is empty; `LC_NAME` is English-derived, so personal-name formatting may not reflect Tongan norms.

