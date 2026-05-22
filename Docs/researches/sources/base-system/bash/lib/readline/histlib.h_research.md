# histlib.h Research

## Purpose
Internal History-library header defining utility macros, internal error/flag constants, and cross-module private function declarations.

## Important Symbols / Config
- String/test helpers: `STREQ`, `STREQN`, `member`, `whitespace`, digit macros.
- Fallback compatibility: local `strcasecmp/strncasecmp` definitions when unavailable.
- Error constants for expansion: `EVENT_NOT_FOUND`, `BAD_WORD_SPEC`, `SUBST_FAILED`, etc.
- Search mode flags: `ANCHORED_SEARCH`, `PATTERN_SEARCH`, `CASEFOLD_SEARCH`.
- Write mode flags: `HISTORY_APPEND`, `HISTORY_OVERWRITE`.
- Private externs for inter-file coupling (`_hs_history_search`, `_hs_replace_history_data`, `_hs_append_history_line`, ...).

## Dependencies
- Standard string headers; `xmalloc`-style `savestring` macro expectation.
- `histdata_t` and related types coming from public `history.h` context.

## Integration Role
- Acts as the “private ABI” between `history.c`, `histsearch.c`, `histfile.c`, and `histexpand.c`.
- Centralizes macro semantics so behavior is consistent across modules.

## Risks
- Macro-heavy design can obscure side effects and debugging context.
- Compatibility fallbacks (e.g., `strcasecmp -> strcmp`) reduce functionality on constrained platforms.

## Study Notes
- Critical for understanding cross-file function visibility and internal-only contracts not present in `history.h`.
