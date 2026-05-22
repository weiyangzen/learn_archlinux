# Research: `sources/base-system/bash/lib/readline/complete.c`

## Purpose
This file is Readline's core completion engine. It drives completion invocation (`TAB`, list, insert-all, menu complete), computes match sets, handles quoting/dequoting, applies filename-specific behavior, and optionally renders completion lists.

## Important Symbols And Config
- Completion behavior globals:
  - `_rl_complete_show_all`, `_rl_complete_show_unmodified`
  - `_rl_complete_mark_directories`, `_rl_complete_mark_symlink_dirs`
  - `_rl_completion_case_fold`, `_rl_completion_case_map`
  - `_rl_match_hidden_files`, `_rl_skip_completed_text`, `_rl_menu_complete_prefix_first`
  - `_rl_completion_prefix_display_length`, `_rl_completion_columns`, `_rl_page_completions`
- Public completion hooks and callbacks:
  - `rl_attempted_completion_function`
  - `rl_completion_entry_function`, `rl_menu_completion_entry_function`
  - `rl_completion_display_matches_hook`
  - `rl_directory_completion_hook`, `rl_directory_rewrite_hook`
  - `rl_filename_rewrite_hook`, `rl_completion_rewrite_hook`, `rl_filename_stat_hook`
  - `rl_ignore_some_completions_function`
  - `rl_filename_quoting_function`, `rl_filename_dequoting_function`, `rl_char_is_quoted_p`
- Core exported entry points:
  - `rl_complete`, `rl_possible_completions`, `rl_insert_completions`
  - `rl_complete_internal`
  - `rl_completion_matches`
  - `rl_filename_completion_function`, `rl_username_completion_function`
  - `rl_menu_complete`, `rl_backward_menu_complete`, `rl_old_menu_complete`
  - `rl_export_completions`
- Compile-time feature branches:
  - `COLOR_SUPPORT` (`_rl_colored_stats`, `_rl_colored_completion_prefix`)
  - `VISIBLE_STATS` (`rl_visible_stats` and file-type suffix markers)
  - `HANDLE_MULTIBYTE` (prefix computation, widths, comparisons)
  - platform branches for DOS/Windows/Cygwin and symlink/lstat support.

## Dependencies
- Internal Readline layers: `readline.h`, `rlprivate.h`, `rlmbutil.h`, `xmalloc.h`.
- Filesystem and directory APIs: `opendir/readdir/closedir`, `stat/lstat`, `access`, tilde expansion.
- Display/terminal path via `rl_outstream`, `_rl_move_vert`, `rl_forced_update_display`, pager prompts.
- Signal integration via `RL_SIG_RECEIVED`, cleanup callback `_rl_sigcleanup`.

## Integration Role
- Central coordinator between keymaps and completion generators:
  - keymaps invoke completion commands (`rl_complete`, `rl_menu_complete`, etc.).
  - this file calls app-provided completion hooks and fallback filename completion.
- Produces both buffer edits and UI output:
  - inserts text into `rl_line_buffer` with quoting and append semantics.
  - renders candidate lists with column layout, color/stats, paging, and query threshold.
- Implements protocol bridge for external completion consumers via `rl_export_completions`.

## Risks / Maintenance Concerns
- Heavy global mutable state and static function state (not reentrant/thread-safe).
- Hook contracts are powerful but fragile: ownership/allocated-memory expectations are strict.
- Quoting and dequoting flow is subtle; regressions can cause double quotes, wrong suffixes, or bad comparisons.
- Multibyte and case-fold/case-map paths are complex; behavior can diverge by locale/platform.
- Signal interruption path must preserve cleanup invariants (`matches`, saved line, display state).

## Study Notes
- `rl_complete_internal()` is the key dispatcher; read it first for end-to-end behavior.
- The match pipeline is:
  1. find completion word (`_rl_find_completion_word`),
  2. generate (`gen_completion_matches`),
  3. normalize (`postprocess_matches`),
  4. apply (`insert_match`/`append_to_match`) and optionally display.
- `rl_filename_completion_function()` is stateful across calls (`state` argument protocol), making it the best place to study generator semantics.
- Menu completion logic duplicates part of `rl_complete_internal`; consolidation opportunity exists but must preserve UI behavior.
