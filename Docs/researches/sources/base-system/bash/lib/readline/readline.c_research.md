# Research: sources/base-system/bash/lib/readline/readline.c

## Purpose
Core Readline runtime: initialization, input loop, key dispatch, callback-mode flow, prompt/line state lifecycle.

## Important Symbols / Config
- Public entrypoints: `readline`, `rl_initialize`, `rl_set_prompt`, `rl_save_state`, `rl_restore_state`.
- Internal loop stack: `readline_internal_setup` -> `readline_internal_charloop` -> `readline_internal_teardown`.
- Dispatch engine: `_rl_dispatch`, `_rl_dispatch_subseq`, `_rl_subseq_result` (supports multikey maps/macros/meta translation).
- Global state surfaces: `rl_readline_state`, `rl_point/rl_end/rl_mark`, `rl_done`, `rl_pending_input`, `rl_executing_keyseq`.
- Config gates: `READLINE_CALLBACKS`, `VI_MODE`, `HANDLE_SIGNALS`, `HANDLE_MULTIBYTE`, `COLOR_SUPPORT`.
- Startup binding helpers: `bind_arrow_keys*`, `bind_bracketed_paste_prefix`.

## Dependencies
- Internal modules: input, display, terminal, history, signals, completion, macro/keymap subsystems.
- Headers: `readline.h`, `history.h`, `rlprivate.h`, `rldefs.h`, `rlmbutil.h`, `rlshell.h`, `posixjmp.h`.

## Integration Role
This is the orchestration center; almost every other readline component plugs into this file through hooks, globals, or callbacks.

## Risks
- Heavy global mutable state makes reentrancy and embedding behavior delicate.
- Non-local jumps (`setjmp/sigsetjmp`) plus callbacks/signals create complex control-flow edges.
- Key-sequence recursion emulation in callback mode (`_rl_keyseq_cxt`) is subtle and error-prone.

## Study Notes
- Track `RL_STATE_*` transitions while reading this file; they explain many cross-module behaviors.
- Initialization order matters: terminal IO -> keymaps -> init file -> mode keymap selection -> optional color parse.
