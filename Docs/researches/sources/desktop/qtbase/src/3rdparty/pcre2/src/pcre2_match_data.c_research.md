# Research: sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_match_data.c

Source group: `group-014033-c40a618d4a8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_match.c`

- **Purpose:** Core PCRE2 interpreter matcher. It executes compiled opcode streams against a subject, manages backtracking, captures, assertions, recursion, callouts, partial matching, and returns final match/nomatch/error results.
- **Important symbols/configuration:**
  - `PUBLIC_MATCH_OPTIONS` / `PUBLIC_JIT_MATCH_OPTIONS`: runtime option allowlists.
  - Internal return protocol: `MATCH_MATCH`, `MATCH_NOMATCH`, plus internal control returns like `MATCH_COMMIT`, `MATCH_SKIP_ARG`, `MATCH_THEN`.
  - Backtracking frame model: `heapframe`, `GF_*` group frame tags, `RMATCH`/`RRETURN` macros, `RETURN_SWITCH` + `RM1..RM224` label IDs.
  - Core helpers: `do_callout()`, `match_ref()` (backrefs incl. UTF/UCP caseless), `recurse_update_offsets()`.
  - Entry API: `pcre2_match()` orchestrates JIT attempt, UTF checks, frame allocation/reuse, bumpalong loop, and result packaging.
  - Compile-time feature gates: `SUPPORT_UNICODE`, `SUPPORT_WIDE_CHARS`, `SUPPORT_JIT`.
- **Dependencies:**
  - Heavy reliance on `pcre2_internal.h` macros/tables (`GETCHAR*`, `UCD_*`, `OP_*`, `PRIV(...)`, newline/ctype/case maps).
  - Calls into JIT path via `pcre2_jit_match()` when available.
  - Uses `pcre2_match_data` memory controller (`memctl`) for heapframe growth and optional subject copying.
- **Integration role:**
  - This is the main non-JIT execution engine used by public `pcre2_match()`.
  - Bridges compiled regex bytecode (`pcre2_code`/`pcre2_real_code`) with caller-visible `pcre2_match_data` outputs (`ovector`, mark, offsets, partial status).
  - Handles fallback from JIT and fragment-by-fragment processing for invalid UTF handling modes.
- **Risks / maintenance hotspots:**
  - **Control-flow fragility:** `RMx` enum and `RETURN_SWITCH` must stay in lockstep; easy to break during opcode edits.
  - **Pointer/UTF correctness:** many boundary-sensitive pointer moves (`BACKCHAR`, lookbehind reversal, CRLF handling, partial end checks).
  - **Complex semantic interactions:** recursion + backtracking verbs (`THEN/SKIP/COMMIT/PRUNE`), assertion behavior, `\K` restrictions.
  - **Performance cliffs:** backtracking explosion mitigated by `match_limit`, `match_limit_depth`, `heap_limit`, but patterns can still be expensive.
  - **Memory discipline:** dynamic heapframe resizing and `PCRE2_COPY_MATCHED_SUBJECT` ownership flags must remain consistent.
- **Study notes:**
  - Best reading order: `pcre2_match()` setup path -> `match()` frame engine -> `RETURN_SWITCH`.
  - Focus first on opcode families: character atoms/repeats, groups/assertions, backrefs, verbs.
  - Track state variables (`Feptr`, `Fecode`, `Foffset_top`, `Flast_group_offset`, `Fcurrent_recurse`) to understand correctness.

## `sources/desktop/qtbase/src/3rdparty/pcre2/src/pcre2_match_data.c`

- **Purpose:** Allocation/lifecycle/accessor utilities for `pcre2_match_data`.
- **Important symbols/configuration:**
  - `pcre2_match_data_create()`: allocates struct + `ovector`, clamps `oveccount` to `[1, UINT16_MAX]`.
  - `pcre2_match_data_create_from_pattern()`: sizes ovector as `top_bracket + 1`.
  - `pcre2_match_data_free()`: frees `heapframes`, copied subject (`PCRE2_MD_COPIED_SUBJECT`), then struct.
  - Accessors: `pcre2_get_mark`, `pcre2_get_ovector_pointer`, `pcre2_get_ovector_count`, `pcre2_get_startchar`, `pcre2_get_match_data_size`, `pcre2_get_match_data_heapframes_size`.
- **Dependencies:**
  - `pcre2_internal.h` types/layout (`pcre2_match_data`, `pcre2_real_code`, memory control helpers).
  - Assumes allocator interface is obtainable from `gcontext` or `code`.
- **Integration role:**
  - Provides public object lifecycle for results consumed/filled by `pcre2_match()` and `pcre2_jit_match()`.
  - Stores reusable interpreter working memory (`heapframes`) across calls for performance.
- **Risks / maintenance hotspots:**
  - `create_from_pattern()` relies on a layout assumption noted in comments (general context compatibility with code object memory control).
  - `oveccount` truncation to `uint16_t` max can surprise callers requesting very large vectors.
  - Correct flag handling for copied subject ownership is critical to avoid leaks/double-free.
- **Study notes:**
  - Small but central API surface; pair this file with `pcre2_match()`’s subject-copy and heapframe reuse paths for full lifecycle understanding.

