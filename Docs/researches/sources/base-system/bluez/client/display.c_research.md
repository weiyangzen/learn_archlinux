# display.c research

## Purpose
Provides readline-safe printing, hex dump formatting, and temporary prompt override/release helpers for interactive shell flows.

## Important symbols and config
- Output helpers:
  - `rl_printf` preserves current editable input line while printing async output.
  - `rl_hexdump` prints 16-byte rows with ASCII gutter.
- Prompt helpers:
  - `rl_prompt_input(label, msg, func, user_data)` stores previous prompt state.
  - `rl_release_prompt(input)` restores state then dispatches saved callback.
- Internal saved state: `saved_prompt`, `saved_point`, `saved_func`, `saved_user_data`.

## Dependencies
- GNU readline APIs.
- Color constants from `display.h`.

## Integration role
Foundation utility used by interactive modules (agent/gatt/etc.) to avoid prompt corruption during asynchronous events.

## Risks and caveats
- Single saved prompt state; nested prompt requests are ignored (`if (saved_prompt) return`).
- Callback is called unconditionally on release; caller must ensure valid function/user data.

## Study notes
- This module is key to clean UX in bt-shell when DBus callbacks print while user is typing.
