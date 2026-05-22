# Research: sources/base-system/bash/lib/readline/search.c

## Purpose
Implements non-incremental history search and prefix/substring history search commands for emacs/vi editing modes.

## Important Symbols / Config
- Search context and lifecycle: `_rl_nsearch_init`, `_rl_nsearch_dispatch`, `_rl_nsearch_dosearch`, `_rl_nsearch_cleanup`, `_rl_nsearch_sigcleanup`.
- Public commands: `rl_noninc_forward_search`, `rl_noninc_reverse_search`, `..._again`, `rl_history_search_forward/backward`, `rl_history_substr_search_forward/backward`.
- Core matcher: `noninc_search_from_pos(...)` using history library APIs.
- State globals: `_rl_nscxt`, `noninc_search_string`, `_rl_history_search_pos`.
- Callback path support under `READLINE_CALLBACKS`.

## Dependencies
- `readline.h`, `history.h`, `histlib.h`, `rlprivate.h`, `rldefs.h`, `rlmbutil.h`.

## Integration Role
Bridges interactive key-driven search UI with underlying history search primitives and line-buffer replacement logic.

## Risks
- Multiple mutable states (line buffer, history position, saved line/undo list) require strict cleanup to avoid corruption.
- Behavior differs in vi command mode (pattern mode flags), increasing edge-case complexity.

## Study Notes
- Search flow: read query into line buffer -> commit/reuse query -> search history -> swap matched history line into editing buffer.
- Active-region marking integrates with successful non-pattern matches.
