# Research: sources/base-system/glibc/localedata/locales/kab_DZ

Source group: `group-002389-2e15b39cc0a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/localedata/locales/ja_JP`

- **Purpose:** Full Japanese locale for glibc, covering character classes, collation, messages, money/number/date formatting, and metadata.
- **Important symbols/configuration:** Extends `LC_CTYPE` from `i18n` with `jspace`, `jdigit`, `jhira`, `jkata`, `jkanji`, plus `tojhira`/`tojkata` conversion maps; `LC_TIME` includes Japanese eras (Reiwa/Heisei/Showa/Taisho/Meiji/AD/BC) and `alt_digits` Kanji numerals.
- **Dependencies:** `copy "i18n"` in multiple categories; transliteration includes `translit_combining` and `translit_cjk_variants`.
- **Integration role:** Primary locale data for `ja_JP` in libc APIs (`strftime`, `strcoll`, regex yes/no parsing, numeric/monetary formatting).
- **Risks:** Very large hand-maintained collation/kanji tables are error-prone; era table must be updated if a new era starts; broad `yesexpr`/`noexpr` may match unintended inputs.
- **Study notes:** Validate with `localedef` + `strcoll/strxfrm` tests (Hiragana/Katakana/Kanji ordering), and `strftime` tests for `%EC%Ey` (`元年` handling).

## `sources/base-system/glibc/localedata/locales/ka_GE`

- **Purpose:** Georgian locale for Georgia with localized address/time/messages and Georgian monetary/numeric settings.
- **Important symbols/configuration:** `LC_MONETARY` uses `GEL` and `₾`; decimal comma + thousands dot; Georgian day/month names; `first_weekday 2` (Monday).
- **Dependencies:** `LC_COLLATE` copies `iso14651_t1`; `LC_CTYPE` and `LC_NAME` copy `en_DK`; measurement/paper copy `i18n`.
- **Integration role:** Supplies `ka_GE` defaults for formatting and parsing in libc-aware tools.
- **Risks:** `LC_NAME` marked `FIXME` and inherited from `en_DK`; `LC_CTYPE` inheritance may not be ideal for Georgian-specific behavior; some fields/comments indicate unresolved data choices.
- **Study notes:** Review whether `en_DK` inheritance is still intentional, and test Georgian case/character classification plus name/address formatting outputs.

## `sources/base-system/glibc/localedata/locales/kab_DZ`

- **Purpose:** Kabyle (Algeria) locale with custom Latin-Amazigh collation and localized time/messages/formatting.
- **Important symbols/configuration:** Custom `LC_COLLATE` reorders letters with diacritics (`ɛ, č, ḍ, ğ, ḥ, ɣ, ṛ, ṣ, ṭ, ẓ`) on top of `iso14651_t1`; localized month/day names in Latin script.
- **Dependencies:** `LC_CTYPE` copies `i18n` + `translit_combining`; `LC_TELEPHONE` copies `ar_DZ`; paper/measurement copy `i18n`.
- **Integration role:** Defines `kab_DZ` sorting and formatting behavior for Kabyle user environments.
- **Risks:** Comments acknowledge incomplete/uncertain alphabet details and missing CLDR collation rules; custom collation may diverge from user expectations; empty thousands separators may affect readability.
- **Study notes:** Regression-test sort order around custom letters and case pairs; compare current order with any newer CLDR/linguistic guidance.

## `sources/base-system/glibc/localedata/locales/kk_KZ`

- **Purpose:** Kazakh locale for Kazakhstan with Cyrillic-tailored collation and localized numeric/monetary/time/message rules.
- **Important symbols/configuration:** Collation extends `iso14651_t1` to place `ё` after `е`, `ү` after `ұ`, and `і` in Kazakh-specific sequence; currency `₸` / `KZT`; decimal comma and thousands separator is narrow no-break space (`U+202F`).
- **Dependencies:** `LC_CTYPE` copies `i18n` + `translit_combining`; several categories copy `i18n`.
- **Integration role:** Canonical libc locale behavior for `kk_KZ` in sorting, date/time, and financial formatting.
- **Risks:** Unicode thin-space thousands separator can break legacy parsers/UI; empty AM/PM strings may affect 12-hour format consumers; yes/no regex should be reviewed for accidental extra characters.
- **Study notes:** Verify collation with Kazakh alphabet index expectations (`... Ы І Ь ...`) and test parsing/rendering in apps that normalize whitespace.

## `sources/base-system/glibc/localedata/locales/kl_GL`

- **Purpose:** Greenlandic locale that localizes mainly time/messages while inheriting most behavior from Danish locale.
- **Important symbols/configuration:** `LC_TIME` provides Greenlandic weekday/month names plus `alt_mon`; `LC_MESSAGES` uses `aap`/`naagga`; telephone prefix `299`.
- **Dependencies:** `LC_CTYPE`, `LC_COLLATE`, `LC_MONETARY`, `LC_NUMERIC` all copy `da_DK`; paper/measurement copy `i18n`.
- **Integration role:** Lightweight `kl_GL` profile layered on Danish defaults, enabling Greenlandic calendar/message output with minimal divergence.
- **Risks:** Heavy `da_DK` inheritance may not reflect modern Greenlandic conventions outside time/messages; source metadata is old, so stale defaults are possible.
- **Study notes:** Check where `alt_mon` is used by libc format modifiers and validate whether Danish-derived collation/monetary rules are still acceptable for current use.

