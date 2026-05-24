# Research: sources/base-system/glibc/posix/regex_internal.h

Source group: `group-002547-d3394328aa07`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/posix/regcomp.c`
- **Purpose:** Implements regex compilation for GNU and POSIX entry points (`re_compile_pattern`, `regcomp`), error text mapping (`regerror`), fastmap generation, and cleanup (`regfree`).
- **Key symbols/pipeline:** `re_compile_internal` drives `init_dfa -> parse -> analyze -> create_initial_state`; parser family (`parse_*`, `peek_token*`, bracket/class builders) builds a syntax tree, then NFA/DFA prep passes (`calc_first`, `calc_next`, `link_nfa_nodes`, `calc_eclosure`, `calc_inveclosure`).
- **Configuration knobs:** Heavily controlled by `reg_syntax_t` bits and POSIX `cflags`; compile-time branches on `RE_ENABLE_I18N` and `_LIBC` alter collation, multibyte, and locale behavior.
- **Dependencies:** Uses internal types/utilities from `regex_internal.h/.c` (`re_string_*`, node sets, DFA state acquisition) plus locale/wctype/glibc collation helpers.
- **Integration role:** Produces `re_dfa_t` plus fastmap/subexpression metadata consumed by `regexec` runtime matching.
- **Risks/study notes:** Complex memory/error unwinding paths, locale-dependent bracket/collation semantics, and potential compile-time blowups from duplication operators (`{n,m}`, `*`, alternation). Start study from `re_compile_internal` and then trace parser + `analyze`.

## `sources/base-system/glibc/posix/regex.c`
- **Purpose:** Aggregation translation unit for the regex engine; provides namespace remapping and pulls in implementation files.
- **Key symbols/config:** `_LIBC` macro remaps public names to internal `__*` symbols; directly includes `regex_internal.c`, `regcomp.c`, `regexec.c`.
- **Dependencies:** `regex.h`, `regex_internal.h`, glibc locale headers, and optional shlib compatibility headers.
- **Integration role:** Central build glue that turns split sources into one compiled engine with libc symbol policy.
- **ABI note:** Keeps legacy `re_max_failures` compatibility symbol for old glibc ranges.
- **Risks/study notes:** Inclusion-based build model is sensitive to macro ordering/flags; this file is the best place to understand symbol visibility and libc-vs-standalone behavior.

## `sources/base-system/glibc/posix/regex.h`
- **Purpose:** Public API/ABI contract for GNU+POSIX regex: syntax flags, compile/exec flags, error codes, core structs, and function declarations.
- **Key symbols:** `reg_syntax_t` bitmask family (`RE_*`), predefined syntaxes (`RE_SYNTAX_*`), POSIX flags (`REG_EXTENDED`, `REG_ICASE`, etc.), `reg_errcode_t`, `regex_t` (`re_pattern_buffer`), `regmatch_t`.
- **Configuration:** `_GNU_SOURCE` enables GNU extensions; `_REGEX_LARGE_OFFSETS` switches wider internal size/index types; conditional restrict/access attributes tune portability and diagnostics.
- **Dependencies:** Basic system types (`sys/types.h`) plus compiler feature detection.
- **Integration role:** Defines stable interface used by callers and expected by `regcomp.c` error-code ordering (explicitly coupled).
- **Risks/study notes:** Bit-level syntax semantics are subtle; changing error enum order or struct layout can break ABI/behavior.

## `sources/base-system/glibc/posix/regex_internal.c`
- **Purpose:** Core internal utilities: string normalization buffers, multibyte/casefold handling, node-set math, DFA node/state allocation and registration.
- **Key symbols:** `re_string_construct/reconstruct`, `build_wcs_upper_buffer`, `re_node_set_*` family, `re_dfa_add_node`, `re_acquire_state*`, `create_ci_newstate`, `create_cd_newstate`, `register_state`.
- **Configuration:** `RE_ENABLE_I18N` paths add wide-char/offets/mbstate logic; behavior changes with translation tables and locale case mapping.
- **Dependencies:** Internal structs/macros from `regex_internal.h`; libc/glibc helpers for multibyte conversion.
- **Integration role:** Shared engine substrate called by both compile side (`regcomp.c`) and execute side (`regexec.c`).
- **Risks/study notes:** High index/offset complexity, especially when case folding changes byte length; set merges/realloc paths are performance- and correctness-critical.

## `sources/base-system/glibc/posix/regex_internal.h`
- **Purpose:** Private engine definitions: data structures, enums, macros, portability shims, bitset helpers, locking abstraction.
- **Key symbols:** `re_token_type_t`, `re_token_t`, `re_node_set`, `re_string_t`, `re_dfastate_t`, `re_dfa_t`, context/constraint macros (`WORD_*`, `NOT_SATISFY_*`), bitset operations.
- **Configuration surface:** Conditional threading locks (`_LIBC`, gnulib pthread/lock variants), i18n enablement (`RE_ENABLE_I18N`), gettext wiring, ASCII assumptions (`isascii` handling).
- **Dependencies:** Locale, wchar/wctype, intprops/verify, optional gnulib components.
- **Integration role:** Contract layer shared across `regex_internal.c`, `regcomp.c`, and `regexec.c`.
- **Risks/study notes:** Macro-heavy and feature-matrix-heavy; behavior depends strongly on build environment (threading model, locale, libc vs standalone).

## `sources/base-system/glibc/posix/regexbug1.c`
- **Purpose:** Small regression test program for regex matching behavior.
- **Key symbols:** Uses `re_set_syntax(RE_DEBUG)`, `regcomp`, `regexec`, `regerror`, `regfree`.
- **Test cases:** Validates that `"002"` matches both `0*[0-9][0-9]` and `[0a]*[0-9][0-9]`.
- **Dependencies:** Standard regex API plus glibc `error()` helper.
- **Integration role:** Sanity/regression coverage in the regex test suite.
- **Risks/study notes:** Narrow coverage and fixed inputs; useful as a minimal repro pattern for debugging parser/matcher regressions.

