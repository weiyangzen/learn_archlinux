# Research: `sources/base-system/bash/lib/readline/display.c`

## Purpose
This file is Readline's redisplay engine. It computes how prompt + edited buffer should appear on terminal lines, diffs visible vs desired state, and emits minimal terminal operations to keep screen and cursor synchronized.

## Important Symbols And Config
- Primary display API / state:
  - `rl_redisplay` (main renderer), `rl_redisplay_function` callback pointer
  - `rl_display_fixed`, `rl_display_prompt`
  - cursor/line trackers: `_rl_last_c_pos`, `_rl_last_v_pos`, `_rl_vis_botlin`
- Prompt expansion and invisibles:
  - `rl_expand_prompt`, `_rl_strip_prompt`, `_rl_reset_prompt`
  - internals: `expand_prompt`, `local_prompt*`, `prompt_visible_length`, `prompt_physical_chars`, `prompt_last_invisible`, `local_prompt_newlines`, `local_prompt_invis_chars`
- Display buffers:
  - dual `line_state` objects (`line_state_visible`, `line_state_invisible`)
  - content + face arrays (`visible_line`/`invisible_line`, `vis_face`/`inv_face`)
  - line break indexes (`vis_lbreaks`, `inv_lbreaks`)
- Diff/update primitives:
  - `update_line`, `_rl_move_cursor_relative`, `_rl_move_vert`
  - terminal ops wrappers: `_rl_clear_to_eol`, `_rl_clear_screen`, `open_some_spaces`, `delete_chars`
- Messaging/prompt save-restore:
  - `rl_message`, `rl_clear_message`, `rl_save_prompt`, `rl_restore_prompt`
- Compile-time branches:
  - `HANDLE_MULTIBYTE` (wide-char width accounting via `_rl_col_width`)
  - terminal capability macros (`_rl_term_*`) and platform branches (`__DJGPP__`, `__MSDOS__`).

## Dependencies
- Readline internals: `rldefs.h`, `rlmbutil.h`, `rlprivate.h`, `readline.h`, `history.h`.
- Terminal capability layer: `tcap.h`, `tputs`, capability strings (`cr`, clear, insert/delete char, up).
- Signal state interaction through Readline state flags and blocking (`_rl_block_sigint`).

## Integration Role
- Called continuously by editing commands to repaint line state after mutations.
- Couples prompt subsystem, key editing state, and terminal abstraction.
- Provides user-facing ephemeral UI (echo-area messages, mode strings, search prompts).
- Enforces consistency between logical buffer positions and terminal cursor positions across wraps, horizontal scrolling, invisible prompt escapes, and multibyte glyph widths.

## Risks / Maintenance Concerns
- Extremely stateful and performance-sensitive; small logic changes can cause cursor drift or visual corruption.
- Invisible prompt character handling is intricate and heuristic in places (many XXX comments).
- `_rl_last_c_pos` has mixed meaning (buffer index vs absolute display col) depending on multibyte mode; easy source of subtle bugs.
- Uses terminal capability fallbacks with many platform-specific paths; behavior varies by terminal and locale.
- Update/diff algorithm (`update_line`) has multiple `goto` and special-case branches; regression testing across prompt styles is necessary.

## Study Notes
- Read order: `rl_expand_prompt` -> `rl_redisplay` -> `update_line` -> `_rl_move_cursor_relative`.
- Prompt invisible spans (`\001`/`\002`) are central to correct color/control-sequence prompts.
- For bug triage, capture:
  1. prompt bytes + invisible ranges,
  2. locale and `MB_CUR_MAX`,
  3. terminal dimensions/capabilities,
  4. `_rl_horizontal_scroll_mode` and wrap line counts.
- The dual-buffer model is key: most behavior is reconciling `visible` and `invisible` lines cheaply.
