# Research: sources/base-system/bash/lib/readline/examples/excallback.c

## Purpose
Demonstrates Readline callback interface (`rl_callback_*`) with an event loop and dynamic prompt switching.

## Important Symbols/Config
- `rl_callback_handler_install(get_prompt(), process_line)` installs non-blocking line handler.
- `rl_callback_read_char()` processes input when `select()` indicates readability.
- Custom function registration: `rl_add_defun("change-prompt", change_prompt, CTRL('t'))`.
- Prompt mutation: `rl_set_prompt(get_prompt())` toggles between two prompt strings.
- Terminal tuning via `termios`: disables `ICANON`, sets `VTIME=1` before loop; restores on exit.

## Dependencies
- POSIX: `select`, `termios`, `tcgetattr/tcsetattr`, `sleep`.
- Readline + History APIs.

## Integration Role
Reference for embedding Readline in external event loops (network clients, multiplexed I/O) without blocking on `readline()`.

## Risks
- Terminal-state handling is manual; missing restore paths can leave terminal misconfigured.
- Global mutable state (`prompt`, `term`) is not thread-safe.
- Uses `sprintf` into fixed buffer (`prompt_buf[40]`), safe here only because literal prompts are short.

## Study Notes
- Key lesson: callback mode does not automatically provide all terminal behavior expectations during long-running callbacks.
