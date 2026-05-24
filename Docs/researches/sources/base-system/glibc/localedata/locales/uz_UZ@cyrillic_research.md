# Research: sources/base-system/glibc/localedata/locales/uz_UZ@cyrillic

Source group: `group-002396-4e76ca418715`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `translit_small`
- **Purpose:** Defines LC_CTYPE transliteration rules for Unicode “small” forms to their regular equivalents (small kana and small punctuation variants).
- **Key symbols/config:** `translit_start/translit_end` table mapping (e.g., small Hiragana/Katakana to base letters, U+FE5x/U+FE6x small punctuation to ASCII/CJK punctuation).
- **Dependencies/integration:** Generated mostly from `UnicodeData.txt` `<small>` decompositions; intended to be included by locale CTYPE pipelines.
- **Risks/study notes:** Transliteration is lossy (size distinction removed); comments indicate some entries were manually added (small kana), so drift vs Unicode updates is possible.

## `translit_wide`
- **Purpose:** Maps fullwidth/wide compatibility characters to narrow/base forms.
- **Key symbols/config:** Fullwidth ASCII block `U+FF01..U+FF5E`, ideographic space `U+3000`, and currency/symbol forms `U+FFE0..U+FFE6`.
- **Dependencies/integration:** Auto-generated from Unicode `<wide>` compatibility mappings; used as a reusable transliteration include.
- **Risks/study notes:** Width semantics are discarded; useful for normalization/search but can alter typographic intent.

## `ts_ZA`
- **Purpose:** Tsonga locale for South Africa with language-specific time/messages and many inherited regional defaults.
- **Key symbols/config:** Custom `LC_TIME` day/month names, `yesexpr/noexpr`, `name_fmt`, South Africa address metadata.
- **Dependencies/integration:** `copy "i18n"`, `copy "iso14651_t1"`, and several `copy "en_ZA"` sections (`MONETARY`, `NUMERIC`, `PAPER`, `TELEPHONE`, `MEASUREMENT`).
- **Risks/study notes:** Older revision (2005), multiple `FIXME` placeholders in `LC_NAME/LC_ADDRESS`; `d_fmt` uses `//` separators (glibc locale style, but visually unusual).

## `tt_RU`
- **Purpose:** Tatar locale (Russia), mixing Cyrillic usage with explicit Latin/collation support.
- **Key symbols/config:** Large custom `LC_COLLATE` with reorder rules and symbols for schwa/cedilla/dotless i/descender n/o-barred etc.; RUB monetary settings with narrow no-break space thousands separator.
- **Dependencies/integration:** `copy "i18n"` for CTYPE, `copy "iso14651_t1"` baseline collation, several `copy "ru_RU"` categories.
- **Risks/study notes:** `LC_NAME` and `LC_ADDRESS.postal_fmt` are placeholders (`"???"`); collation is hand-crafted due to missing CLDR entry note, so regression risk is mostly in sort order edge cases.

## `tt_RU@iqtelif`
- **Purpose:** Tatar locale variant using IQTElif Latin alphabet.
- **Key symbols/config:** `LC_COLLATE` delegates to `crh_UA` (Crimean Tatar) for alphabet ordering; custom Latin-script `LC_TIME`; RUB monetary block.
- **Dependencies/integration:** `copy "tr_TR"` for CTYPE, `copy "tt_RU"` for `PAPER/MEASUREMENT`.
- **Risks/study notes:** Comments flag TODOs (`LC_COLLATE`, `LC_MESSAGES` ambiguity for yes/no letters); inherited collation may not fully match this orthography’s expectations.

## `ug_CN`
- **Purpose:** Uyghur locale for China with explicit Arabic-script collation ordering.
- **Key symbols/config:** Custom `LC_COLLATE` reorder for Uyghur letters (`ە`, `گ`, `ڭ`, `ۇ`, `ۆ`, etc.), Uyghur `LC_TIME`/`LC_MESSAGES`.
- **Dependencies/integration:** `copy "iso14651_t1"` baseline collation; several region defaults copied from `zh_CN`.
- **Risks/study notes:** Locale relies on older CLDR URLs in comments; `LC_NAME` is copied from `zh_CN` with “to be fixed” note.

## `uk_UA`
- **Purpose:** Comprehensive Ukrainian locale with detailed transliteration, collation, formatting, and address/name conventions.
- **Key symbols/config:** Large Ukrainian→Latin transliteration table in `LC_CTYPE`; extensive `LC_COLLATE` reorder putting Cyrillic before Latin and explicit handling for ґ/ї/apostrophe variants; rich `LC_MONETARY` and `LC_TIME`.
- **Dependencies/integration:** `copy "i18n"` CTYPE base and `copy "iso14651_t1"` collation base; other categories mostly self-defined.
- **Risks/study notes:** Multiple TODO/FIXME notes (context-sensitive transliteration gaps, historical glibc limitations); very high maintenance complexity due to long manual collation block.

## `unm_US`
- **Purpose:** Unami Delaware locale for US with custom calendar terms and basic numeric/monetary behavior.
- **Key symbols/config:** Custom `LC_TIME` weekdays/months; unusual `grouping 2;2;2;3` in `LC_NUMERIC`; simple yes/no expressions.
- **Dependencies/integration:** `copy "i18n"` CTYPE, `copy "iso14651_t1"` collation, and US defaults for paper/telephone/measurement.
- **Risks/study notes:** Sparse metadata/contact; numeric grouping pattern is nonstandard and should be validated against intended usage.

## `ur_IN`
- **Purpose:** Urdu locale for India using Urdu text with many India regional defaults.
- **Key symbols/config:** Urdu `LC_TIME`, `LC_MESSAGES`, basic honorifics in `LC_NAME`, India country/language metadata.
- **Dependencies/integration:** `copy "i18n"` + `translit_combining`; `copy "hi_IN"` for monetary/numeric/paper/telephone/measurement.
- **Risks/study notes:** `LC_NAME` includes likely script/orthography inconsistencies; `date` metadata format is non-ISO style string.

## `ur_PK`
- **Purpose:** Urdu locale for Pakistan with custom time/messages and local monetary/telephone settings.
- **Key symbols/config:** Extra CTYPE translit rules (`U+0653` to alef-madda, Farsi yeh normalization), RTL-oriented calendar direction `cal_direction 3`, custom yes/no regex.
- **Dependencies/integration:** `copy "i18n"` CTYPE, `copy "en_DK"` collation and name (marked FIXME), several sections self-defined.
- **Risks/study notes:** Very old revision; comments/questions inside data indicate unresolved quality (`FIXME`, placeholder chars in yes/no expressions).

## `uz_UZ`
- **Purpose:** Uzbek (Latin) locale with strong support for Cyrillic-to-Latin transliteration and Uzbek-specific collation.
- **Key symbols/config:** Large transliteration table (Cyrillic→Latin); collation digraph handling for `Oʻ/Gʻ`, `Sh`, `Ch`, including apostrophe variants and double-apostrophe fallback.
- **Dependencies/integration:** `copy "i18n"` base, `copy "iso14651_t1"` base collation then reordered; many categories local.
- **Risks/study notes:** Comments note charset edge cases (ISO-8859-1 limitations for apostrophe-like chars) and incomplete social fields (`name_miss/name_ms` empty).

## `uz_UZ@cyrillic`
- **Purpose:** Uzbek Cyrillic-script variant locale.
- **Key symbols/config:** Same Cyrillic→Latin transliteration table; Cyrillic terms for money/time/messages/address/name.
- **Dependencies/integration:** `LC_COLLATE` copies `uz_UZ` rules (Latin-oriented digraph logic), plus several other categories copied from `uz_UZ`.
- **Risks/study notes:** Collation inheritance may not be ideal for native Cyrillic sort expectations; several FIXME notes remain in address/name.

## `ve_ZA`
- **Purpose:** Venda locale for South Africa with localized weekday/month naming and South African regional conventions.
- **Key symbols/config:** Custom `LC_TIME`, `LC_MESSAGES`, and language/country metadata.
- **Dependencies/integration:** `copy "i18n"` + translit combining; collation from `iso14651_t1`; many operational categories copied from `en_ZA`.
- **Risks/study notes:** `LC_NAME` has multiple unfilled fields (FIXME); historical file with 2005-era maintenance notes.

## `vi_VN`
- **Purpose:** Vietnamese locale for Vietnam with tailored collation and formatting.
- **Key symbols/config:** `LC_COLLATE` implements Vietnamese ordering/diacritic priority (ă/â/đ/ê/ô/ơ/ư and tone marks); transliteration includes dong sign mapping.
- **Dependencies/integration:** `copy "i18n"` base + `copy "iso14651_t1"` then reordered; most categories locally defined.
- **Risks/study notes:** Collation is dense but clear; verify if downstream expects CLDR “traditional” contractions (`ch`, `gh`, `ngh`) since file intentionally implements “standard”.

## `wa_BE`
- **Purpose:** Walloon locale for Belgium with custom language data and heavy reuse of French Belgium defaults.
- **Key symbols/config:** Walloon `LC_TIME`, `LC_MESSAGES`, `LC_ADDRESS`; CTYPE transliteration for `Å/å` fallback.
- **Dependencies/integration:** `LC_COLLATE`, `LC_MONETARY`, `LC_NUMERIC`, `LC_PAPER`, `LC_TELEPHONE`, `LC_MEASUREMENT` mostly copied from `fr_BE`.
- **Risks/study notes:** Mixed orthography/comments; strong dependency on `fr_BE` means behavior changes there propagate here.

## `wa_BE@euro`
- **Purpose:** Euro variant wrapper for Walloon Belgium.
- **Key symbols/config:** Mostly category-level `copy "wa_BE"`, with `LC_MONETARY` from `fr_BE@euro`.
- **Dependencies/integration:** Thin compatibility locale that composes existing locale definitions.
- **Risks/study notes:** Minimal independent data; any issue in `wa_BE`/`fr_BE@euro` directly affects this variant.

## `wae_CH`
- **Purpose:** Walser locale for Switzerland.
- **Key symbols/config:** Custom Walser day/month names and messages; personal salutations in `LC_NAME`; Swiss address identifiers.
- **Dependencies/integration:** CTYPE/monetary/numeric/paper/telephone/measurement copied from `de_CH`; collation from `iso14651_t1`.
- **Risks/study notes:** `country_post "DH"` conflicts with comment saying CH; `lang_ab` is empty, suggesting incomplete ISO-639-1 handling.

## `wal_ET`
- **Purpose:** Wolaytta locale for Ethiopia, combining Ethiopian shared defaults with Wolaytta-specific language data.
- **Key symbols/config:** Custom `LC_TIME`, `LC_NAME`, `LC_ADDRESS`; Ethiopic-script strings.
- **Dependencies/integration:** `LC_COLLATE` from `am_ET`, and many categories from `ti_ET`.
- **Risks/study notes:** Comment flags historical country numeric code ambiguity; `lang_ab` not set (only `lang_term/lang_lib`).

## `wo_SN`
- **Purpose:** Wolof locale for Senegal with localized messages/time and XOF currency.
- **Key symbols/config:** Custom Wolof day/month names, yes/no strings, CFA monetary settings.
- **Dependencies/integration:** CTYPE/collate from i18n + iso14651; some generic i18n copies for paper/measurement.
- **Risks/study notes:** `LC_NUMERIC` disables grouping (`grouping -1`, empty thousands separator), which may surprise apps expecting grouped display.

## `xh_ZA`
- **Purpose:** Xhosa locale for South Africa.
- **Key symbols/config:** Localized `LC_TIME`, `LC_MESSAGES`, and salutations in `LC_NAME`; Xhosa language/country metadata in `LC_ADDRESS`.
- **Dependencies/integration:** Many categories copied from `en_ZA`; CTYPE/collate use standard i18n + iso14651.
- **Risks/study notes:** Similar structure to other South African locales; quality depends on shared `en_ZA` behavior plus local lexicon accuracy.

## `yi_US`
- **Purpose:** Yiddish locale for US with rich Hebrew-aware collation and transliteration support.
- **Key symbols/config:** Custom `LC_COLLATE` implementing CLDR-like ordering for Hebrew punctuation/digraph/diacritic variants; CTYPE translit for Yiddish digraph chars (`U+05F0..U+05F2`).
- **Dependencies/integration:** `copy "iso14651_t1"` baseline then heavy reorder/custom elements; US defaults for numeric/monetary/telephone/paper.
- **Risks/study notes:** `LC_ADDRESS.postal_fmt` contains suspicious literal `5e`; `LC_NAME` still copied from `en_US` with FIXME.

## `yo_NG`
- **Purpose:** Yoruba locale for Nigeria with language-specific collation and time/messages.
- **Key symbols/config:** Collation adds `ẹ`, `gb`, `ọ`, `ṣ` with precomposed+combining support; custom Yoruba month/day names and yes/no strings.
- **Dependencies/integration:** `copy "iso14651_t1"` base collation; many categories copied from `en_NG`.
- **Risks/study notes:** `LC_NAME` and `LC_ADDRESS` marked FIXME; `country_car "WAN"` may need validation against current standards.

## `yue_HK`
- **Purpose:** Cantonese (Yue) locale for Hong Kong.
- **Key symbols/config:** Cantonese-oriented `LC_TIME` strings (`點/分/秒`) and yes/no strings (`係/唔係`).
- **Dependencies/integration:** CTYPE from `zh_CN`; monetary/numeric/paper/telephone/measurement from `zh_HK`; name from `zh_TW`.
- **Risks/study notes:** Hybrid inheritance (HK + TW + CN) is pragmatic but may create subtle style inconsistencies across categories.

## `yuw_PG`
- **Purpose:** Yau/Nungon locale for Papua New Guinea.
- **Key symbols/config:** Custom localized weekday/month names and messages; PGK monetary and numeric formats.
- **Dependencies/integration:** Uses generic i18n for CTYPE/collate and some categories; local definitions for address/telephone.
- **Risks/study notes:** `country_post` and `lang_ab` are empty; comments rely on Wikipedia for endonym note, indicating partial standardization.

## `zgh_MA`
- **Purpose:** Moroccan Tamazight locale (Tifinagh script) for Morocco.
- **Key symbols/config:** Tifinagh `LC_TIME`, `LC_MESSAGES`, `LC_NAME`, `LC_ADDRESS`; monetary set to MAD with symbol `ⴷ.ⵎ`.
- **Dependencies/integration:** Standard i18n + iso14651 base; measurement copied from `ar_MA`.
- **Risks/study notes:** `int_frac_digits/frac_digits` set to 3 (unusual for MAD), and one `abmon` entry is Latin `Apr`, suggesting data consistency checks are needed.

## `zh_CN`
- **Purpose:** Base Chinese locale for PRC; foundational locale reused by many others.
- **Key symbols/config:** CTYPE adds custom `hanzi` class; collation uses `iso14651_t1_pinyin`; standard CNY, Chinese date/time/name/address formats.
- **Dependencies/integration:** Built on `i18n`; serves as upstream copy target for `zh_HK`, `zh_SG`, `ug_CN`, etc.
- **Risks/study notes:** Hanzi class range (`U+4E00..U+9FA5`) is legacy-limited and excludes much newer CJK ranges; metadata is very old (2000).

## `zh_HK`
- **Purpose:** Chinese locale for Hong Kong with HK-specific monetary/time conventions.
- **Key symbols/config:** HKD formatting, HK date/time patterns, Chinese yes/no expressions.
- **Dependencies/integration:** CTYPE copied from `zh_CN`; collation from plain `iso14651_t1`; several other categories local or i18n-derived.
- **Risks/study notes:** `name_fmt "%f%t%d1"` appears malformed (`d1` literal-like token); country name not explicitly set in `LC_ADDRESS`.

## `zh_SG`
- **Purpose:** Chinese locale for Singapore.
- **Key symbols/config:** SGD monetary settings, Simplified Chinese date/time strings, Chinese weekday/month naming.
- **Dependencies/integration:** CTYPE from `zh_CN`; messages from `zh_CN`; paper/measurement from `en_SG`.
- **Risks/study notes:** `LC_NAME` uses English honorifics (`Mr./Mrs.`), reflecting Singapore bilingual conventions but potentially mixed-style for all-Chinese contexts.

## `zh_TW`
- **Purpose:** Chinese locale for Taiwan with ROC-era support.
- **Key symbols/config:** Taiwan monetary settings (`NT$`), Traditional Chinese names, `era` definitions for Minguo calendar, Taiwan address/telephone formats.
- **Dependencies/integration:** CTYPE from `zh_CN`; collation from `iso14651_t1`.
- **Risks/study notes:** `d_t_fmt/date_fmt` are split across continuation lines with `/`, so parser correctness depends on strict locale syntax handling; terminology is older (“R.O.C.” conventions).

## `zu_ZA`
- **Purpose:** Zulu locale for South Africa.
- **Key symbols/config:** Custom Zulu day/month names, yes/no strings (`yebo/cha`), local salutations in `LC_NAME`.
- **Dependencies/integration:** CTYPE/collate from i18n + iso14651; monetary/numeric/paper/telephone/measurement copied from `en_ZA`.
- **Risks/study notes:** Similar maintenance profile to other legacy South African locales; mostly stable but still inherits any upstream `en_ZA` behavior shifts.

