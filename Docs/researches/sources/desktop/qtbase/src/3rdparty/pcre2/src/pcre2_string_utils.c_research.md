# Research: sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_string_utils.c

Source group: `group-014034-afe420371b83`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_match_next.c`
- **Purpose:** Implements iteration logic for “next match” after a successful `pcre2_match()`, including empty-match and `\K` edge handling.
- **Key symbols/config:** `do_bumpalong()`, `pcre2_next_match()`, `PCRE2_NOTEMPTY_ATSTART`, UTF handling via `FORWARDCHARTEST`, CRLF handling via `newline_convention`.
- **Dependencies:** `pcre2_match_data` fields (`rc`, `ovector`, `start_offset`, `subject_length`, `code`), internal UTF/newline macros.
- **Integration role:** Central helper for global replace/find-all loops (notably used by substitution flow) to guarantee forward progress.
- **Risks:** Rare `\K` in lookarounds can produce non-intuitive offsets; correctness relies on `ovector` invariants and subject bounds.
- **Study notes:** Important to understand interaction with empty matches and why retry strategy after `NOMATCH` is now unnecessary.

### `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_newline.c`
- **Purpose:** Internal newline detectors for variable newline modes (`NLTYPE_ANY`, `NLTYPE_ANYCRLF`) in forward and backward directions.
- **Key symbols/config:** `PRIV(is_newline)`, `PRIV(was_newline)`, `NLTYPE_ANY`, `NLTYPE_ANYCRLF`, `SUPPORT_UNICODE`, `EBCDIC`, `PCRE2_CODE_UNIT_WIDTH`.
- **Dependencies:** Unicode decode macros (`GETCHAR`, `BACKCHAR`), newline constants (`CHAR_CR`, `CHAR_LF`, `CHAR_NEL`, LS/PS).
- **Integration role:** Used through `IS_NEWLINE`/`WAS_NEWLINE` macros by matching/anchoring logic.
- **Risks:** Pointer arithmetic near boundaries and UTF width differences are sensitive; CRLF treated atomically.
- **Study notes:** Behavior differs for 8-bit UTF (NEL/LS/PS multibyte lengths) vs 16/32-bit widths.

### `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_ord2utf.c`
- **Purpose:** Converts a Unicode code point to UTF code units for current build width.
- **Key symbols/config:** `PRIV(ord2utf)`, branches on `PCRE2_CODE_UNIT_WIDTH` (8/16/32), fallback dummy when `!SUPPORT_UNICODE`.
- **Dependencies:** UTF-8 lookup tables `PRIV(utf8_table1/2)` from tables module.
- **Integration role:** Shared utility for casing, class/start-bit analysis, and other code-point to encoded-form conversions.
- **Risks:** Assumes caller provides valid scalar values; function does not perform full semantic validation.
- **Study notes:** UTF-16 branch emits surrogate pairs for `>0xFFFF`; UTF-32 is direct copy.

### `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_pattern_info.c`
- **Purpose:** Exposes metadata from compiled patterns and enumerates embedded callouts.
- **Key symbols/config:** `pcre2_pattern_info()`, `pcre2_callout_enumerate()`, `PCRE2_INFO_*` selectors, `MAGIC_NUMBER`, `PCRE2_ERROR_UNSET`.
- **Dependencies:** Internal `pcre2_real_code` layout, opcode stream (`OP_*`), optional JIT (`PRIV(jit_get_size)`).
- **Integration role:** Public inspection API used by tooling/introspection and integrations requiring compiled-pattern properties.
- **Risks:** Opcode walker in callout enumeration must stay in sync with opcode definitions/length tables.
- **Study notes:** `where == NULL` acts as “query size-of-field”; unset limits are represented by `UINT32_MAX` and mapped to error.

### `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_script_run.c`
- **Purpose:** Validates Unicode “script run” constraints, including mixed-script exceptions and digit-set consistency.
- **Key symbols/config:** `PRIV(script_run)`, state machine (`SCRIPT_UNSET`, `SCRIPT_HANPENDING`, etc.), `require_map`, `require_digitset`.
- **Dependencies:** UCD access (`GET_UCD`, `UCD_SCRIPTX_PROP`), script-extension tables, Unicode script enums from UCP data.
- **Integration role:** Enforces `(*script_run:...)`-style semantic checks during matching/compile-time-enabled features.
- **Risks:** Complex Han/Hiragana/Katakana/Bopomofo/Hangul transition logic; correctness tied to Unicode data tables.
- **Study notes:** Non-Unicode builds return `TRUE` here, but compiler-level checks are expected to prevent invoking this path.

### `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_serialize.c`
- **Purpose:** Serializes/deserializes compiled patterns, plus helper to query count and free serialized buffers.
- **Key symbols/config:** `pcre2_serialize_encode/decode/get_number_of_codes/free`, serialized header magic/version/config macros.
- **Dependencies:** `pcre2_real_code` binary layout, compile tables (`TABLES_LENGTH`), memory control (`pcre2_memctl`).
- **Integration role:** Enables caching/transferring compiled regex artifacts within compatible PCRE2 build/runtime environments.
- **Risks:** Strict ABI compatibility requirements (version, pointer-size, code unit width, `PCRE2_SIZE`); malformed input handling is defensive but critical.
- **Study notes:** Encoder zeroes allocator/table/JIT fields for deterministic output; decoder installs current allocator and shared table block with refcount.

### `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_string_utils.c`
- **Purpose:** Width-agnostic string helpers replacing libc `strcmp/strncmp/strlen/strcpy` for `PCRE2_UCHAR` strings.
- **Key symbols/config:** `PRIV(strcmp)`, `PRIV(strcmp_c8)`, `PRIV(strncmp)`, `PRIV(strncmp_c8)`, `PRIV(strlen)`, `PRIV(strcpy_c8)`.
- **Dependencies:** `PCRE2_SPTR`, `PCRE2_UCHAR` abstractions.
- **Integration role:** Internal utility layer used by parser/name-table logic across code-unit widths.
- **Risks:** Compares code units, not locale-aware collation; behavior is intentionally byte/code-unit lexical.
- **Study notes:** Small but foundational; wrong assumptions here would cascade into name lookup and option parsing.

### `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_study.c`
- **Purpose:** Post-compile analysis to derive optimization metadata (start bitmap/first char and minimum match length).
- **Key symbols/config:** `find_minlength()`, `set_start_bits()`, `set_table_bit()`, `set_type_bits()`, `set_nottype_bits()`, `PRIV(study)`.
- **Dependencies:** Full opcode set, UCD/casing helpers, class encodings (`XCLASS/ECLASS`), compile tables (`cbits`, `fcc`).
- **Integration role:** Feeds matcher fast paths (`PCRE2_FIRSTSET`, `PCRE2_FIRSTMAPSET`, `minlength`) for performance.
- **Risks:** High maintenance surface: explicit opcode switches can go stale; recursion/complexity caps (1000) trade precision for safety.
- **Study notes:** Backreference minima caching (`MAX_CACHE_BACKREF`) and recursion detection are key to avoiding exponential analysis.

### `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_substitute.c`
- **Purpose:** Implements `pcre2_substitute()` including matching loop, replacement parsing, capture expansion, extended syntax, case transforms, and overflow accounting.
- **Key symbols/config:** `SUBSTITUTE_OPTIONS`, `find_text_end()`, `read_name_subst()`, `default_substitute_case_callout()`, `do_case_copy()`, many guarded copy macros.
- **Dependencies:** Matcher API (`pcre2_match`, `pcre2_next_match`), substring APIs, escape parser `PRIV(check_escape)`, optional callouts via match context.
- **Integration role:** High-level replace engine used by consumers wanting Perl-like replacement behavior and global substitution.
- **Risks:** Very stateful parser with nested replacements (`PTR_STACK_SIZE`), many edge cases (`\K`, unset/unknown groups, custom case callout), and overflow-sensitive arithmetic.
- **Study notes:** Strong defensive checks for reuse of external `match_data` (same code/subject/options/offset) prevent unsafe reuse.

### `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_substring.c`
- **Purpose:** Capture extraction APIs by name/number, length queries, bulk list extraction, and name-table scans.
- **Key symbols/config:** `pcre2_substring_*` family, `pcre2_substring_nametable_scan()`, `pcre2_substring_number_from_name()`.
- **Dependencies:** `match_data` (`rc`, `ovector`, `oveccount`, subject), compiled pattern name table layout (`name_entry_size`, `name_count`).
- **Integration role:** Public utility API for consumers to retrieve captures safely and consistently.
- **Risks:** Caller-visible error semantics depend on match mode; DFA mode intentionally rejects several helpers (`PCRE2_ERROR_DFA_UFUNC`).
- **Study notes:** Handles `\K` oddity by treating `left > right` capture as length 0; careful about unset captures and small ovectors.

### `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_tables.c`
- **Purpose:** Central shared tables: opcode lengths, whitespace lists, callout delimiters, UTF-8 decode/encode helpers, Unicode property maps, EBCDIC mappings.
- **Key symbols/config:** `PRIV(OP_lengths)`, `PRIV(utf8_table*)`, `PRIV(ucp_gentype)`, `PRIV(ucp_gbtable)`, inclusion of generated `pcre2_ucptables_inc.h`.
- **Dependencies:** Heavy compile-time feature gates (`SUPPORT_UNICODE`, `SUPPORT_JIT`, `EBCDIC`, `PCRE2_*` build modes).
- **Integration role:** Data backbone for compile/match/study/Unicode behavior throughout PCRE2.
- **Risks:** Build-configuration combinatorics are easy to break; table/value coupling with opcode/UCD logic must remain exact.
- **Study notes:** Grapheme break bit-table encodes “no-break” relationships; additional runtime logic still required for some rules.

### `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_ucp.h`
- **Purpose:** Auto-generated Unicode property/script enum definitions used across PCRE2.
- **Key symbols/config:** Enums for general categories, specific categories, boolean properties, bidi classes, grapheme break props, scripts; `ucp_Script_Count`.
- **Dependencies:** Generated from Unicode data by maintenance script; consumed by UCD tables and matching logic.
- **Integration role:** Type/value contract for Unicode-aware compilation and matching.
- **Risks:** Value ordering is not arbitrary; comments note dependency from `pcre2_auto_possess.c` (`catposstab`) on enum ordering.
- **Study notes:** Any Unicode-version upgrade requires regeneration plus validation of dependent assumptions, not manual edits.

