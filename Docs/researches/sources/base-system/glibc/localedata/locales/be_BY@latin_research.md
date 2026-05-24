# Research: sources/base-system/glibc/localedata/locales/be_BY@latin

Source group: `group-002384-52399dda834f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/localedata/locales/C`
- **Purpose:** Defines glibc’s `C.UTF-8`-style baseline locale behavior.
- **Key config/symbols:** `LC_CTYPE` from `i18n_ctype`; neutral + combining transliteration; `LC_COLLATE` uses `codepoint_collation`; POSIX-like numeric/time/messages defaults.
- **Dependencies:** `i18n_ctype`, `translit_neutral`, `translit_combining`.
- **Integration role:** Reference-safe fallback locale for deterministic parsing/sorting/formatting.
- **Risks/study notes:** `LC_TIME` week settings intentionally match builtin C/POSIX (Sunday-based); transliteration fallback is `?`, which impacts lossy conversions.

### `sources/base-system/glibc/localedata/locales/POSIX`
- **Purpose:** Canonical POSIX locale definition in explicit Unicode codepoints.
- **Key config/symbols:** Full ASCII `LC_CTYPE` classes and case maps; explicit ASCII `LC_COLLATE` order table; classic POSIX date/time/message patterns.
- **Dependencies:** Self-contained (no `copy` includes).
- **Integration role:** Standards baseline; often used for strict portable behavior.
- **Risks/study notes:** Very ASCII-centric semantics; differs from `C` file in some practical defaults (`yesstr`/`nostr`, date representation encoding style).

### `sources/base-system/glibc/localedata/locales/aa_DJ`
- **Purpose:** Afar locale for Djibouti.
- **Key config/symbols:** Currency `DJF`/`Fdj`; Afar month/day names; `first_weekday 7`.
- **Dependencies:** `iso14651_t1`, `i18n`, `translit_combining`, `aa_ET` (messages).
- **Integration role:** Regionalized Afar formatting with Djibouti-specific address/telephone/monetary data.
- **Risks/study notes:** Uses narrow no-break space in `mon_thousands_sep`; message prompts inherited from Ethiopia variant.

### `sources/base-system/glibc/localedata/locales/aa_ER`
- **Purpose:** Afar locale for Eritrea.
- **Key config/symbols:** Extensive reuse of Eritrean Tigrinya settings; Afar-specific address/name/time labels.
- **Dependencies:** Heavy `copy "ti_ER"`; `copy "aa_ET"` for messages.
- **Integration role:** Hybrid locale: Eritrea infrastructure + Afar linguistic labels.
- **Risks/study notes:** `d_fmt` uses escaped slashes (`%d//%m//%Y`); mixed inheritance can cause non-Afar defaults in non-overridden categories.

### `sources/base-system/glibc/localedata/locales/aa_ET`
- **Purpose:** Afar locale for Ethiopia.
- **Key config/symbols:** Afar date/time and yes/no strings (`Yeey`/`Maleey`); Ethiopia identifiers.
- **Dependencies:** `am_ET` collation, `ti_ET` for ctype and several technical categories.
- **Integration role:** Base Afar locale variant reused by `aa_DJ`/`aa_ER` messages.
- **Risks/study notes:** `country_num` comment flags historical ISO mismatch; split inheritance across Amharic/Tigrinya is a maintenance hotspot.

### `sources/base-system/glibc/localedata/locales/ab_GE`
- **Purpose:** Abkhazian locale for Georgia.
- **Key config/symbols:** Abkhaz month/day names; yes/no in Abkhaz; localized address names.
- **Dependencies:** Broad `copy "ka_GE"` for non-time/message/address categories.
- **Integration role:** Thin language overlay on Georgian locale infrastructure.
- **Risks/study notes:** `postal_fmt` appears unusual (`... %h 5e ...`) and worth validation.

### `sources/base-system/glibc/localedata/locales/af_ZA`
- **Purpose:** Afrikaans locale for South Africa.
- **Key config/symbols:** Afrikaans day/month names, salutations (`mnr`, `mev`, etc.), localized address metadata.
- **Dependencies:** `i18n`, `translit_combining`, `iso14651_t1`, and `en_ZA` for monetary/numeric/paper/telephone/measurement.
- **Integration role:** Mature locale with detailed historical changelog and regional defaults.
- **Risks/study notes:** `d_fmt` escaped slashes (`%d//%m//%Y`); `t_fmt_ampm` disabled despite `am_pm` entries.

### `sources/base-system/glibc/localedata/locales/agr_PE`
- **Purpose:** Awajún (Aguaruna) locale for Peru.
- **Key config/symbols:** Awajún month/day naming; `yesstr`/`nostr` (`ehe`/`atsa`).
- **Dependencies:** `es_ES` ctype, `iso14651_t1` collation, and broad `es_PE` copies.
- **Integration role:** Language-specific time/messages/address on Spanish-Peru technical base.
- **Risks/study notes:** `lang_ab`/`lang_term` intentionally empty while `lang_lib="agr"`; consumers relying on 639-1/2 fields may break.

### `sources/base-system/glibc/localedata/locales/ak_GH`
- **Purpose:** Akan locale for Ghana.
- **Key config/symbols:** Akan calendar strings; `GHS` + symbol `GH₵`; yes/no `Yiw`/`Daabi`.
- **Dependencies:** `i18n`, `translit_combining`, `iso14651_t1`, and `i18n` copies for paper/measurement.
- **Integration role:** Full localized locale with explicit numeric, monetary, address, and telephone settings.
- **Risks/study notes:** `p_cs_precedes=0` with space-separated currency is notable; verify expected rendering in apps.

### `sources/base-system/glibc/localedata/locales/am_ET`
- **Purpose:** Amharic locale for Ethiopia with rich transliteration.
- **Key config/symbols:** Very large Ethiopic-to-Latin transliteration map; Amharic calendar/messages/name/address.
- **Dependencies:** `iso14651_t1`, `i18n`, `translit_combining`.
- **Integration role:** Core Ethiopic locale reused by other Ethiopian/Afar variants.
- **Risks/study notes:** Large manual transliteration table is high-maintenance and typo-prone; duplicate key entries appear in some blocks.

### `sources/base-system/glibc/localedata/locales/an_ES`
- **Purpose:** Aragonese locale for Spain.
- **Key config/symbols:** Aragonese weekday/month names; yes/no (`sí`/`no`).
- **Dependencies:** Mostly `copy "es_ES"` for structure categories.
- **Integration role:** Lightweight linguistic overlay on Spanish locale.
- **Risks/study notes:** Uses empty AM/PM and `t_fmt_ampm`; check 12h formatting expectations.

### `sources/base-system/glibc/localedata/locales/anp_IN`
- **Purpose:** Angika locale for India.
- **Key config/symbols:** Devanagari day/month names; localized yes/no.
- **Dependencies:** Heavy reuse of `hi_IN`.
- **Integration role:** Angika time/messages/name/address customization over Hindi technical defaults.
- **Risks/study notes:** `name_ms` is `"कुमार"` (male title) and may not match expected neutral usage.

### `sources/base-system/glibc/localedata/locales/ar_AE`
- **Purpose:** Arabic locale for UAE.
- **Key config/symbols:** `AED` monetary config; Arabic calendar strings; Sunday first weekday/workday.
- **Dependencies:** `copy "ar_EG"` for ctype/messages, `iso14651_t1`, `i18n` paper/measurement.
- **Integration role:** Template-style Gulf Arabic locale with local currency/address/telephone.
- **Risks/study notes:** `LC_NAME` remains English honorifics (`Mr.` etc.), likely legacy placeholder.

### `sources/base-system/glibc/localedata/locales/ar_BH`
- **Purpose:** Arabic locale for Bahrain.
- **Key config/symbols:** `BHD` currency, Arabic date/time formats.
- **Dependencies:** Same pattern as `ar_AE` (`ar_EG`, `iso14651_t1`, `i18n`).
- **Integration role:** Country variant in shared Arabic locale family.
- **Risks/study notes:** `country_num 048` uses leading zeros; parsers expecting strict integer strings may be sensitive.

### `sources/base-system/glibc/localedata/locales/ar_DZ`
- **Purpose:** Arabic locale for Algeria.
- **Key config/symbols:** `DZD` currency; Maghreb month forms (`جانفي`, `فيفري`, etc.).
- **Dependencies:** `ar_EG` ctype/messages + `iso14651_t1`.
- **Integration role:** Algeria-specific lexical/time variation within common Arabic template.
- **Risks/study notes:** Keeps 12h formatting style despite regional 24h preference in many contexts.

### `sources/base-system/glibc/localedata/locales/ar_EG`
- **Purpose:** Arabic locale for Egypt; acts as base for many `ar_*`.
- **Key config/symbols:** Arabic messages (`نعم`/`لا`), `EGP` currency, standard Arabic month/day names.
- **Dependencies:** `i18n`, `translit_combining`, `iso14651_t1`.
- **Integration role:** Shared dependency locale for many Arab-country variants.
- **Risks/study notes:** `country_car "ET"` appears non-obvious for Egypt and should be verified.

### `sources/base-system/glibc/localedata/locales/ar_IN`
- **Purpose:** Arabic locale for India.
- **Key config/symbols:** Arabic language time/messages with Indian numeric/monetary infrastructure.
- **Dependencies:** `ar_EG` ctype/messages; `hi_IN` monetary/numeric/paper/telephone/measurement.
- **Integration role:** Cross-locale hybrid for Arabic language users in India.
- **Risks/study notes:** Mixed-script/mixed-format inheritance can surprise apps (Arabic text + Indian grouping/date conventions).

### `sources/base-system/glibc/localedata/locales/ar_IQ`
- **Purpose:** Arabic locale for Iraq.
- **Key config/symbols:** Iraqi month names (`كانون`, `تشرين`, etc.); `IQD`.
- **Dependencies:** `ar_EG` + `iso14651_t1`.
- **Integration role:** Country override for calendar lexicon and financial metadata.
- **Risks/study notes:** `LC_NAME` still English honorifics; likely not localized.

### `sources/base-system/glibc/localedata/locales/ar_JO`
- **Purpose:** Arabic locale for Jordan.
- **Key config/symbols:** Jordanian month forms with manual line wraps in tokens; `JOD`.
- **Dependencies:** `ar_EG`, `iso14651_t1`.
- **Integration role:** Regional Arabic locale.
- **Risks/study notes:** Embedded split strings (`"كانون ال/ ثاني"`) are fragile and easy to misparse/edit incorrectly.

### `sources/base-system/glibc/localedata/locales/ar_KW`
- **Purpose:** Arabic locale for Kuwait.
- **Key config/symbols:** `KWD` monetary rules and standard Arabic month/day forms.
- **Dependencies:** `ar_EG`, `iso14651_t1`, `i18n`.
- **Integration role:** Country parameterization in shared Arabic stack.
- **Risks/study notes:** Mostly boilerplate; divergence risk if base `ar_EG` changes and country files lag.

### `sources/base-system/glibc/localedata/locales/ar_LB`
- **Purpose:** Arabic locale for Lebanon.
- **Key config/symbols:** Lebanese-style month names with line-broken forms; `LBP`; `first_weekday 2`.
- **Dependencies:** `ar_EG`, `iso14651_t1`.
- **Integration role:** Lebanon variant with Monday-first week.
- **Risks/study notes:** Same split-token fragility as `ar_JO`; verify whitespace/newline handling.

### `sources/base-system/glibc/localedata/locales/ar_LY`
- **Purpose:** Arabic locale for Libya.
- **Key config/symbols:** `LYD` currency; standard Arabic weekday/month set.
- **Dependencies:** `ar_EG`, `iso14651_t1`.
- **Integration role:** Country-specific metadata plus common Arabic core.
- **Risks/study notes:** Legacy title mentions “Libyan Arab Jamahiriya” (historical naming).

### `sources/base-system/glibc/localedata/locales/ar_MA`
- **Purpose:** Arabic locale for Morocco.
- **Key config/symbols:** Moroccan month lexicon (`يوليوز`, `غشت`, etc.); 24h time (`%H`) and no `t_fmt_ampm`.
- **Dependencies:** `ar_EG`, `iso14651_t1`.
- **Integration role:** Distinct Maghrebi time/date conventions within Arabic family.
- **Risks/study notes:** Uses textual month date formats rather than numeric; can affect parsing expectations.

### `sources/base-system/glibc/localedata/locales/ar_OM`
- **Purpose:** Arabic locale for Oman.
- **Key config/symbols:** `OMR` currency; standard Arabic calendar terms.
- **Dependencies:** `ar_EG`, `iso14651_t1`.
- **Integration role:** Oman-specific financial/address/telephone metadata.
- **Risks/study notes:** `LC_NAME` remains English placeholders.

### `sources/base-system/glibc/localedata/locales/ar_QA`
- **Purpose:** Arabic locale for Qatar.
- **Key config/symbols:** `QAR` monetary metadata; common Arabic day/month set.
- **Dependencies:** `ar_EG`, `iso14651_t1`.
- **Integration role:** Country variant in templated Arabic locales.
- **Risks/study notes:** Similar to neighbors; low localization depth outside currency/address.

### `sources/base-system/glibc/localedata/locales/ar_SA`
- **Purpose:** Arabic locale for Saudi Arabia, older hand-authored style.
- **Key config/symbols:** Custom full `LC_COLLATE` table (Latin+Arabic ordering, ignores Arabic diacritics); `SAR` with 2 fraction digits; custom time formats (`%k`).
- **Dependencies:** `ar_EG` ctype/messages, `i18n` for paper/measurement.
- **Integration role:** Outlier locale with bespoke collation instead of `iso14651_t1`.
- **Risks/study notes:** Diverges from other `ar_*`; collation maintenance risk and behavior inconsistencies likely.

### `sources/base-system/glibc/localedata/locales/ar_SD`
- **Purpose:** Arabic locale for Sudan.
- **Key config/symbols:** `SDG` currency; standard Arabic time/messages.
- **Dependencies:** `ar_EG`, `iso14651_t1`.
- **Integration role:** Sudan country metadata within shared Arabic template.
- **Risks/study notes:** Revision 1.1 but mostly template content; potential stale currency/format assumptions.

### `sources/base-system/glibc/localedata/locales/ar_SS`
- **Purpose:** Arabic locale for South Sudan.
- **Key config/symbols:** `SSP` with currency symbol `£`; `first_weekday 2`.
- **Dependencies:** `ar_EG`, `iso14651_t1`.
- **Integration role:** Post-split South Sudan variant.
- **Risks/study notes:** `country_car "SUD"` appears inherited from Sudan and may be outdated.

### `sources/base-system/glibc/localedata/locales/ar_SY`
- **Purpose:** Arabic locale for Syria.
- **Key config/symbols:** Levant month names with wrapped tokens; `SYP`.
- **Dependencies:** `ar_EG`, `iso14651_t1`.
- **Integration role:** Syria-specific metadata + shared Arabic core.
- **Risks/study notes:** Multi-line split month literals are editing-sensitive.

### `sources/base-system/glibc/localedata/locales/ar_TN`
- **Purpose:** Arabic locale for Tunisia.
- **Key config/symbols:** Tunisian/French-influenced month names (`جانفي`, `فيفري`, ...); `TND`.
- **Dependencies:** `ar_EG`, `iso14651_t1`.
- **Integration role:** Maghreb lexical variant.
- **Risks/study notes:** `first_workday 1` set, but no explicit `first_weekday`; app behavior depends on defaults.

### `sources/base-system/glibc/localedata/locales/ar_YE`
- **Purpose:** Arabic locale for Yemen.
- **Key config/symbols:** `YER`; common Arabic day/month set.
- **Dependencies:** `ar_EG`, `iso14651_t1`.
- **Integration role:** Yemen country metadata in shared family.
- **Risks/study notes:** `country_car "YAR"` is historical/legacy style.

### `sources/base-system/glibc/localedata/locales/as_IN`
- **Purpose:** Assamese locale for India.
- **Key config/symbols:** Assamese day/month, Assamese yes/no, local name titles.
- **Dependencies:** `bn_BD` ctype, `en_IN` numeric, `hi_IN` monetary/paper/measurement.
- **Integration role:** Assamese linguistic layer over mixed Indian base locales.
- **Risks/study notes:** Mixed inheritance can produce non-Assamese technical conventions (e.g., number formatting from `en_IN`).

### `sources/base-system/glibc/localedata/locales/ast_ES`
- **Purpose:** Asturian locale for Spain.
- **Key config/symbols:** Asturian weekdays/months including `alt_mon` vs genitive `mon`; yes/no `sí`/`non`.
- **Dependencies:** Extensive `es_ES` copies.
- **Integration role:** Strong LC_TIME localization on Spanish structural defaults.
- **Risks/study notes:** Dual month sets (`alt_mon`, `mon`) require applications that support contextual month forms.

### `sources/base-system/glibc/localedata/locales/ayc_PE`
- **Purpose:** Aymara (Southern) locale for Peru.
- **Key config/symbols:** Aymara-transliterated month/day names; localized yes/no (`Ukhamawa`/`Janiwa`).
- **Dependencies:** `es_ES` ctype, `iso14651_t1`, and `es_PE` technical categories.
- **Integration role:** Indigenous language support with Peru-specific administrative data.
- **Risks/study notes:** Comment flags TODO for Aymara-specific address details; likely incomplete localization depth.

### `sources/base-system/glibc/localedata/locales/az_AZ`
- **Purpose:** Azerbaijani (Latin script) locale for Azerbaijan.
- **Key config/symbols:** Custom collation insertions for `ç, ğ, ə, ı, ö, ş, ü, q, x, w`; `AZN` monetary; Azerbaijani yes/no logic.
- **Dependencies:** `iso14651_t1`, `tr_TR` ctype.
- **Integration role:** Fully customized locale for Azerbaijani sorting/formatting behavior.
- **Risks/study notes:** `LC_ADDRESS` and `LC_NAME` marked `FIXME` with placeholder `"???"`; not production-complete there.

### `sources/base-system/glibc/localedata/locales/az_IR`
- **Purpose:** South Azerbaijani locale for Iran (Arabic script).
- **Key config/symbols:** Persian-derived digits/time (`alt_digits`), Azerbaijani Arabic-script messages, local name forms.
- **Dependencies:** Broad `copy "fa_IR"` across many categories.
- **Integration role:** Transitional locale built atop Persian infrastructure.
- **Risks/study notes:** Many `FIXME` comments (collation, orthography gaps, missing Unicode chars); reliability is partial.

### `sources/base-system/glibc/localedata/locales/be_BY`
- **Purpose:** Belarusian locale for Belarus (Cyrillic).
- **Key config/symbols:** Belarusian collation tweaks for `ё` and `ў`; rich month forms (`alt_mon`, `mon`); Belarusian yes/no.
- **Dependencies:** `iso14651_t1`, `i18n`, `translit_combining`.
- **Integration role:** Primary Belarusian locale.
- **Risks/study notes:** Currency still `BYR` (legacy code); may be outdated relative to modern monetary code usage.

### `sources/base-system/glibc/localedata/locales/be_BY@latin`
- **Purpose:** Belarusian Latin-script locale.
- **Key config/symbols:** Latin transliteration day/month/name/address; monetary still Belarusian conventions.
- **Dependencies:** `i18n`; multiple `copy "be_BY"` categories; `iso14651_t1` collation.
- **Integration role:** Script variant for Belarusian language users.
- **Risks/study notes:** Minimal message data (`yesexpr/noexpr` only, no `yesstr/nostr`); may affect UI prompts.

### `sources/base-system/glibc/localedata/locales/bem_ZM`
- **Purpose:** Bemba locale for Zambia.
- **Key config/symbols:** Bemba calendar terms; `ZMW`/`K` currency; localized `Ee`/`Awe`.
- **Dependencies:** `i18n`, `translit_combining`, `iso14651_t1`.
- **Integration role:** End-to-end localized locale for Zambian Bemba.
- **Risks/study notes:** `LC_NAME name_fmt` includes unusual tokens (`%d1%g`, `%M`) that should be syntax-validated.

### `sources/base-system/glibc/localedata/locales/ber_DZ`
- **Purpose:** Berber (Latin) locale for Algeria.
- **Key config/symbols:** Copies Kabyle messages/collation; Arabic-style DZD monetary conventions.
- **Dependencies:** `i18n`, `translit_combining`, `kab_DZ`, `ar_DZ`.
- **Integration role:** Incomplete Berber wrapper locale.
- **Risks/study notes:** Multiple TODO/FIXME sections; `LC_TIME` appears copied from Azerbaijani placeholders, likely incorrect.

### `sources/base-system/glibc/localedata/locales/ber_MA`
- **Purpose:** Berber (Tifinagh) locale for Morocco.
- **Key config/symbols:** Custom Tifinagh collation elements; Tifinagh `country_name`/`lang_name`; MAD currency symbol in Tifinagh.
- **Dependencies:** `iso14651_t1`, `i18n`, `translit_combining`.
- **Integration role:** Script-focused Berber locale with partial coverage.
- **Risks/study notes:** Many FIXME blocks; `LC_TIME` and `LC_MESSAGES` still non-Berber placeholders.

### `sources/base-system/glibc/localedata/locales/bg_BG`
- **Purpose:** Bulgarian base locale.
- **Key config/symbols:** Massive Cyrillic reorder section before Latin; Bulgarian dates/currency/messages/name/address.
- **Dependencies:** `i18n`, `translit_combining`, `iso14651_t1`.
- **Integration role:** Foundational Bulgarian locale for multiple charset builds.
- **Risks/study notes:** Very large manual collation list is hard to maintain; `postal_fmt` has suspicious `%sN` typo pattern.

### `sources/base-system/glibc/localedata/locales/bhb_IN`
- **Purpose:** Bhili (Devanagari) locale for India.
- **Key config/symbols:** Mostly inherited Hindi conventions; English month/day/time strings in `LC_TIME`.
- **Dependencies:** `ks_IN`, `iso14651_t1`, and broad `hi_IN`.
- **Integration role:** Early-stage locale scaffold with limited Bhili-specific data.
- **Risks/study notes:** `LC_TIME` is fully English, not Bhili; likely placeholder quality.

### `sources/base-system/glibc/localedata/locales/bho_IN`
- **Purpose:** Bhojpuri locale for India.
- **Key config/symbols:** Hindi-like Devanagari calendar and names; Hindi inherited technical settings.
- **Dependencies:** Heavy `copy "hi_IN"`.
- **Integration role:** Bhojpuri localization largely through Hindi baseline.
- **Risks/study notes:** Formatting around `%` in `abmon/mon` lines is fragile; check parser compatibility.

### `sources/base-system/glibc/localedata/locales/bho_NP`
- **Purpose:** Bhojpuri locale for Nepal.
- **Key config/symbols:** Linguistic categories copied from `bho_IN`; monetary/numeric/infra from `ne_NP`.
- **Dependencies:** `bho_IN`, `ne_NP`.
- **Integration role:** Regional adaptation of Bhojpuri to Nepal standards.
- **Risks/study notes:** Hybrid inheritance must be tested for script/digit consistency in UI and parsing paths.

### `sources/base-system/glibc/localedata/locales/bi_VU`
- **Purpose:** Bislama locale for Vanuatu.
- **Key config/symbols:** Bislama calendar names; `VUV`/`VT`; localized yes/no strings.
- **Dependencies:** `i18n`, `translit_combining`, `iso14651_t1`, `en_US` names.
- **Integration role:** Full Vanuatu locale with Bislama language labeling.
- **Risks/study notes:** `postal_fmt` is very minimal (`%a%b%s%c`), likely underspecified for real addresses.

### `sources/base-system/glibc/localedata/locales/bn_BD`
- **Purpose:** Bangla locale for Bangladesh.
- **Key config/symbols:** Bangla digits via `outdigit` and `map to_inpunct`; `BDT`/`৳`; Bangla calendar and messages.
- **Dependencies:** `i18n`, `translit_combining`, `iso14651_t1`.
- **Integration role:** Primary Bangla reference locale.
- **Risks/study notes:** `grouping 3;2` affects numeric parsing/formatting expectations; ensure callers support Indian-style grouping.

### `sources/base-system/glibc/localedata/locales/bn_IN`
- **Purpose:** Bangla locale for India.
- **Key config/symbols:** Bangla language/time/messages; Indian grouping (`3;2`); Hindi monetary/infra.
- **Dependencies:** `bn_BD` ctype/messages, `hi_IN` for several categories, `iso14651_t1`.
- **Integration role:** India-specific Bangla variant.
- **Risks/study notes:** Mixed inheritance (Bangla + Hindi infra) should be validated in downstream locale-sensitive apps.

### `sources/base-system/glibc/localedata/locales/bo_CN`
- **Purpose:** Tibetan locale for China.
- **Key config/symbols:** Tibetan day/month/date/time phrases; Tibetan yes/no; address/name placeholders.
- **Dependencies:** `i18n`, `translit_combining`, `dz_BT` collation, `zh_CN` numeric/monetary/infra.
- **Integration role:** Tibetan-language layer over Chinese regional standards.
- **Risks/study notes:** `LC_NAME` and parts of `LC_ADDRESS` marked `FIXME`; incomplete person/address conventions.

### `sources/base-system/glibc/localedata/locales/bo_IN`
- **Purpose:** Tibetan locale for India.
- **Key config/symbols:** Copies Tibetan linguistic behavior from `bo_CN`; Indian monetary/infra from `hi_IN`.
- **Dependencies:** `bo_CN`, `hi_IN`.
- **Integration role:** Regional Tibetan variant for India.
- **Risks/study notes:** Contains explicit FIXME for numeric assumptions and name/address completeness.

### `sources/base-system/glibc/localedata/locales/br_FR`
- **Purpose:** Breton locale for France.
- **Key config/symbols:** Custom `ch`/`c'h` collation elements; Breton month/day names; `yesstr/nostr` (`ya`/`ket`).
- **Dependencies:** `iso14651_t1`; many `fr_FR` copies; `en_DK` ctype.
- **Integration role:** Breton linguistic overlay on French regional defaults.
- **Risks/study notes:** `LC_NAME`/`LC_ADDRESS` flagged FIXME; mixed punctuation apostrophe variants in time strings can impact text normalization.

