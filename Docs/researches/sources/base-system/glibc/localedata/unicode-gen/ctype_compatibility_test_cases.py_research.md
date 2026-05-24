# Research: sources/base-system/glibc/localedata/unicode-gen/ctype_compatibility_test_cases.py

Source group: `group-002403-f754c8a90cd7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [ctype_compatibility.py](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/unicode-gen/ctype_compatibility.py)
- **Purpose:** Compares old vs newly generated `LC_CTYPE` data and validates class/map consistency rules.
- **Important symbols/configuration:** `get_lines_from_file`, `extract_character_classes`, `process_chars`, `compare_lists`, `tests`, CLI flags `-a/-m` for detailed diff output.
- **Dependencies:** `ctype_compatibility_test_cases.TEST_CASES`, `unicodedata`, `re`, `argparse`.
- **Integration role:** Post-generation QA tool for `gen_unicode_ctype.py` output (`i18n`/`unicode-ctype` style files).
- **Risks:** Strict parser exits on unexpected token format; `tests()` assumes required classes/maps exist (possible `KeyError` on malformed input); full Unicode scan + set ops can be slow.

## [ctype_compatibility_test_cases.py](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/unicode-gen/ctype_compatibility_test_cases.py)
- **Purpose:** Encodes curated regression/exception cases for class membership and casing behavior.
- **Important symbols/configuration:** `TEST_CASES` entries: `[codepoint/ranges, [(class, bool), ...], rationale]`.
- **Dependencies:** Imported only by `ctype_compatibility.py`.
- **Integration role:** Captures historical/manual-policy decisions beyond generic invariants.
- **Risks:** Large static list is maintenance-heavy and can drift from newer Unicode policy; comments and expected flags can become inconsistent over time.

## [gen_translit_circle.py](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/unicode-gen/gen_translit_circle.py)
- **Purpose:** Generates `translit_circle` mappings from `<circle>` decompositions in `UnicodeData.txt`.
- **Important symbols/configuration:** `read_input_file`/`output_head`/`output_tail` preserve original scaffolding around `translit_start`/`translit_end`; `output_transliteration` wraps decomposed text in parentheses (`<U0028>...<U0029>`).
- **Dependencies:** `unicode_utils.fill_attributes`, `UNICODE_ATTRIBUTES`, `ucs_symbol`, `COMMENT_HEADER`.
- **Integration role:** One generator in the transliteration data pipeline for glibc locales.
- **Risks:** No recursive/special decomposition handling; behavior depends entirely on raw `<circle>` mappings.

## [gen_translit_cjk_compat.py](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/unicode-gen/gen_translit_cjk_compat.py)
- **Purpose:** Generates `translit_cjk_compat` from `<square>` decompositions and CJK compatibility ideographs.
- **Important symbols/configuration:** `special_decompose` manual replacements; iterative decomposition stabilization loop; hard check that CJK compatibility ideographs decompose to exactly one code point.
- **Dependencies:** `unicode_utils` plus `sys` for hard-error reporting.
- **Integration role:** Handles unit/square forms and compatibility ideograph transliterations not covered by other translit generators.
- **Risks:** Manual rule table may miss new compatibility forms; unexpected decomposition length aborts generation.

## [gen_translit_combining.py](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/unicode-gen/gen_translit_combining.py)
- **Purpose:** Generates `translit_combining` to remove combining marks and provide decomposition-based fallbacks.
- **Important symbols/configuration:** `is_combining_remove` (script-name substring filter), `canonical_decompose`, large `special_decompose` table (including negation-symbol safeguards), `output_combining_remove`, `output_decompositions`.
- **Dependencies:** `unicode_utils` classification (`is_combining`, attributes, symbols).
- **Integration role:** Critical cleanup layer used after/with other translit modules to normalize accented/combined forms.
- **Risks:** Name-substring filtering is heuristic and brittle; large manual map is hard to audit; transliteration semantics can change if Unicode names/categories evolve.

## [gen_translit_compat.py](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/unicode-gen/gen_translit_compat.py)
- **Purpose:** Generates `translit_compat` for compatibility characters and ligatures.
- **Important symbols/configuration:** `compatibility_decompose` handles only selected tags (`<compat>`, `<super>`, `<sub>`, `<vertical>`); `special_decompose` and `special_ligature_decompose`; warns on unhandled non-Arabic ligatures.
- **Dependencies:** `unicode_utils` attribute/decomposition data.
- **Integration role:** Provides broad compatibility fallback transliterations, complementary to tag-specific generators (`font`, `circle`, `fraction`, etc.).
- **Risks:** Intentional tag exclusions can leave gaps; Arabic ligatures are explicitly skipped; warning-only path can hide coverage issues in automation logs.

## [gen_translit_font.py](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/unicode-gen/gen_translit_font.py)
- **Purpose:** Generates `translit_font` from `<font>` compatibility decompositions.
- **Important symbols/configuration:** Straight extraction of `<font>` decomposition; writes mapping plus inline `% name` comment.
- **Dependencies:** `unicode_utils` attributes and symbol formatting.
- **Integration role:** Dedicated generator for font-style compatibility code points.
- **Risks:** Minimal transformation logic means it inherits any upstream decomposition quirks directly.

## [gen_translit_fraction.py](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/unicode-gen/gen_translit_fraction.py)
- **Purpose:** Generates `translit_fraction` from `<fraction>` decompositions.
- **Important symbols/configuration:** Adds surrounding spaces to replacements; `special_decompose` maps `U+2044` fraction slash to ASCII `/`; iterative special decomposition loop.
- **Dependencies:** `unicode_utils` data/symbol helpers.
- **Integration role:** Normalizes fraction glyphs into text-friendly forms for locale transliteration.
- **Risks:** Forced surrounding spaces are policy-driven and may be contextually imperfect in some strings.

## [gen_unicode_ctype.py](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/unicode-gen/gen_unicode_ctype.py)
- **Purpose:** Main generator for Unicode-conformant `LC_CTYPE` classes/maps in glibc `i18n`.
- **Important symbols/configuration:** `output_charclass`, `output_charmap`, `output_tables`; class predicates from `unicode_utils`; `--turkish` toggles casing maps; optional `--input_file` preserves non-generated sections and updates date.
- **Dependencies:** `unicode_utils.fill_attributes`, `fill_derived_core_properties`, `verifications`, all `is_*` and `to_*` helpers.
- **Integration role:** Central producer consumed by locale data updates; paired with `ctype_compatibility.py` for regression checking.
- **Risks:** Repeated full-table scans can be expensive; correctness tightly coupled to `unicode_utils` policy logic; output format assumptions (line wrapping, section markers) must match localedef expectations.

## [unicode-license.txt](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/unicode-gen/unicode-license.txt)
- **Purpose:** Unicode License v3 terms for Unicode data/software used by generators.
- **Important symbols/configuration:** Permission grant with attribution requirement; broad warranty/liability disclaimer.
- **Dependencies:** Legal metadata, no code dependency.
- **Integration role:** Compliance artifact for redistribution and use of upstream Unicode datasets.
- **Risks:** Must be retained with distributed data/docs to satisfy license conditions.

## [unicode_utils.py](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/unicode-gen/unicode_utils.py)
- **Purpose:** Shared parsing, property storage, classification, casing, and formatting utilities for all Unicode-gen scripts.
- **Important symbols/configuration:** Global dicts `UNICODE_ATTRIBUTES`, `DERIVED_CORE_PROPERTIES`, `EAST_ASIAN_WIDTHS`; loaders `fill_*`; predicates `is_*`; mappings `to_*`; formatting `ucs_symbol*`; `verifications()` rule checks.
- **Dependencies:** Standard `re`, `sys`; consumed broadly by all generators/checkers.
- **Integration role:** Core library layer; policy decisions live here (digit/xdigit restrictions, alpha includes non-ASCII `Nd`, no-break space handling, combining logic).
- **Risks:** Mutable global state can leak across repeated in-process runs; strict file-format assumptions can hard-fail; `verifications()` contains internal `unicode_utils.ucs_symbol(...)` references that are fragile inside-module usage.

## [utf8_compatibility.py](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/unicode-gen/utf8_compatibility.py)
- **Purpose:** Compares old/new generated UTF-8 charmap files for CHARMAP and WIDTH changes.
- **Important symbols/configuration:** `create_charmap_dictionary`, `create_width_dictionary`, `check_charmap`, `check_width`; detail flags `-a/-m/-c`.
- **Dependencies:** Optional enrichment via `unicode_utils.fill_attributes` and `fill_east_asian_widths`.
- **Integration role:** Regression visibility tool after running `utf8_gen.py`.
- **Risks:** Regex parsing is format-sensitive; some error paths/messages are weak (e.g., missing WIDTH terminator handling), so malformed inputs may produce confusing failures.

## [utf8_gen.py](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/localedata/unicode-gen/utf8_gen.py)
- **Purpose:** Generates full glibc `UTF-8` charmap (CHARMAP + WIDTH) from Unicode upstream files.
- **Important symbols/configuration:** `process_charmap` (ranges, surrogate comments, Hangul syllable name expansion), `process_width` (precedence-based width assignment), `convert_to_hex`, Hangul short-name tables, fixed output filename `UTF-8`.
- **Dependencies:** `UnicodeData.txt`, `DerivedCoreProperties.txt`, `EastAsianWidth.txt`, `HangulSyllableType.txt`, plus `unicode_utils`.
- **Integration role:** Primary builder for glibc UTF-8 locale charmap content; downstream checked by `utf8_compatibility.py`.
- **Risks:** Width policy has hardcoded special cases/ranges that may need periodic review; reserved-code-point filtering is manual; generation correctness depends on strict upstream file formatting assumptions.

**Study notes across this group**
- Read in this order for fastest comprehension: `unicode_utils.py` -> `gen_unicode_ctype.py` -> `ctype_compatibility*.py` -> translit generators -> `utf8_gen.py` -> `utf8_compatibility.py`.
- Most behavior differences are policy-driven (manual `special_decompose`/test-case tables), not just raw Unicode decomposition; these tables are the highest-value review points during Unicode version bumps.

