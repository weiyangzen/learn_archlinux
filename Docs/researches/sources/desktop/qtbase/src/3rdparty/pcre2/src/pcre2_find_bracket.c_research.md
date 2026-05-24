# Research: sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_find_bracket.c

Source group: `group-014030-3ec9d05f72a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_dfa_match.c`

- **Purpose:** Implements `pcre2_dfa_match()` and its engine `internal_dfa_match()`, a DFA-like alternative matcher (explicitly not fully Perl-compatible) that can enumerate/retain multiple match endpoints and supports restart/partial semantics.
- **Important symbols/configuration:** `PUBLIC_DFA_MATCH_OPTIONS`; state machinery via `stateblock` and `ADD_ACTIVE/ADD_NEW` macros; recursion workspace allocator via `RWS_anchor`, `more_workspace()`; callout adapter `do_callout_dfa()`; opcode helper tables `coptable`, `poptable`, `toptable1/2`; virtual opcode offsets (`OP_PROP_EXTRA`, etc.) for fast-path dispatch.
- **Dependencies:** Heavy dependence on `pcre2_internal.h` opcodes/macros/tables (`GET*`, newline macros, Unicode/UCD helpers, `PRIV(extuni)`, memctl hooks). Uses compiled pattern metadata (`first_codeunit`, `start_bitmap`, `minlength`, limits) and `pcre2_match_context`.
- **Integration role:** This is the DFA interpreter path (`match_data->matchedby = PCRE2_MATCHEDBY_DFA_INTERPRETER`), including bumpalong start optimization, UTF validation, callouts, recursion/assertion handling, and final `match_data` population/copy-subject behavior.
- **Risks:** Large opcode switch is correctness-sensitive; duplicate-state detection is O(n²) per active-set step (known perf bottleneck); state explosion/workspace overflow (`PCRE2_ERROR_DFA_WSSIZE`); recursion/heap limit behavior is subtle; unsupported items/conditions return DFA-specific errors; partial-newline and negative “delayed state” logic are easy regression points.
- **Study notes:** Trace control flow in this order: `pcre2_dfa_match()` setup/optimizations → `internal_dfa_match()` state loop → recursive branches (`ASSERT`, `COND`, `RECURSE`, `ONCE`, possessive groups) → partial/end-anchored postprocessing. Keep an opcode-format cheat sheet nearby.

## `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_error.c`

- **Purpose:** Central mapping of compile-time and match-time/UTF error codes to user-facing text via `pcre2_get_error_message()`.
- **Important symbols/configuration:** `compile_error_texts` and `match_error_texts` are packed NUL-delimited blobs (not pointer tables) to reduce shared-library relocations; compile errors keyed from `COMPILE_ERROR_BASE`.
- **Dependencies:** `pcre2_internal.h` constants/error codes; optional EBCDIC translation (`PRIV(ascii_to_ebcdic_1047)` path).
- **Integration role:** Public diagnostics API used across compile/match/substitute call paths to turn numeric codes into messages in code-unit-width-correct buffers.
- **Risks:** Error-code/table-order coupling is strict; adding/removing codes without synchronized ordering breaks messages. Buffer truncation returns `PCRE2_ERROR_NOMEMORY` but still writes a terminated partial string, so callers must treat return code as authoritative.
- **Study notes:** When reviewing new error codes, validate three things together: numeric definitions, insertion point in packed text blob, and tests that assert expected message strings.

## `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_extuni.c`

- **Purpose:** Implements internal `PRIV(extuni)` for matching one Unicode extended grapheme cluster (`\X`) and optionally reporting additional-character count.
- **Important symbols/configuration:** Guarded by `SUPPORT_UNICODE`; dummy stub when Unicode is disabled. Core logic uses `UCD_GRAPHBREAK`, `PRIV(ucp_gbtable)`, `was_ep_ZWJ`, and Regional Indicator parity handling.
- **Dependencies:** Unicode data tables/macros from `pcre2_internal.h` (`GETCHARLEN`, `BACKCHAR`, grapheme-break enums/tables).
- **Integration role:** Shared utility used by both interpreter engines (`pcre2_match()` and `pcre2_dfa_match()`); comments note equivalent logic is duplicated in JIT helpers and must stay behaviorally aligned.
- **Risks:** Interpreter/JIT divergence risk if this logic changes without synchronized JIT updates; RI backward scan has local linear cost over preceding RI run; behavior depends on Unicode table/version consistency.
- **Study notes:** Compare against UAX #29 grapheme cluster boundary rules when debugging; especially ZWJ + Extended_Pictographic and RI pairing branches.

## `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_find_bracket.c`

- **Purpose:** Implements `PRIV(find_bracket)` to scan compiled opcode stream and locate either a specific capturing bracket number or (for negative `number`) a lookbehind reverse opcode.
- **Important symbols/configuration:** Handles variable-size opcodes (`OP_XCLASS`, `OP_ECLASS`, `OP_CALLOUT_STR`), capture opcodes (`OP_CBRA` family), and repeat/type opcodes with extra property payload; uses `PRIV(OP_lengths)` as primary stride table.
- **Dependencies:** Compiled opcode format contracts from `pcre2_internal.h`, including UTF extra-length encoding helpers (`HAS_EXTRALEN`, `GET_EXTRALEN`) under `MAYBE_UTF_MULTI`.
- **Integration role:** Utility used by compile/study phases (explicitly noted for `pcre2_compile.c` and `pcre2_study.c`, e.g., minimum-length analysis and bracket lookup).
- **Risks:** Highly sensitive to opcode layout evolution; any new opcode or payload-width change not reflected here can misalign scanning and yield incorrect pointers/NULL.
- **Study notes:** Treat this as a bytecode walker: when adding/changing opcodes, update both `OP_lengths` and this walker’s special-case branches together.

