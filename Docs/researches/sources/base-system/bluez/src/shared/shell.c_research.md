# shell.c Research

## Purpose
Implements BlueZ interactive/non-interactive command shell framework: menu dispatch, readline completion, script execution, prompt management, command queueing, and process lifecycle.

## Important Symbols and Config
- Global runtime state: static `data` struct (mode, argv, menu, queue, prompts, envs, inputs, timeout, monitor).
- Built-in commands in `default_menu`: `back`, `menu`, `version`, `quit/exit`, `help`, `export`, `script`.
- Parsing and dispatch: `bt_shell_exec()` -> `shell_exec()` -> `menu_exec()` / `submenu_exec()`.
- Prompt workflow: `bt_shell_prompt_input()`, `bt_shell_release_prompt()`, queued deferred prompts.
- Input handling: readline callback (`rl_handler`), external fd input (`bt_shell_attach`, `input_read`, `input_hup`), script ingestion (`bt_shell_input_attach`).
- Completion pipeline: `cmd_generator`, `menu_completion`, `args_completion`, `shell_completion`.
- Modes: `MODE_INTERACTIVE` vs `MODE_NON_INTERACTIVE`; timeout-driven quit in non-interactive mode.

## Dependencies
- `readline`/history, `wordexp`, getopt long options.
- BlueZ shared modules: `mainloop`, `timeout`, `io`, `queue`, `util`, `log`.
- POSIX I/O/signals (`open`, `getline`, signal handling via mainloop).

## Integration Role
Core CLI substrate used by BlueZ client tools. It provides reusable menu registration and command execution semantics independent of Bluetooth profile specifics.

## Risks and Edge Cases
- Heavy global mutable state means reentrancy is not supported.
- Uses `wordexp`; although `WRDE_NOCMD` is default, a `WRDE_CMDSUB` fallback path retries with relaxed flags.
- Prompt/queue interactions are subtle; misordered callback use can stall queued commands.
- Environment values are raw pointers (`void *`), ownership/lifetime is caller-defined.

## Study Notes
- Non-interactive flow is robust: each command may call `bt_shell_noninteractive_quit()` to continue queue or terminate.
- Readline prompt coloring correctly wraps ANSI control bytes with ignore markers (`\001`/`\002`).
