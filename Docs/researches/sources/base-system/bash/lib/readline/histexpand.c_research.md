# histexpand.c Research

## Purpose
Implements history expansion grammar (`!`, `!!`, `!n`, `!?pat?`, word designators, and modifiers like `:s`, `:p`, `:q`) and shell-like token slicing for GNU History.

## Important Symbols / Config
- Expansion controls (exported globals):
  - `history_expansion_char`, `history_subst_char`, `history_comment_char`
  - `history_no_expand_chars`, `history_quotes_inhibit_expansion`
  - `history_word_delimiters`, `history_inhibit_expansion_function`, `history_quoting_state`
- Stateful substitution memory:
  - `subst_lhs/subst_rhs` and lengths
  - `search_string/search_match` for repeated `!?...` and `%`/`:&` behavior.
- Core APIs:
  - `history_expand()`
  - `get_history_event()`
  - `history_arg_extract()`
  - `history_tokenize()`
- Internal workhorse: `history_expand_internal()`.

## Dependencies
- History search/query APIs (`history_get`, `_hs_history_search`, `current_history`, etc.).
- Shell helpers from `rlshell.h` (e.g., quoting support).
- Multibyte helpers from `rlmbutil.h` for safe index/char operations.

## Integration Role
- Sits between user-entered line editing and final command execution, rewriting lines according to csh-style history syntax.
- Supports higher-level features used by yank/argument extraction commands via tokenizer reuse.

## Risks
- Complex parser state machine (quoting, delimiters, modifiers) is regression-prone.
- Uses mutable static state across calls (`subst_*`, `search_*`), which is not thread-safe.
- Behavior depends on locale/multibyte settings; edge cases around invalid byte sequences require careful testing.

## Study Notes
- Quick-substitution (`^old^new^`) is rewritten into `!!:s...` internally.
- Modifier handling includes path transforms (`:h`, `:t`, `:r`, `:e`) and global/wordwise substitution controls (`g`, `a`, `G`).
- `history_tokenize_internal()` mirrors shell-like splitting and is reused by several history utilities.
