# Research: sources/base-system/glibc/locale/programs/ld-identification.c

Source group: `group-002367-b58e4ceec959`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/locale/programs/ld-ctype.c`
- **Purpose:** Implements `LC_CTYPE` parsing, validation, defaulting, transliteration handling, and binary locale table emission.
- **Important symbols/config:** `struct locale_ctype_t`; class/map bit macros (`BITPOS`, `BIT`, `BITw`); sparse 3-level tables (`wctype_table`, `wctrans_table`, `wcwidth_table`); translit structs (`translit_t`, `translit_to_t`, `translit_ignore_t`, `translit_include_t`).
- **Dependencies:** `localedef` core (`find_locale`, `load_locale`, `locfile_read`, error/reporting), `charmap`/`repertoire` lookup APIs, tokenizer (`linereader` tokens), locale output builders (`add_locale_*`).
- **Integration role:** Central `LC_CTYPE` stage in localedef pipeline: `ctype_read` (parse) -> `ctype_finish` (resolve copy/defaults/consistency checks) -> `ctype_output` (serialize runtime tables used by libc classification/case/wcwidth/wctrans).
- **Risks:** Very high complexity and many stateful arrays; ellipsis parsing paths are easy to regress; mixed byte/UCS/translit semantics can produce subtle mismatches; heavy manual memory management and list re-linking logic.
- **Study notes:** Focus first on control flow (`ctype_read`, `ctype_finish`, `allocate_arrays`, `ctype_output`), then on lookup core (`find_idx`), then transliteration flattening/packing and 3-level table construction.

## `sources/base-system/glibc/locale/programs/ld-identification.c`
- **Purpose:** Handles `LC_IDENTIFICATION` metadata fields and category standard tags.
- **Important symbols/config:** `struct locale_identification_t`; `category_name[]`; accepted standards list (`posix:1993`, `i18n:2004`, `i18n:2012`).
- **Dependencies:** Generic copy resolution (`find_locale`), tokenizer, locale writer API.
- **Integration role:** Provides informational metadata block for generated locales; validates that per-category standard labels are recognized.
- **Risks:** Strict standards whitelist can reject older/custom tags; missing fields are normalized to empty strings, which may hide incomplete data if warnings are ignored.
- **Study notes:** Read `identification_finish` validation loop and `tok_category` parse branch in `identification_read`.

## `sources/base-system/glibc/locale/programs/ld-measurement.c`
- **Purpose:** Parses and emits `LC_MEASUREMENT` (`measurement` numeric flag).
- **Important symbols/config:** `struct locale_measurement_t { unsigned char measurement; }`; accepted range check (`<= 3`).
- **Dependencies:** Standard localedef category lifecycle helpers and tokenizer.
- **Integration role:** Supplies measurement-system metadata for locale consumers via `_NL_NUM_LC_MEASUREMENT`.
- **Risks:** Minimal logic, but implicit default (`1`) and loose upper-bound check may differ from external expectations.
- **Study notes:** Straight read/finish/output template; good reference for simplest category implementation.

## `sources/base-system/glibc/locale/programs/ld-messages.c`
- **Purpose:** Implements `LC_MESSAGES` (`yesexpr`, `noexpr`, optional `yesstr`, `nostr`).
- **Important symbols/config:** `struct locale_messages_t`; regex validation via `regcomp(REG_EXTENDED)`; defaults `^[yY]` and `^[nN]`.
- **Dependencies:** POSIX regex library, charmap/repertoire in parsing path, generic locale I/O.
- **Integration role:** Produces message-response patterns used by libc interfaces expecting localized yes/no interpretation.
- **Risks:** Invalid regex behavior depends on `be_quiet`; empty regex strings are explicitly rejected; weak locales may silently fall back to defaults.
- **Study notes:** Check `messages_finish` for semantic policy and error/warning behavior.

## `sources/base-system/glibc/locale/programs/ld-monetary.c`
- **Purpose:** Full `LC_MONETARY` parser/validator/output, including POSIX + glibc extensions.
- **Important symbols/config:** `struct locale_monetary_t`; ISO-4217 validation table (`iso-4217.def`); sentinel initialization `-2` for “unset” numeric fields; grouping parser (`-1` => `\177`, `0` => `\377` internal marker).
- **Dependencies:** `bsearch` against ISO currency list, tokenizer with wide-string mode for `*_wc` fields, localedef output API.
- **Integration role:** Emits runtime monetary formatting tables, dual-currency extension fields, validity windows, and conversion rate data.
- **Risks:** Large policy surface (30112/POSIX/C compatibility commentary); many defaults and fallback chains can mask incomplete locale data; grouping/conversion parsing has several edge-case branches.
- **Study notes:** Start with `monetary_startup` sentinel setup, then `monetary_finish` macro-based validation/defaulting, then specialized parsers (`mon_grouping`, `conversion_rate`).

## `sources/base-system/glibc/locale/programs/ld-name.c`
- **Purpose:** Parses `LC_NAME` (name formatting and honorific strings).
- **Important symbols/config:** `struct locale_name_t`; `name_fmt` escape validation with allowed specifiers (`dfFgGlomMpsSt` plus optional `%R` modifier).
- **Dependencies:** Generic tokenizer/copy/output helpers.
- **Integration role:** Provides locale name formatting metadata for applications using `nl_langinfo` `LC_NAME` items.
- **Risks:** Invalid/empty `name_fmt` handling is strict; missing optional fields become empty strings.
- **Study notes:** `name_finish` contains the main semantic logic; parser is straightforward macro-expanded field ingestion.

## `sources/base-system/glibc/locale/programs/ld-numeric.c`
- **Purpose:** Implements `LC_NUMERIC` (`decimal_point`, `thousands_sep`, `grouping`, plus wide-char mirrors).
- **Important symbols/config:** `struct locale_numeric_t`; wide-char capture for separators; grouping encoding (`-1` terminator, `0` mapped to `\377` internal stop marker).
- **Dependencies:** tokenizer with repertoire-aware string parsing; locale output API.
- **Integration role:** Builds numeric formatting metadata consumed by libc numeric formatting functions.
- **Risks:** `decimal_point` cannot be empty (C requirement); grouping parse errors are easy with malformed semicolon lists.
- **Study notes:** Compare grouping parse logic with `ld-monetary.c` (nearly parallel implementation).

## `sources/base-system/glibc/locale/programs/ld-paper.c`
- **Purpose:** Parses/emits `LC_PAPER` dimensions.
- **Important symbols/config:** `struct locale_paper_t { height, width }`; defaults to A4-like values `297x210` when missing.
- **Dependencies:** Standard category copy/read/write helpers.
- **Integration role:** Supplies paper size info via locale metadata.
- **Risks:** Minimal; zero treated as unset, so explicit zero dimensions are impossible.
- **Study notes:** Another minimal category template with integer fields only.

## `sources/base-system/glibc/locale/programs/ld-telephone.c`
- **Purpose:** Handles `LC_TELEPHONE` format strings and dialing prefixes.
- **Important symbols/config:** `struct locale_telephone_t`; format escape whitelist for `tel_int_fmt`/`tel_dom_fmt` (`aAcCelt`).
- **Dependencies:** standard parser/copy/output framework.
- **Integration role:** Provides standardized phone formatting metadata.
- **Risks:** Format validator is character-level and strict; `tel_int_fmt` required/non-empty, `tel_dom_fmt` optional.
- **Study notes:** `telephone_finish` is the key semantic pass; parsing is field-macro boilerplate.

## `sources/base-system/glibc/locale/programs/ld-time.c`
- **Purpose:** Implements `LC_TIME` parsing, defaults, era parsing/validation, and wide-string output.
- **Important symbols/config:** `struct locale_time_t`; `struct era_data`; many string arrays (`abday/day/abmon/mon/...`), `week` triple (`week_ndays`, `week_1stday`, `week_1stweek`), alternate month arrays.
- **Dependencies:** tokenizer with wide-string mode, repertoire/charmap string decoding, locale output writer.
- **Integration role:** Produces full time/date locale payload including era metadata and wide-character parallel forms.
- **Risks:** Era syntax parser is complex and error-prone (date boundaries, BC handling, delimiters); many optional arrays with fallback copying (e.g., `alt_mon <- mon`) can conceal partial definitions.
- **Study notes:** Read in layers: array field parser macros, `era` collection in `time_read`, then `time_finish` era decoding/validation and default policy.

## `sources/base-system/glibc/locale/programs/linereader.c`
- **Purpose:** Core lexical/token reader for locale/charmap sources, including UTF-8 decoding and string/symbol translation.
- **Important symbols/config:** `lr_open/lr_create/lr_next/lr_token`; token scanners (`get_toplvl_escape`, `get_symname`, `get_ident`, `get_string`); UTF-8 helpers (`utf8_decode`, `utf8_valid_trailing`, `utf8_sequence_error`); transliteration bridge in `translate_unicode_codepoint`.
- **Dependencies:** keyword hash callback, charmap/repertoire lookup APIs, optional `find_translit` path via loaded `LC_CTYPE`.
- **Integration role:** Shared parser frontend used by all `ld-*.c` category readers; enforces syntax/tokenization and character mapping behavior globally.
- **Risks:** Central correctness point: tokenization, escaped newlines, UTF-8 strictness, and string translation errors affect every category parser; behavior differs by flags (`translate_strings`, `return_widestr`).
- **Study notes:** Best entry points are `lr_token` (dispatch) and `get_string` (most semantic complexity). Understanding these clarifies many parser-side “unknown character/syntax” outcomes.

