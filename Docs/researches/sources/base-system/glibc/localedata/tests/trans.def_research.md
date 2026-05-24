# Research: sources/base-system/glibc/localedata/tests/trans.def

Source group: `group-002397-207872e29e7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/localedata/tests/test1.cm`
- **Purpose:** Minimal BIG5-like charmap for `LC_CTYPE` tests with mixed 1-byte ASCII and 2-byte range expansion.
- **Important symbols/config:** `mb_cur_max 2`, `mb_cur_min 1`; range `<B1>...<B3> /xa1/x40`; aliases `<SP>` and `<space>` both map to `/x20`.
- **Dependencies:** Consumed with `test1.def` by `localedef`-style locale compilation.
- **Integration role:** Baseline fixture to validate symbol range parsing and category references into multibyte symbols.
- **Risks:** Uses uppercase `<B1>...<B3>` while `test1.def` references lowercase `<b1>..<b3>`; behavior depends on symbol-name case handling in parser.

### `sources/base-system/glibc/localedata/tests/test1.def`
- **Purpose:** Defines a tiny `LC_CTYPE` using symbols from `test1.cm`.
- **Important symbols/config:** `upper <A>`, `lower <a>`, `alpha <A>;<a>;<b1>..<b3>`.
- **Dependencies:** Requires symbol resolution from `test1.cm` (`<SP>`, `<b1>..<b3>`).
- **Integration role:** Exercises class membership creation with a ranged multibyte tail.
- **Risks:** Potential mismatch if symbol case is strict (`<B1>` in charmap vs `<b1>` here).

### `sources/base-system/glibc/localedata/tests/test2.cm`
- **Purpose:** Variant charmap focused on zero-padded symbolic range naming.
- **Important symbols/config:** Same BIG5-like scaffold as test1; multibyte range is `<b01>...<b03> /xa1/x40`.
- **Dependencies:** Paired with `test2.def`.
- **Integration role:** Tests parser behavior for numeric suffixes with leading zeros.
- **Risks:** If range name normalization is buggy, `<b01>`-style names can mis-expand or mismatch.

### `sources/base-system/glibc/localedata/tests/test2.def`
- **Purpose:** `LC_CTYPE` definition targeting zero-padded range symbols.
- **Important symbols/config:** `alpha <A>;<a>;<b01>..<b03>`.
- **Dependencies:** Symbol set from `test2.cm`.
- **Integration role:** Confirms class definition supports explicit zero-padded symbolic ranges.
- **Risks:** Off-by-format issues between parser/tokenizer and symbol table for padded indices.

### `sources/base-system/glibc/localedata/tests/test3.cm`
- **Purpose:** Another BIG5-like charmap close to test1, likely for comparative parser behavior.
- **Important symbols/config:** `<b1>...<b3> /xa1/x40` (lowercase symbols directly).
- **Dependencies:** Intended with `test3.def`.
- **Integration role:** Control case where symbol names align directly with definition file.
- **Risks:** Very similar to test1; duplicated fixtures can hide accidental coupling unless test intent is explicit.

### `sources/base-system/glibc/localedata/tests/test3.def`
- **Purpose:** `LC_CTYPE` matching `test3.cm` symbol casing.
- **Important symbols/config:** `upper/lower/space/blank`; `alpha` includes `<b1>..<b3>`.
- **Dependencies:** `test3.cm`.
- **Integration role:** Expected-success counterpart to test1’s possible case-mismatch scenario.
- **Risks:** If this passes and test1 fails, failure likely isolates case sensitivity rather than range logic.

### `sources/base-system/glibc/localedata/tests/test4.cm`
- **Purpose:** Dense range-based charmap for collation-order tests across multiple symbolic blocks.
- **Important symbols/config:** Defines paired lower/upper symbolic ranges (`<b0101>...`, `<B0101>...`, etc.) and later block jumps (`0901`, `1001`) with different byte starts (`/xa1`, `/xaa`).
- **Dependencies:** Used with `test4.def` `LC_COLLATE`.
- **Integration role:** Provides controlled multibyte symbols so collation can reference specific tokens.
- **Risks:** Overlapping byte ranges with different symbolic names can surface duplicate-codepoint or ambiguous ordering issues.

### `sources/base-system/glibc/localedata/tests/test4.def`
- **Purpose:** Minimal `LC_COLLATE` test ordering two explicit symbols.
- **Important symbols/config:** `order_start forward`; ordered entries `<b1001>`, `<B1001>`; `UNDEFINED IGNORE`.
- **Dependencies:** Requires both symbols from `test4.cm`.
- **Integration role:** Verifies explicit collation priority and undefined-character treatment.
- **Risks:** `UNDEFINED IGNORE` can mask missing-symbol problems by silently dropping unmatched inputs.

### `sources/base-system/glibc/localedata/tests/test5.cm`
- **Purpose:** Custom test codeset (`test5`) charmap emphasizing several discontinuous symbolic ranges.
- **Important symbols/config:** Blocks `<k0101>...<k0194>`, `<k0201>...`, `<k1601>...`, etc.; multibyte 2-byte max.
- **Dependencies:** Consumed with `test5.def` and repertoire map `test5.ds`.
- **Integration role:** Backing charmap for `LC_TIME` strings containing synthetic symbols.
- **Risks:** Sparse/nonlinear symbol blocks can expose formatter/parser assumptions about contiguous naming.

### `sources/base-system/glibc/localedata/tests/test5.def`
- **Purpose:** `LC_TIME` stress fixture with symbolic multibyte date/time strings.
- **Important symbols/config:** Custom `abday/day/abmon/mon`; empty `d_t_fmt`, `d_fmt`, `t_fmt`, `t_fmt_ampm`; `am_pm` uses mixed symbols.
- **Dependencies:** Symbol resolution via `test5.cm`; Unicode mapping via `test5.ds`.
- **Integration role:** Tests locale compiler acceptance and runtime handling of symbolic, non-ASCII time tokens and empty format fields.
- **Risks:** Empty format strings may trigger edge behavior in consumers expecting non-empty patterns.

### `sources/base-system/glibc/localedata/tests/test5.ds`
- **Purpose:** Repertoire map from `<kXXXX>` tokens to Unicode code points.
- **Important symbols/config:** Maps test symbols to Hangul, Roman numerals, box drawing, Greek delta, CJK square units, plus digits.
- **Dependencies:** Used during locale build with `test5.cm`/`test5.def`.
- **Integration role:** Decouples charmap byte encoding from wide-char semantics for formatted output tests.
- **Risks:** Partial mapping set; any symbol used in defs but missing here can fail wide-char conversion phases.

### `sources/base-system/glibc/localedata/tests/test6.c`
- **Purpose:** Runtime test program for `ctype` and `wctype` class/mapping behavior under locale `"test6"`.
- **Important symbols/config:** Calls `setlocale(LC_ALL, "test6")`; checks `islower/isupper/tolower/toupper` on `char` and `iswlower/iswupper/towlower/towupper` on `wchar_t`.
- **Dependencies:** Requires generated `test6` locale from `test6.cm/.def/.ds`; libc ctype/wctype implementation.
- **Integration role:** Validates intentional divergence between byte-level tables and Unicode/wide-char tables.
- **Risks:** No explicit `#include <stdio.h>` despite `printf` usage (may rely on permissive build settings); no check for `setlocale` failure.

### `sources/base-system/glibc/localedata/tests/test6.cm`
- **Purpose:** Charmap that deliberately swaps symbolic case-to-byte assignments (`<a>` maps to `0x41`, `<A>` to `0x61`).
- **Important symbols/config:** Single-byte ASCII-like map using `\x..`; includes punctuation/control symbols needed by test artifacts.
- **Dependencies:** Paired with `test6.def` and repertoire `test6.ds`.
- **Integration role:** Creates inverted `char` classification context for test6.c byte-path checks.
- **Risks:** Escaping-heavy symbolic names (`<\>>`, `<\\>`) are parser-sensitive and easy to regress.

### `sources/base-system/glibc/localedata/tests/test6.def`
- **Purpose:** `LC_CTYPE` definitions for swapped charmap locale.
- **Important symbols/config:** Explicit `lower` and `upper` lists plus full `tolower`/`toupper` pair tables.
- **Dependencies:** Symbol names from `test6.cm`; wide-char meaning sourced via `test6.ds`.
- **Integration role:** Drives byte-table behavior that test6.c expects (ASCII letters classified opposite their byte values).
- **Risks:** Manual exhaustive mapping is brittle; one missing pair breaks symmetry assumptions in tests.

### `sources/base-system/glibc/localedata/tests/test6.ds`
- **Purpose:** Repertoire map assigning symbolic names to standard Unicode points.
- **Important symbols/config:** Broad ASCII/control mapping with many alias names (e.g., `<backslash>`, `<reverse-solidus>`).
- **Dependencies:** Used with `test6.cm` during locale generation.
- **Integration role:** Ensures wide-char functions see normal Unicode case relations even when charmap bytes are swapped.
- **Risks:** Alias-rich map can hide duplicate-name/duplicate-codepoint handling bugs; maintenance complexity is high.

### `sources/base-system/glibc/localedata/tests/test7.cm`
- **Purpose:** UTF-8 charmap fixture with ASCII plus subscript digits U+2080..U+2089.
- **Important symbols/config:** `code_set_name UTF-8`, `mb_cur_max 3`; explicit UTF-8 sequences for subscripts.
- **Dependencies:** Used with `test7.def`.
- **Integration role:** Supports tests where `digit` class and `outdigit` differ from ASCII display digits.
- **Risks:** If parser/runtime assumes `digit` implies ASCII-only or single-byte, subscript handling may fail.

### `sources/base-system/glibc/localedata/tests/test7.def`
- **Purpose:** Locale definition combining `LC_CTYPE` and `LC_NUMERIC` for alternative output digits.
- **Important symbols/config:** `digit` includes ASCII + subscript digits; `outdigit` is subscript-only; numeric separators set to `.` and `,`, grouping `3;3`.
- **Dependencies:** Symbol encoding from `test7.cm`.
- **Integration role:** Tests numeric formatting pipelines that consume `outdigit` while preserving standard decimal/group separators.
- **Risks:** Mixed `digit` class may affect classification-dependent parsing in code expecting only `0-9`.

### `sources/base-system/glibc/localedata/tests/trans.def`
- **Purpose:** Comprehensive `LC_CTYPE` translation/classification fixture plus `copy`-based sections for other locale categories.
- **Important symbols/config:** Defines standard classes (`digit`, `xdigit`, `space`, `alpha`, etc.), full `tolower`/`toupper`, custom `charconv test` with `test` mapping, custom `outdigit` to letters.
- **Dependencies:** Requires compatible charmap/repertoire context (not shown here) and source locale `"en_US"` for copied categories.
- **Integration role:** Broad parser/semantic regression fixture for locale-definition features, including continuation lines and multi-category composition.
- **Risks:** `copy "en_US"` introduces external dependency on availability/version of `en_US`; custom `charconv` section is implementation-specific and easy to break if parser rules change.



