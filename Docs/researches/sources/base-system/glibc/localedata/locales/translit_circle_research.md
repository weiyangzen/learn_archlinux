# Research: sources/base-system/glibc/localedata/locales/translit_circle

Source group: `group-002393-d4ba917e2fca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/localedata/locales/tok`

**Purpose**
Defines a full glibc locale for Toki Pona (`tok`) with custom time/day/month strings, yes/no messages, numeric/monetary rules, and identification metadata.

**Important symbols/configuration**
- `LC_IDENTIFICATION`: marks `revision 1.0`, `date 2022-01-28`.
- `LC_CTYPE`: `copy "i18n"` (inherits generic Unicode character classes).
- `LC_COLLATE`: `copy "iso14651_t1"` (default international collation template).
- `LC_TIME`: fully localized weekday/month names, AM/PM strings, and custom date formats like `#%Y)#%m)#%d`.
- `LC_MONETARY`: uses `int_curr_symbol "XDR "` and `currency_symbol "¤"` (generic/non-country-specific monetary symbols).
- `LC_MESSAGES`: `yesexpr/noexpr` plus `yesstr "wile"` / `nostr "ala"`.

**Dependencies**
- Locale inheritance from `i18n` and `iso14651_t1`.

**Integration role**
Provides Toki Pona behavior for libc locale-aware functions (`strftime`, collation, numeric parsing/formatting, yes/no parsing, etc.) when `tok` is selected.

**Risks**
- Generic currency config (`XDR`, `¤`) may be unsuitable for real monetary UIs.
- Narrow yes/no regexes could reject common localized input variants.
- Custom date separators (`#`, `)`) are unusual and may surprise downstream parsers expecting common formats.

**Study notes**
- This locale is mostly template-driven with targeted customizations in `LC_TIME`, `LC_MESSAGES`, and formatting sections.
- Good example of a small language locale built by composition (`copy`) plus minimal overrides.

---

## `sources/base-system/glibc/localedata/locales/tpi_PG`

**Purpose**
Tok Pisin locale for Papua New Guinea (`tpi_PG`) with localized time strings, currency, address/telephone metadata, and message expressions.

**Important symbols/configuration**
- `LC_IDENTIFICATION`: `revision 0.1`, `date 2017-03-21`.
- `LC_CTYPE`: `copy "i18n"` + `include "translit_combining"`.
- `LC_COLLATE`: `copy "iso14651_t1"`.
- `LC_TIME`: Tok Pisin month/day names; `d_fmt "%d//%m//%Y"` (escaped slash syntax in locale source).
- `LC_MONETARY`: PNG Kina (`int_curr_symbol "PGK "`, `currency_symbol "K"`), decimal `.`, thousands `,`.
- `LC_MEASUREMENT`: `measurement 1` (metric).
- `LC_NAME`: `copy "en_US"`.
- `LC_ADDRESS`/`LC_TELEPHONE`: country and dialing metadata (`PG`, `598`, `int_prefix "675"`).

**Dependencies**
- `i18n`, `iso14651_t1`, `translit_combining`, `en_US`.

**Integration role**
Acts as a regional language locale for Tok Pisin users in PNG while reusing core Unicode/collation behavior from shared templates.

**Risks**
- `yesstr` is English (`"yes"`) while `nostr` is Tok Pisin (`"nogat"`): mixed-language UX.
- Some source references are informal web pages; linguistic correctness/versioning may drift.
- Date format uses escaped slashes in source syntax, easy to misread during maintenance.

**Study notes**
- Typical “regional locale” pattern: inherited structural behavior + localized lexical data.
- Good file for learning how `copy` + targeted overrides keeps locale maintenance compact.

---

## `sources/base-system/glibc/localedata/locales/tr_CY`

**Purpose**
Turkish locale for Cyprus (`tr_CY`), implemented mostly as a composition of existing locales.

**Important symbols/configuration**
- `LC_*` sections for collation, ctype, messages, monetary, numeric, time, name all `copy "tr_TR"`.
- `LC_PAPER`, `LC_TELEPHONE`, `LC_MEASUREMENT` `copy "el_CY"` (Cyprus-specific regional defaults).
- `LC_ADDRESS`: custom country/language metadata (`country_ab2 "CY"`, `country_num 196`, `lang_ab "tr"`).

**Dependencies**
- Strong dependency on `tr_TR` and `el_CY`; this file is a thin adapter layer.

**Integration role**
Bridges Turkish language behavior with Cyprus regional conventions by combining upstream locale building blocks.

**Risks**
- Mixed-country fields in `LC_ADDRESS` (`country_post "TR"` with `country_car "CY"`) may be contentious or confusing for systems expecting strict consistency.
- Any semantic change in `tr_TR` or `el_CY` propagates here automatically.

**Study notes**
- Clear example of glibc locale reuse for minimizing duplication.
- Best maintained by validating copy-target locales first when debugging `tr_CY`.

---

## `sources/base-system/glibc/localedata/locales/tr_TR`

**Purpose**
Primary Turkish locale for Türkiye (`tr_TR`), including Turkish-specific collation and case behavior plus full formatting data.

**Important symbols/configuration**
- `LC_COLLATE`: based on `iso14651_t1`, then reordered to enforce Turkish letter ordering (`ç, ğ, ı, i, ö, ş, ü`).
- `LC_CTYPE`:
  - Massive Unicode class tables (auto-generated; comments indicate Unicode 17.0.0 and generator usage).
  - Explicit Turkish case mappings (`i ↔ İ`, `I ↔ ı`) in `toupper`/`tolower`.
  - `translit_start` includes `translit_combining`; explicit transliteration for Turkish lira sign (`₺ -> "TL"`).
- `LC_NUMERIC`: decimal `,`, thousands `.`.
- `LC_MONETARY`: `TRY`, symbol `₺`, Turkish grouping/sign placement.
- `LC_TIME`: Turkish day/month names, week settings (`first_weekday 2`), `am_pm "ÖÖ"/"ÖS"`.
- `LC_NAME`, `LC_ADDRESS`, `LC_TELEPHONE`: localized personal/address/phone conventions.

**Dependencies**
- `iso14651_t1`, `translit_combining`, and generator tooling for Unicode-derived sections (not embedded here but referenced in comments).

**Integration role**
Canonical Turkish locale used directly and as a base for derived locales (e.g., `tr_CY`). It is the key source for Turkish-sensitive casing/collation correctness in libc consumers.

**Risks**
- Extremely large auto-generated `LC_CTYPE` is hard to review manually; regeneration workflow must stay reproducible.
- Turkish casing correctness is high-impact; regressions can break search/sort/auth normalization in apps.
- `totitle` mappings should be periodically cross-checked against `toupper`/`tolower` expectations for Turkish dotted/dotless I behavior.

**Study notes**
- Split mentally into two parts: handcrafted Turkish logic (`LC_COLLATE`, key overrides) vs generated Unicode bulk data.
- For changes, prefer generator-driven updates and targeted tests over manual edits in large mapping tables.

---

## `sources/base-system/glibc/localedata/locales/translit_circle`

**Purpose**
Provides transliteration rules for encircled Unicode characters (circled digits/letters/ideographs/etc.) into parenthesized plain forms.

**Important symbols/configuration**
- `LC_CTYPE` with `translit_start ... translit_end`.
- Auto-generated mapping lines like:
  - `① -> (1)`
  - `Ⓐ -> (A)`
  - script-specific encircled forms (Hangul/Katakana/CJK ideographs) to parenthesized equivalents.
- Header states generation by `gen_translit_circle.py` from Unicode data (Unicode 17.0.0, date `2025-08-18`).

**Dependencies**
- Generator pipeline (`gen_translit_circle.py` + UnicodeData input), then consumed by locale transliteration inclusion chains.

**Integration role**
Shared transliteration component used by locale machinery so compatibility characters degrade to readable parenthesized forms when transliteration is requested.

**Risks**
- Not strictly ASCII transliteration for all entries (many map to non-Latin scripts in parentheses), which may not satisfy ASCII-only consumers.
- Auto-generated file: manual edits are likely to be overwritten unless generator/input is changed.

**Study notes**
- Treat this as generated data, not hand-maintained logic.
- Validation should focus on generator consistency and representative transliteration behavior, not line-by-line manual review.

