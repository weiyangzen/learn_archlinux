# Research: sources/base-system/glibc/localedata/locales/gez_ER@abegede

Source group: `group-002386-bd0bac4569db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/localedata/locales/en_DK`
- **Purpose/integration:** English-for-Denmark locale, often used as “continental English”; feeds `localedef` category data.
- **Key config:** ISO-style date/time (`%Y-%m-%d`), Danish numeric/monetary separators (`,` decimal, `.` grouping), multilingual `yesexpr`.
- **Deps/risks/study:** `LC_CTYPE` from `en_GB`, collation from `iso14651_t1`, paper/telephone/measurement from `da_DK`; mixed-language yes/no regex and comments indicate intentional cross-country use.

### `sources/base-system/glibc/localedata/locales/en_GB`
- **Purpose/integration:** Core British English locale reused by many `en_*`.
- **Key config:** `GBP`/`£`, `dd/mm/yy`, 24h + `am/pm` forms, UK telephone formats.
- **Deps/risks/study:** `LC_CTYPE` from `en_US`, collation from `iso14651_t1`, messages/name from `en_US`; important baseline dependency for downstream locales.

### `sources/base-system/glibc/localedata/locales/en_HK`
- **Purpose/integration:** English locale for Hong Kong SAR.
- **Key config:** `HKD`/`HK$`, US-style numeric punctuation, full English long date strings with 12h `AM/PM`.
- **Deps/risks/study:** `LC_CTYPE` from `en_GB`, messages from `en_US`, collation from `iso14651_t1`; IBM-generated sections suggest legacy auto-generated provenance.

### `sources/base-system/glibc/localedata/locales/en_IE`
- **Purpose/integration:** English locale for Ireland.
- **Key config:** Euro monetary (`EUR`), `en_GB`-like formats with custom `LC_TIME`.
- **Deps/risks/study:** `LC_CTYPE`/numeric base from `en_GB`; strong copy-based composition means changes in `en_GB` propagate behavior.

### `sources/base-system/glibc/localedata/locales/en_IE@euro`
- **Purpose/integration:** Euro variant wrapper for Irish English.
- **Key config:** Nearly all categories copied directly from `en_IE` (and `en_GB` for numeric via `en_IE` chain).
- **Deps/risks/study:** Minimal independent logic; maintenance risk is drift between metadata and copied behavior.

### `sources/base-system/glibc/localedata/locales/en_IL`
- **Purpose/integration:** English locale tuned for Israel.
- **Key config:** English time/day names, but monetary/numeric/paper/telephone/measurement copied from `he_IL`; `first_workday 1` (Sunday).
- **Deps/risks/study:** Hybrid locale; good example of language-vs-region split, but can surprise apps expecting consistent English-only conventions.

### `sources/base-system/glibc/localedata/locales/en_IN`
- **Purpose/integration:** English locale for India.
- **Key config:** Indian numeric grouping `3;2`, time with 12h `AM/PM`, monetary/paper/telephone/measurement from `hi_IN`.
- **Deps/risks/study:** Mixed English text + Hindi regional formats; verify app support for non-Western grouping logic.

### `sources/base-system/glibc/localedata/locales/en_NG`
- **Purpose/integration:** English locale for Nigeria, adapted from `en_ZA`.
- **Key config:** `NGN`/`₦`, mostly Western formats, explicit FIXME markers in multiple categories.
- **Deps/risks/study:** `LC_CTYPE` from `i18n`, paper/measurement/name from `en_DK`; quality risk flagged by in-file “should be checked and verified”.

### `sources/base-system/glibc/localedata/locales/en_NZ`
- **Purpose/integration:** English locale for New Zealand.
- **Key config:** `NZD`/`$`, standard dot/comma numeric punctuation.
- **Deps/risks/study:** `LC_TIME` copied from `en_AU`, messages from `en_US`, ctype from `en_GB`; behavior depends on AU/US upstream choices.

### `sources/base-system/glibc/localedata/locales/en_PH`
- **Purpose/integration:** English locale for Philippines.
- **Key config:** `PHP`/`₱`, 12h `AM/PM`, long-form weekday/month date styles.
- **Deps/risks/study:** `LC_CTYPE` from `en_US`, paper from `en_US`; IBM-generated sections, some formatting conventions may feel older.

### `sources/base-system/glibc/localedata/locales/en_SC`
- **Purpose/integration:** English locale for Seychelles.
- **Key config:** `SCR`/`SR`, `en_GB`-style numeric/time/messages via copies; simple Seychelles telephone/address fields.
- **Deps/risks/study:** Heavy `en_GB` reuse; local telephone/address comments cite web references, so validation freshness matters.

### `sources/base-system/glibc/localedata/locales/en_SE`
- **Purpose/integration:** English locale for Sweden (recent metadata date).
- **Key config:** Swedish numeric/monetary via `sv_SE`; ISO-8601 style datetime with timezone offset `%:z`.
- **Deps/risks/study:** Hybrid English text + Swedish regional formats; `country_name` is Swedish (“Sverige”), which may be intentional but noteworthy.

### `sources/base-system/glibc/localedata/locales/en_SG`
- **Purpose/integration:** English locale for Singapore.
- **Key config:** `SGD`/`$`, US-style separators, mixed 24h/12h time (`%r`, `%I:%M:%S %p`).
- **Deps/risks/study:** `LC_CTYPE` from `en_GB`, messages from `en_US`; mostly IBM-generated patterns.

### `sources/base-system/glibc/localedata/locales/en_US`
- **Purpose/integration:** Canonical U.S. English base locale used widely by other locales.
- **Key config:** `$`, `.` decimal and `,` grouping, U.S. date `%m/%d/%Y`, explicit AM/PM strings, US address/telephone/measurement.
- **Deps/risks/study:** `LC_CTYPE` from `i18n` + translit; critical upstream dependency, so changes have broad impact.

### `sources/base-system/glibc/localedata/locales/en_ZA`
- **Purpose/integration:** English locale for South Africa with detailed historical changelog.
- **Key config:** `ZAR`/`R`, dd/mm/yyyy style date, explicit local telephone/address conventions.
- **Deps/risks/study:** Strong standalone definitions (fewer copy shortcuts); good reference for regionally complete locale authoring.

### `sources/base-system/glibc/localedata/locales/en_ZM`
- **Purpose/integration:** English locale for Zambia.
- **Key config:** English time strings, monetary/paper/measurement/messages/telephone from `bem_ZM`.
- **Deps/risks/study:** Multi-locale composition (`en_GB` + `bem_ZM`); behavior quality tied to Bemba locale completeness.

### `sources/base-system/glibc/localedata/locales/en_ZW`
- **Purpose/integration:** English locale for Zimbabwe.
- **Key config:** Monetary set to `USD`, regional telephone for Zimbabwe.
- **Deps/risks/study:** CTYPE/collate/numeric/time/messages copied from `en_ZA`; currency choice may require periodic policy review.

### `sources/base-system/glibc/localedata/locales/eo`
- **Purpose/integration:** Esperanto locale without territory.
- **Key config:** Custom collation inserts ĉ/ĝ/ĥ/ĵ/ŝ/ŭ order; comma decimal, no thousands grouping, localized yes/no.
- **Deps/risks/study:** Monetary uses generic `XDR` and generic currency sign; strong language-focused locale, weak country-specific economics.

### `sources/base-system/glibc/localedata/locales/es_AR`
- **Purpose/integration:** Spanish locale for Argentina.
- **Key config:** `ARS`, comma decimal + dot grouping, Spanish day/month names.
- **Deps/risks/study:** Collate/ctype/messages from `es_ES`; mostly regional overrides for money/time/phone/address.

### `sources/base-system/glibc/localedata/locales/es_BO`
- **Purpose/integration:** Spanish locale for Bolivia.
- **Key config:** `BOB`/`Bs`, `es_ES` numeric and Spanish time strings.
- **Deps/risks/study:** Paper copied from `en_US`; used as time template by other locales (`es_CL`, `es_EC`, `es_CU`).

### `sources/base-system/glibc/localedata/locales/es_CL`
- **Purpose/integration:** Spanish locale for Chile.
- **Key config:** `CLP` money, numeric from `es_ES`.
- **Deps/risks/study:** `LC_TIME` copied from `es_BO`; watch inherited quirks from Bolivia template.

### `sources/base-system/glibc/localedata/locales/es_CO`
- **Purpose/integration:** Spanish locale for Colombia.
- **Key config:** `COP`, AM/PM explicitly enabled (`%I:%M:%S %p`), `int_select` set to `009`.
- **Deps/risks/study:** Commented FIXME near week data indicates known uncertainty.

### `sources/base-system/glibc/localedata/locales/es_CR`
- **Purpose/integration:** Spanish locale for Costa Rica.
- **Key config:** `CRC`/`₡`, narrow no-break space as thousands separator per cited decree, local `a.m./p.m.`.
- **Deps/risks/study:** More policy-referenced than peer files; verify separator handling in software that normalizes whitespace.

### `sources/base-system/glibc/localedata/locales/es_CU`
- **Purpose/integration:** Spanish locale for Cuba.
- **Key config:** `CUP`, currency after number (`p_cs_precedes 0`), numeric `grouping -1` (no grouping).
- **Deps/risks/study:** `LC_CTYPE` from `i18n` with translit; unusual `int_select 119` should be validated against telecom conventions.

### `sources/base-system/glibc/localedata/locales/es_DO`
- **Purpose/integration:** Spanish locale for Dominican Republic.
- **Key config:** `DOP`/`RD$`, dot decimal/comma grouping (unlike many ES locales).
- **Deps/risks/study:** Mostly standalone time block; address uses Spanish country name with diacritics.

### `sources/base-system/glibc/localedata/locales/es_EC`
- **Purpose/integration:** Spanish locale for Ecuador.
- **Key config:** Monetary `USD` with Spanish punctuation style.
- **Deps/risks/study:** Time copied from `es_BO`; potential mismatch with modern Ecuadorian date-time conventions if standards changed.

### `sources/base-system/glibc/localedata/locales/es_ES`
- **Purpose/integration:** Core Spain Spanish locale; major dependency for many `es_*`.
- **Key config:** Custom collation handling `ñ` order over `iso14651_t1`; euro monetary with comma decimal; localized yes/no.
- **Deps/risks/study:** Critical upstream for Spanish family; collation changes are high-impact across derived locales.

### `sources/base-system/glibc/localedata/locales/es_ES@euro`
- **Purpose/integration:** Euro wrapper variant for Spain Spanish.
- **Key config:** All major categories copied from `es_ES`.
- **Deps/risks/study:** Essentially aliasing behavior; low logic but potential metadata drift.

### `sources/base-system/glibc/localedata/locales/es_GT`
- **Purpose/integration:** Spanish locale for Guatemala.
- **Key config:** `GTQ`/`Q`, dot decimal/comma grouping.
- **Deps/risks/study:** Spanish linguistic categories from `es_ES`; regional overrides are mostly money/time/phone/address.

### `sources/base-system/glibc/localedata/locales/es_HN`
- **Purpose/integration:** Spanish locale for Honduras.
- **Key config:** `HNL`/`L`, numeric with dot decimal/comma thousands.
- **Deps/risks/study:** Similar pattern to `es_GT`; low uniqueness beyond monetary/telephony metadata.

### `sources/base-system/glibc/localedata/locales/es_MX`
- **Purpose/integration:** Spanish locale for Mexico.
- **Key config:** `MXN`/`$`, numeric thousands separator is narrow no-break space.
- **Deps/risks/study:** Diverges from common comma-grouping expectation; software must preserve U+202F.

### `sources/base-system/glibc/localedata/locales/es_NI`
- **Purpose/integration:** Spanish locale for Nicaragua.
- **Key config:** `NIO`/`C$`, 12h AM/PM enabled.
- **Deps/risks/study:** Mostly standalone for time/monetary; `es_ES` base for language/collation.

### `sources/base-system/glibc/localedata/locales/es_PA`
- **Purpose/integration:** Spanish locale for Panama.
- **Key config:** `PAB` and currency symbol encoded as `B/.` via escape form.
- **Deps/risks/study:** Another dot-decimal Spanish variant; validate currency symbol rendering in terminal/UI stacks.

### `sources/base-system/glibc/localedata/locales/es_PE`
- **Purpose/integration:** Spanish locale for Peru.
- **Key config:** `PEN` with `S/`, month variant “setiembre”, AM/PM enabled.
- **Deps/risks/study:** Local orthography in month names is intentional and may differ from pan-Hispanic defaults.

### `sources/base-system/glibc/localedata/locales/es_PR`
- **Purpose/integration:** Spanish locale for Puerto Rico.
- **Key config:** `USD` monetary, Spanish date names, U.S.-like paper and dial settings.
- **Deps/risks/study:** Hybrid ES language + US infrastructure conventions.

### `sources/base-system/glibc/localedata/locales/es_PY`
- **Purpose/integration:** Spanish locale for Paraguay.
- **Key config:** `PYG`/`Gs.`, comma decimal/dot grouping.
- **Deps/risks/study:** Standard `es_ES` inheritance pattern with regional currency/time.

### `sources/base-system/glibc/localedata/locales/es_SV`
- **Purpose/integration:** Spanish locale for El Salvador.
- **Key config:** `USD` monetary; Spanish time/date with empty AM/PM.
- **Deps/risks/study:** Paper from `en_US`; mixed regional profile similar to other Central American `es_*`.

### `sources/base-system/glibc/localedata/locales/es_US`
- **Purpose/integration:** Spanish language locale for U.S. context.
- **Key config:** Spanish text/date names, U.S. numeric/paper/measurement conventions, USD.
- **Deps/risks/study:** Strong hybrid locale; depends on `en_US` for numeric/paper/measurement.

### `sources/base-system/glibc/localedata/locales/es_UY`
- **Purpose/integration:** Spanish locale for Uruguay.
- **Key config:** `UYU`, “setiembre” month variant, first weekday Monday.
- **Deps/risks/study:** `es_ES` language base with local temporal variations.

### `sources/base-system/glibc/localedata/locales/es_VE`
- **Purpose/integration:** Spanish locale for Venezuela.
- **Key config:** Monetary still references `VEF` and `Bs.`.
- **Deps/risks/study:** Currency code appears historically stale; high-risk for modern monetary correctness.

### `sources/base-system/glibc/localedata/locales/et_EE`
- **Purpose/integration:** Estonian locale with tailored collation.
- **Key config:** CLDR-inspired collation for š/ž/õ/ä/ö/ü and explicit uppercase-first behavior.
- **Deps/risks/study:** Uses `i18n` ctype + translit; uppercase-first note says legacy compatibility retained despite uncertainty.

### `sources/base-system/glibc/localedata/locales/eu_ES`
- **Purpose/integration:** Basque locale for Spain.
- **Key config:** Basque weekdays/months; euro monetary; yes/no in Basque (`bai/ez`).
- **Deps/risks/study:** `LC_CTYPE` copied from `es_ES`; regional identity mainly in language-facing categories.

### `sources/base-system/glibc/localedata/locales/eu_ES@euro`
- **Purpose/integration:** Euro wrapper variant for Basque Spain.
- **Key config:** Mostly copies `eu_ES`; monetary explicitly sets euro with `frac_digits 0`.
- **Deps/risks/study:** Potential mismatch with current cent usage expectations due zero fractional digits.

### `sources/base-system/glibc/localedata/locales/fa_IR`
- **Purpose/integration:** Comprehensive Persian locale for Iran (UTF-8).
- **Key config:** Persian outdigits and input/output punctuation maps, extensive Arabic-script collation tailoring, RTL-aware time/telephone strings, `cal_direction 3`.
- **Deps/risks/study:** Highly complex and script-sensitive; biggest risk area is bidi/rendering behavior and compatibility with `%O`/`%I` alternate-digit handling.

### `sources/base-system/glibc/localedata/locales/ff_SN`
- **Purpose/integration:** Fulah (Pulaar) locale for Senegal.
- **Key config:** Localized month/day names, `XOF` monetary, yes/no (`Eey/Alaa`).
- **Deps/risks/study:** Core categories mostly standalone with `i18n` structural copies for paper/measurement.

### `sources/base-system/glibc/localedata/locales/fi_FI`
- **Purpose/integration:** Finnish locale with modernized CLDR-aligned collation.
- **Key config:** Detailed collation reorder for Nordic letters and stroked variants; euro monetary; narrow no-break separators.
- **Deps/risks/study:** Complex collation logic is high-impact; note explains intentional choice of CLDR “standard” over older traditional order.

### `sources/base-system/glibc/localedata/locales/fi_FI@euro`
- **Purpose/integration:** Euro wrapper variant for Finnish Finland.
- **Key config:** All categories copied from `fi_FI`.
- **Deps/risks/study:** Pure alias behavior; low maintenance except metadata consistency.

### `sources/base-system/glibc/localedata/locales/fil_PH`
- **Purpose/integration:** Filipino locale for Philippines.
- **Key config:** Custom collation adds `ñ` and `ng` digraph order; localized time/month/day and yes/no.
- **Deps/risks/study:** `LC_TELEPHONE` copied from `en_PH`; mixed Filipino language + English-derived infra data.

### `sources/base-system/glibc/localedata/locales/fo_FO`
- **Purpose/integration:** Faroese locale for Faroe Islands.
- **Key config:** Localized `LC_TIME` and `LC_MESSAGES`; many other categories copied from `da_DK`.
- **Deps/risks/study:** Explicitly partial locale by design; depends heavily on Danish defaults.

### `sources/base-system/glibc/localedata/locales/fr_BE`
- **Purpose/integration:** French locale for Belgium.
- **Key config:** Euro monetary, comma decimal with dot grouping, French yes/no.
- **Deps/risks/study:** `LC_CTYPE` from `fr_FR`, collation from `iso14651_t1`; representative regional French variant.

### `sources/base-system/glibc/localedata/locales/fr_BE@euro`
- **Purpose/integration:** Euro wrapper for Belgian French.
- **Key config:** Nearly full copy-through from `fr_BE`.
- **Deps/risks/study:** Alias-style locale; no unique runtime behavior expected.

### `sources/base-system/glibc/localedata/locales/fr_CA`
- **Purpose/integration:** Canadian French locale.
- **Key config:** Collation copies `en_CA` with `DIACRIT_BACKWARD`; date format `YYYY-MM-DD`; CAD monetary with narrow no-break grouping.
- **Deps/risks/study:** Hybrid linguistic/regional dependency chain (`fr_FR` + `en_CA`).

### `sources/base-system/glibc/localedata/locales/fr_CH`
- **Purpose/integration:** Swiss French locale.
- **Key config:** Monetary/numeric copied from `de_CH`; French language/time strings.
- **Deps/risks/study:** Deliberate multilingual Swiss blend; verify separators and currency placement against Swiss federal norms.

### `sources/base-system/glibc/localedata/locales/fr_FR`
- **Purpose/integration:** Core French (France) locale, upstream for multiple `fr_*`.
- **Key config:** Euro, comma decimal with narrow no-break grouping, French abbreviated day/month forms with punctuation.
- **Deps/risks/study:** Critical base dependency; transliteration policy explicitly drops accents when needed.

### `sources/base-system/glibc/localedata/locales/fr_FR@euro`
- **Purpose/integration:** Euro wrapper for French France.
- **Key config:** Copies all functional categories from `fr_FR`.
- **Deps/risks/study:** Redundant legacy variant; behavior follows base locale.

### `sources/base-system/glibc/localedata/locales/fr_LU`
- **Purpose/integration:** French locale for Luxembourg.
- **Key config:** Euro monetary, French names, `d_fmt` as `dd.mm.YYYY`.
- **Deps/risks/study:** Mostly standalone with French lexical data and i18n structural defaults.

### `sources/base-system/glibc/localedata/locales/fr_LU@euro`
- **Purpose/integration:** Euro wrapper for Luxembourg French.
- **Key config:** All major categories copied from `fr_LU`.
- **Deps/risks/study:** Alias behavior; low complexity.

### `sources/base-system/glibc/localedata/locales/fur_IT`
- **Purpose/integration:** Friulian locale for Italy.
- **Key config:** Custom collation rule for `ç`; Friulian month/day names; yes/no localized.
- **Deps/risks/study:** Heavy dependency on `it_IT` for many structural categories; language identity concentrated in `LC_TIME/MESSAGES/ADDRESS`.

### `sources/base-system/glibc/localedata/locales/fy_DE`
- **Purpose/integration:** Western Frisian locale for Germany (recently dated 2024).
- **Key config:** Frisian time/address strings with German regional dependencies.
- **Deps/risks/study:** Copies many categories from `de_DE`; `LC_CTYPE` from `en_DK` is unusual and worth validating.

### `sources/base-system/glibc/localedata/locales/fy_NL`
- **Purpose/integration:** Western Frisian locale for Netherlands.
- **Key config:** Frisian weekday/month names; copies Dutch numeric/monetary/messages/etc.
- **Deps/risks/study:** Strong `nl_NL` inheritance; language-specific behavior concentrated in `LC_TIME` and address names.

### `sources/base-system/glibc/localedata/locales/ga_IE`
- **Purpose/integration:** Irish (Gaeilge) locale for Ireland.
- **Key config:** Irish day/month names, euro monetary, Irish yes/no (`tá/níl`).
- **Deps/risks/study:** `i18n` ctype + translit; high reuse as base for `ga_IE@euro`.

### `sources/base-system/glibc/localedata/locales/ga_IE@euro`
- **Purpose/integration:** Euro wrapper for Irish locale.
- **Key config:** All categories copied from `ga_IE` plus standard collation include.
- **Deps/risks/study:** Alias behavior; no independent regional logic.

### `sources/base-system/glibc/localedata/locales/gbm_IN`
- **Purpose/integration:** Garhwali locale for India.
- **Key config:** Most core behavior from `hi_IN`; Garhwali day/month/name text overrides.
- **Deps/risks/study:** `lang_ab` left empty in address and permissive `yesexpr/noexpr` regexes (`.*`), both worth review.

### `sources/base-system/glibc/localedata/locales/gd_GB`
- **Purpose/integration:** Scottish Gaelic locale for UK.
- **Key config:** Distinct Gaelic `LC_TIME` with `alt_mon`; yes/no (`tha/chan eil`).
- **Deps/risks/study:** Numeric/monetary/paper/etc copied from `en_GB`; language focus primarily time/messages/address.

### `sources/base-system/glibc/localedata/locales/gez_ER`
- **Purpose/integration:** Ge’ez locale for Eritrea.
- **Key config:** Many categories copied from `ti_ER`; Ge’ez-specific address/time strings in Ethiopic script.
- **Deps/risks/study:** In-file note says uncommenting `lang_lib` broke compilation historically; indicates parser/compat sensitivity.

### `sources/base-system/glibc/localedata/locales/gez_ER@abegede`
- **Purpose/integration:** Ge’ez Eritrea variant with Abegede collation.
- **Key config:** Massive explicit Ethiopic collation reorder list layered over `ti_ER`, then most other categories copied from `gez_ER`.
- **Deps/risks/study:** Extremely high-maintenance collation block; any symbol/order error can break sorting correctness.

### `sources/base-system/glibc/localedata/locales/gez_ET`
- **Purpose/integration:** Ge’ez locale for Ethiopia.
- **Key config:** Collation from `am_ET`, ctype/time infra from `ti_ET`, Ge’ez language/address overrides.
- **Deps/risks/study:** Composite locale across Amharic/Tigrinya bases; verify cross-locale assumptions for script handling.

### `sources/base-system/glibc/localedata/locales/gez_ET@abegede`
- **Purpose/integration:** Ge’ez Ethiopia variant with Abegede collation.
- **Key config:** Collation copied from `gez_ER@abegede`; other categories copied from `gez_ET`.
- **Deps/risks/study:** Centralizes Abegede logic in Eritrea variant; coupling means ET behavior depends on ER collation maintenance.

