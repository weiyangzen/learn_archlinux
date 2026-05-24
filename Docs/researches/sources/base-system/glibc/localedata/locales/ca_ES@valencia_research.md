# Research: sources/base-system/glibc/localedata/locales/ca_ES@valencia

Source group: `group-002385-afd822064119`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/localedata/locales/br_FR@euro`
- **Purpose:** Euro variant wrapper for Breton in France.
- **Key config/symbols:** Only `LC_IDENTIFICATION` is local; all functional categories `copy "br_FR"`.
- **Dependencies:** Hard dependency on `br_FR`.
- **Integration role:** Alias-like locale name for app/user selection.
- **Risks:** If `br_FR` changes or is missing, this locale inherits failures.
- **Study notes:** Treat as indirection layer, not an independent data source.

### `sources/base-system/glibc/localedata/locales/brx_IN`
- **Purpose:** Bodo locale for India with custom time/messages/address.
- **Key config/symbols:** `LC_TIME` fully localized (Devanagari names, formats); `yesexpr/noexpr`; `country_num 356`, `lang_term/lib brx`.
- **Dependencies:** Reuses `hi_IN` for `LC_CTYPE`, `LC_COLLATE`, monetary/numeric, paper/telephone/measurement.
- **Integration role:** Mixes Hindi base behavior with Bodo-facing UX text/time.
- **Risks:** Mixed spellings in month data; inherits Hindi collation/ctype assumptions.
- **Study notes:** Validate script correctness and regex behavior for yes/no parsing.

### `sources/base-system/glibc/localedata/locales/bs_BA`
- **Purpose:** Bosnian locale for Bosnia and Herzegovina.
- **Key config/symbols:** Custom `LC_MONETARY` (`BAM`, `KM`, narrow no-break space thousands sep), custom `LC_TIME`.
- **Dependencies:** `LC_COLLATE` from `hr_HR`; `LC_CTYPE`/`LC_NAME` from `en_DK`; `LC_PAPER`/`LC_MEASUREMENT` from `i18n`.
- **Integration role:** Hybrid locale: Croatian collation + Bosnian time/messages + local currency/address.
- **Risks:** Multiple `FIXME` markers (`LC_NAME`, `LC_ADDRESS`, `LC_TELEPHONE`); empty numeric grouping (`-1`).
- **Study notes:** Good candidate for modernization against CLDR and Bosnia-specific conventions.

### `sources/base-system/glibc/localedata/locales/byn_ER`
- **Purpose:** Blin locale for Eritrea.
- **Key config/symbols:** Custom `LC_ADDRESS` and large Ethiopic `LC_TIME`; most other categories copied.
- **Dependencies:** Heavy reuse of `ti_ER` across collation/ctype/measurement/monetary/numeric/paper/telephone/messages/name.
- **Integration role:** Thin Blin layer on Tigrinya-Eritrea base with localized address/time.
- **Risks:** Script-heavy time strings are easy to regress; many inherited behaviors may not be Blin-specific.
- **Study notes:** Verify date/time rendering and week settings (`first_weekday 2`) in real outputs.

### `sources/base-system/glibc/localedata/locales/ca_AD`
- **Purpose:** Catalan locale for Andorra.
- **Key config/symbols:** Mostly `copy "ca_ES"`; custom `LC_TELEPHONE` (`376`) and `LC_ADDRESS` (`AND`, `country_num 020`).
- **Dependencies:** `ca_ES`.
- **Integration role:** Regional override for country metadata/telephone.
- **Risks:** High coupling to `ca_ES` semantics.
- **Study notes:** Compare with `ca_FR`/`ca_IT` for pattern consistency.

### `sources/base-system/glibc/localedata/locales/ca_ES`
- **Purpose:** Primary Catalan locale for Spain.
- **Key config/symbols:** Own `LC_TIME` with `ab_alt_mon/alt_mon`; Euro monetary; transliteration in `LC_CTYPE`; yes/no expressions.
- **Dependencies:** `LC_COLLATE` copies `es_ES`; `LC_PAPER`/`LC_MEASUREMENT` from `i18n`.
- **Integration role:** Base locale for multiple Catalan regional variants.
- **Risks:** Collation delegated to Spanish may diverge from Catalan-specific expectations.
- **Study notes:** Important upstream for `ca_*` wrappers; test month grammar forms in `%b/%B`.

### `sources/base-system/glibc/localedata/locales/ca_ES@euro`
- **Purpose:** Euro-tagged Catalan Spain alias.
- **Key config/symbols:** All operational categories copy `ca_ES`.
- **Dependencies:** `ca_ES`.
- **Integration role:** Compatibility locale name.
- **Risks:** None beyond base dependency.
- **Study notes:** Functionally redundant with modern `ca_ES` euro monetary setup.

### `sources/base-system/glibc/localedata/locales/ca_ES@valencia`
- **Purpose:** Valencian-tagged Catalan variant (mostly for translation/social preference).
- **Key config/symbols:** Entirely copies `ca_ES` categories after custom identification.
- **Dependencies:** `ca_ES`.
- **Integration role:** Naming/identity locale rather than behavior fork.
- **Risks:** No linguistic divergence despite distinct locale name.
- **Study notes:** Keep if downstream apps depend on locale tag for UI language selection.

### `sources/base-system/glibc/localedata/locales/ca_FR`
- **Purpose:** Catalan locale for France.
- **Key config/symbols:** Linguistic categories from `ca_ES`; paper/telephone/measurement from `fr_FR`; custom France address fields.
- **Dependencies:** `ca_ES`, `fr_FR`.
- **Integration role:** Cross-country hybrid (Catalan language + French territorial conventions).
- **Risks:** Cross-source mismatch potential (formatting consistency across copied categories).
- **Study notes:** Review `country_isbn "979-10"` correctness against glibc conventions.

### `sources/base-system/glibc/localedata/locales/ca_IT`
- **Purpose:** Catalan locale for Italy (L’Alguer context).
- **Key config/symbols:** Language categories from `ca_ES`; paper/telephone/measurement from `it_IT`; custom Italian address metadata.
- **Dependencies:** `ca_ES`, `it_IT`.
- **Integration role:** Regionalized Catalan variant for Italy.
- **Risks:** Mixed-source behavior may diverge in subtle locale APIs.
- **Study notes:** Check `country_isbn` formatting string validity.

### `sources/base-system/glibc/localedata/locales/ce_RU`
- **Purpose:** Chechen locale for Russia.
- **Key config/symbols:** Custom `LC_TIME` (Chechen weekdays, Russian month names), RUB monetary, yes/no regex with Cyrillic chars.
- **Dependencies:** `LC_NUMERIC` from `ru_RU`; `LC_COLLATE` from `iso14651_t1`; `LC_PAPER/MEASUREMENT` from `i18n`.
- **Integration role:** Chechen UI text on largely Russian numeric ecosystem.
- **Risks:** `country_name` appears truncated (`"Росси"`); date format `%Y.%d.%m` is unusual.
- **Study notes:** Validate language correctness and locale QA around date order.

### `sources/base-system/glibc/localedata/locales/chr_US`
- **Purpose:** Cherokee locale for United States.
- **Key config/symbols:** Custom Cherokee `LC_TIME`, `LC_MESSAGES`, and address language names.
- **Dependencies:** Most categories copy `en_US`.
- **Integration role:** Native-language overlays on US formatting baseline.
- **Risks:** `LC_NAME` marked `FIXME`; `abmon` lines include dual tokens per entry format that needs parser validation.
- **Study notes:** High-value file for script rendering and regex matching tests.

### `sources/base-system/glibc/localedata/locales/ckb_IQ`
- **Purpose:** Central Kurdish (Sorani, Arabic script) locale for Iraq.
- **Key config/symbols:** Custom collation reorder rules over `iso14651_t1`; RTL-sensitive `LC_TIME` (`cal_direction 3`); IQD monetary with 3 fraction digits.
- **Dependencies:** `LC_CTYPE` from `i18n`; paper/measurement from `ar_IQ`.
- **Integration role:** Fully localized Sorani behavior with tailored alphabet ordering.
- **Risks:** Complex collation reorder points are fragile; RTL and week/workday settings can break consumers.
- **Study notes:** Prioritize collation tests and bidirectional date/time UI checks.

### `sources/base-system/glibc/localedata/locales/cmn_TW`
- **Purpose:** Mandarin Chinese locale for Taiwan (ROC context).
- **Key config/symbols:** `LC_COLLATE` uses `cns11643_stroke`; `LC_TIME` includes ROC era definitions; custom `hanzi` class in `LC_CTYPE`.
- **Dependencies:** `LC_CTYPE` starts from `i18n`; standalone definitions elsewhere.
- **Integration role:** Full-featured Traditional Chinese locale with era-aware formatting.
- **Risks:** Numeric grouping set to `4` (nonstandard for many apps); era parsing compatibility varies.
- **Study notes:** Test era `%EC%Ey` formatting and stroke collation expectations.

### `sources/base-system/glibc/localedata/locales/crh_RU`
- **Purpose:** Crimean Tatar locale for Russia (Cyrillic-oriented).
- **Key config/symbols:** Extensive custom digraph collation (`гъ/къ/дж/нъ`); localized messages/time/address.
- **Dependencies:** `LC_CTYPE`, monetary, numeric, telephone, name from `ru_RU`; collation base `iso14651_t1`.
- **Integration role:** Adds language-specific sort order while inheriting Russian infrastructure.
- **Risks:** Digraph collation complexity; potential language/script policy drift.
- **Study notes:** Compare with `crh_UA` to understand script-dependent behavior splits.

### `sources/base-system/glibc/localedata/locales/crh_UA`
- **Purpose:** Crimean Tatar locale for Ukraine (Latin script).
- **Key config/symbols:** Custom Latin collation for `ç ğ ı i ñ ö ş ü`; UAH monetary; localized weekdays/months.
- **Dependencies:** `LC_CTYPE` from `tr_TR`; paper/measurement from `i18n`.
- **Integration role:** Script-specific counterpart to `crh_RU`.
- **Risks:** Manual collation definitions can conflict with Unicode expectations if incomplete.
- **Study notes:** Validate case behavior for dotted/dotless I and digraph ordering.

### `sources/base-system/glibc/localedata/locales/cs_CZ`
- **Purpose:** Primary Czech locale with rich historical collation notes.
- **Key config/symbols:** Custom CLDR-aligned collation including `ch` digraph and caron letters; digits explicitly sorted after letters.
- **Dependencies:** `iso14651_t1`, `i18n`; transliteration combining support.
- **Integration role:** Canonical source for Czech, and basis for `cs_CZ@-ch` generation workflow.
- **Risks:** Very complex legacy rationale; subtle sorting behavior easy to regress.
- **Study notes:** Critical reference file; verify `ch` handling and digit-order policy in tests.

### `sources/base-system/glibc/localedata/locales/csb_PL`
- **Purpose:** Kashubian locale for Poland.
- **Key config/symbols:** Custom alphabet collation (e.g., `ą ã é ë ł ń ò ó ô ù ż`); localized time and messages.
- **Dependencies:** Many categories copy `pl_PL`; collation starts from `iso14651_t1`.
- **Integration role:** Kashubian linguistic layer over Polish regional defaults.
- **Risks:** No CLDR collation source noted; custom rules may age.
- **Study notes:** Check orthography accuracy and compare with current Kashubian standards.

### `sources/base-system/glibc/localedata/locales/cv_RU`
- **Purpose:** Chuvash locale for Russia.
- **Key config/symbols:** Custom Chuvash letter ordering (`Ӑ Ӗ Ҫ Ӳ`); localized day/month names; Chuvash yes/no regex.
- **Dependencies:** Most non-linguistic categories copy `ru_RU`; collation from `iso14651_t1` plus reorder.
- **Integration role:** Chuvash presentation with Russian baseline formats.
- **Risks:** Address section lacks explicit `country_name`; inherited categories may mask language-specific needs.
- **Study notes:** Focus collation correctness and string normalization behavior.

### `sources/base-system/glibc/localedata/locales/cy_GB`
- **Purpose:** Welsh locale for Great Britain.
- **Key config/symbols:** Rich digraph collation (`ch, dd, ff, ng, ll, ph, rh, th`); Welsh time/messages.
- **Dependencies:** `LC_CTYPE` from `i18n`; many territorial categories from `en_GB`.
- **Integration role:** Welsh linguistic behavior on UK regional infrastructure.
- **Risks:** `LC_ADDRESS postal_fmt` contains suspicious token `5e`; `LC_NAME` marked `FIXME`.
- **Study notes:** Validate collation digraph ordering and address format syntax.

### `sources/base-system/glibc/localedata/locales/da_DK`
- **Purpose:** Danish locale for Denmark.
- **Key config/symbols:** Advanced CLDR-aligned collation (`Æ Ø Å`, `aa` equivalence); transliteration maps umlauts/Scandinavian letters.
- **Dependencies:** `iso14651_t1`, `i18n`.
- **Integration role:** Core Danish locale with strong sorting/transliteration behavior.
- **Risks:** Collation complexity and compatibility mappings can impact search/sort determinism.
- **Study notes:** Important for testing equivalence (`å` vs `aa`) and phonebook-style sorting.

### `sources/base-system/glibc/localedata/locales/de_AT`
- **Purpose:** Austrian German locale.
- **Key config/symbols:** Austrian month forms (`Jänner`); Euro monetary; custom telephone prefix `43`.
- **Dependencies:** `LC_CTYPE`, messages, numeric, name from `de_DE`; collation from `iso14651_t1`.
- **Integration role:** Country-specific German variant with Austrian lexical time terms.
- **Risks:** Mix of copied and overridden categories may drift from modern Austrian standards.
- **Study notes:** Compare with `de_DE` and `de_IT` for month/date harmonization.

### `sources/base-system/glibc/localedata/locales/de_AT@euro`
- **Purpose:** Euro-tagged alias of Austrian German.
- **Key config/symbols:** Almost all categories copy `de_AT`; collate copied directly from `iso14651_t1`.
- **Dependencies:** `de_AT`.
- **Integration role:** Compatibility locale name.
- **Risks:** Redundant maintenance surface.
- **Study notes:** Treat as pass-through.

### `sources/base-system/glibc/localedata/locales/de_BE`
- **Purpose:** German locale for Belgium.
- **Key config/symbols:** Custom BE monetary with EUR and sign position `4`; explicit `LC_TIME` copy-like German values.
- **Dependencies:** `de_DE` for ctype/messages/numeric; `fr_BE` for paper/telephone/measurement.
- **Integration role:** German language + Belgian territorial conventions.
- **Risks:** Hybrid source mix; potential inconsistency across categories.
- **Study notes:** Validate formatting against actual Belgian German usage.

### `sources/base-system/glibc/localedata/locales/de_BE@euro`
- **Purpose:** Euro wrapper for `de_BE`.
- **Key config/symbols:** All functional categories copy `de_BE` (collate from `iso14651_t1`).
- **Dependencies:** `de_BE`.
- **Integration role:** Alias.
- **Risks:** None beyond base.
- **Study notes:** Minimal standalone logic.

### `sources/base-system/glibc/localedata/locales/de_CH`
- **Purpose:** Swiss High German locale.
- **Key config/symbols:** CHF monetary; apostrophe thousands separator (`’`) in numeric/monetary; Swiss date format `%d.%m.%Y`.
- **Dependencies:** `de_DE` ctype/messages/name; `iso14651_t1` collation.
- **Integration role:** Swiss regional standard for German.
- **Risks:** Typography-specific separator may break systems expecting ASCII `'`.
- **Study notes:** Check number parsing and CSV interoperability with `’`.

### `sources/base-system/glibc/localedata/locales/de_DE`
- **Purpose:** Core German (Germany) locale.
- **Key config/symbols:** Extensive transliteration (`ä->ae`, `ö->oe`, `ü->ue`, quotes handling); EUR monetary; canonical German date/time.
- **Dependencies:** `i18n`, `iso14651_t1`.
- **Integration role:** Base for many `de_*` locales.
- **Risks:** Quote transliteration comments indicate known odd behavior for U201C/U201D family.
- **Study notes:** High-priority anchor file for German-derived locale behavior.

### `sources/base-system/glibc/localedata/locales/de_DE@euro`
- **Purpose:** Euro-tagged alias for Germany German.
- **Key config/symbols:** Copies all categories from `de_DE` except explicit collate copy.
- **Dependencies:** `de_DE`.
- **Integration role:** Backward-compatible locale naming.
- **Risks:** Duplication only.
- **Study notes:** No independent semantics.

### `sources/base-system/glibc/localedata/locales/de_IT`
- **Purpose:** German locale for Italy (South Tyrol context).
- **Key config/symbols:** German language/time (`Jänner`) + Italian monetary/paper/telephone/measurement.
- **Dependencies:** `de_DE` and `it_IT`.
- **Integration role:** Cross-lingual regional locale.
- **Risks:** Metadata inconsistency (`Date: 2016-03-12` comment vs `date "2000-06-28"` field).
- **Study notes:** Verify mixed-country conventions (currency formatting from `it_IT`).

### `sources/base-system/glibc/localedata/locales/de_LI`
- **Purpose:** German locale for Liechtenstein.
- **Key config/symbols:** Mostly `de_CH` copy; custom telephone (`423`) and custom address.
- **Dependencies:** `de_CH`.
- **Integration role:** Minor country override on Swiss German base.
- **Risks:** `postal_fmt` includes `%%z` (literal `%z`), likely intentional/possibly typo; no `LC_MEASUREMENT` category declaration in `LC_IDENTIFICATION`.
- **Study notes:** Recheck format-string correctness in `LC_ADDRESS`.

### `sources/base-system/glibc/localedata/locales/de_LU`
- **Purpose:** German locale for Luxembourg.
- **Key config/symbols:** EUR monetary with sign position `4`; explicit German `LC_TIME`; phone prefix `352`.
- **Dependencies:** `de_DE` base; `iso14651_t1` collation; `i18n` paper/measurement.
- **Integration role:** Luxembourg regional German.
- **Risks:** Could diverge from local multilingual realities (Luxembourgish/French).
- **Study notes:** Compare with `de_LU@euro` for inheritance asymmetries.

### `sources/base-system/glibc/localedata/locales/de_LU@euro`
- **Purpose:** Euro-tagged variant for Luxembourg German.
- **Key config/symbols:** Mostly copies `de_LU`; but `LC_MESSAGES` and `LC_NUMERIC` copy `de_DE`.
- **Dependencies:** `de_LU`, `de_DE`.
- **Integration role:** Compatibility locale with mixed inheritance.
- **Risks:** Mixed source (`de_LU` + `de_DE`) may create subtle divergence.
- **Study notes:** Validate runtime differences vs plain `de_LU`.

### `sources/base-system/glibc/localedata/locales/doi_IN`
- **Purpose:** Dogri locale for India.
- **Key config/symbols:** Custom `LC_TIME`, `LC_MESSAGES`, `LC_ADDRESS`; uses Devanagari month/day naming.
- **Dependencies:** `hi_IN` for ctype, monetary/numeric, paper, telephone, measurement; collation `iso14651_t1`.
- **Integration role:** Dogri text layer over Hindi structural defaults.
- **Risks:** `abmon/mon` lines include merged month tokens in single entries (`"मेई";"जून"`), likely format issue.
- **Study notes:** Validate month count/tokenization and yes/no regex script coverage.

### `sources/base-system/glibc/localedata/locales/dsb_DE`
- **Purpose:** Lower Sorbian locale for Germany.
- **Key config/symbols:** Complex custom collation (`č ć ě ch ł ń ó ŕ š ś ž ź` and `dź` digraph); localized time/messages/name.
- **Dependencies:** `iso14651_t1`; monetary/numeric from `de_DE`.
- **Integration role:** Distinct Slavic sorting and lexical forms within German territory.
- **Risks:** `date` field empty in identification; collation has many manual symbols that are regression-prone.
- **Study notes:** Compare with Upper Sorbian locale and CLDR for ongoing correctness.

### `sources/base-system/glibc/localedata/locales/dv_MV`
- **Purpose:** Dhivehi locale for Maldives (RTL script context).
- **Key config/symbols:** Custom monetary `MVR`; Dhivehi day/month names; `cal_direction 3`; `first_weekday 6`.
- **Dependencies:** `LC_COLLATE` from `en_DK`; paper/measurement from `i18n`.
- **Integration role:** Script-localized interface while inheriting generic collation.
- **Risks:** Address `postal_fmt` has `%%z`; comments note approximations and possible TODO quality.
- **Study notes:** Test RTL rendering and AM/PM tokens (`މކ/މފ`) in consumers.

### `sources/base-system/glibc/localedata/locales/dz_BT`
- **Purpose:** Dzongkha locale for Bhutan with very detailed Tibetan collation tailoring.
- **Key config/symbols:** Massive `LC_COLLATE` customizations based on CLDR/bugfix references; custom Dzongkha time strings; BTN monetary with 3 decimals.
- **Dependencies:** Starts from `iso14651_t1` and heavily extends; `LC_CTYPE` from `i18n`.
- **Integration role:** Specialized locale implementing Tibetan-script ordering rules absent in generic bases.
- **Risks:** Extremely high complexity; syntax/ordering regressions likely; inline TODO notes indicate incomplete validation.
- **Study notes:** Needs dedicated test corpus for collation correctness and parser stability.

### `sources/base-system/glibc/localedata/locales/el_CY`
- **Purpose:** Greek locale for Cyprus.
- **Key config/symbols:** Greek language forms for time/address; numeric with comma decimal and grouping `-1`.
- **Dependencies:** Most categories copy `el_GR`; telephone prefix `357`.
- **Integration role:** Cyprus country overlay on Greek base.
- **Risks:** `grouping -1` means no grouping; may surprise applications expecting grouped thousands.
- **Study notes:** Compare with `el_GR` to isolate Cyprus-specific overrides.

### `sources/base-system/glibc/localedata/locales/el_GR`
- **Purpose:** Core Greek locale for Greece.
- **Key config/symbols:** Greek month/day in nominative and genitive forms; 24h default (`%T`) with AM/PM retained; Euro monetary.
- **Dependencies:** `i18n`, `iso14651_t1`.
- **Integration role:** Base for Greek variants (`el_CY`, `el_GR@euro`).
- **Risks:** `grouping -1` and dual 24h/12h artifacts may be inconsistent across software.
- **Study notes:** Validate month case usage (`alt_mon` vs `mon`) in formatted dates.

### `sources/base-system/glibc/localedata/locales/el_GR@euro`
- **Purpose:** Euro-tagged Greek Greece alias.
- **Key config/symbols:** Copies all categories from `el_GR` (collation from `iso14651_t1`).
- **Dependencies:** `el_GR`.
- **Integration role:** Compatibility naming.
- **Risks:** Redundant maintenance only.
- **Study notes:** No independent behavior.

### `sources/base-system/glibc/localedata/locales/en_AG`
- **Purpose:** English locale for Antigua and Barbuda.
- **Key config/symbols:** XCD monetary; mostly UK-style time with local phone/address metadata.
- **Dependencies:** Extensive copy from `en_GB`.
- **Integration role:** Country-specific English profile for Caribbean state.
- **Risks:** `postal_fmt` includes `%%z`; potential formatting typo.
- **Study notes:** Validate North American Numbering Plan assumptions (`int_prefix 1`, `int_select 011`).

### `sources/base-system/glibc/localedata/locales/en_AU`
- **Purpose:** English locale for Australia.
- **Key config/symbols:** AUD monetary; day-first dates; 24h time default with AM/PM also defined.
- **Dependencies:** `en_GB` ctype; `iso14651_t1` collation; messages from `en_US`.
- **Integration role:** Standard Australian English locale.
- **Risks:** Mixed `en_GB` + `en_US` sources can create subtle message behavior differences.
- **Study notes:** Check week settings (`first_weekday 2`) and telecom prefix (`61`).

### `sources/base-system/glibc/localedata/locales/en_BW`
- **Purpose:** English locale for Botswana.
- **Key config/symbols:** BWP monetary; inherits most behavior from `en_ZA`; local phone/address metadata.
- **Dependencies:** `en_ZA`, `i18n`.
- **Integration role:** Botswana-specific wrapper around South African English conventions.
- **Risks:** Strong dependency on `en_ZA` assumptions (date/time/messages).
- **Study notes:** Verify whether Botswana standards diverge from imported South African defaults.

### `sources/base-system/glibc/localedata/locales/en_CA`
- **Purpose:** English locale for Canada.
- **Key config/symbols:** Custom collation tweak (`reorder-after <RES-1> <CAP>`), CAD monetary, ISO-like `d_fmt "%Y-%m-%d"`, bilingual yes/no acceptance.
- **Dependencies:** CTYPE from `en_GB`; paper from `en_US`; collation base `iso14651_t1`.
- **Integration role:** Canadian English with explicit bilingual interaction policy in `LC_MESSAGES`.
- **Risks:** Comment says “Engish” typo; bilingual acceptance only in regex while `yesstr/nostr` remain English.
- **Study notes:** Key file for policy decisions (bilingual parsing vs display language).

