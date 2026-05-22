# Research: sources/base-system/bash/lib/readline/examples/fileman.c

## Purpose
Interactive mini file manager showcasing Readline command parsing, completion hooks, and command dispatch.

## Important Symbols/Config
- Command table `commands[]` maps names to `rl_icpfunc_t *func` plus docs.
- Core parser: `execute_line()` isolates command token and argument, then dispatches via `find_command()`.
- Completion integration:
  - `rl_readline_name = "FileMan"` enables program-specific `.inputrc` sections.
  - `rl_attempted_completion_function = fileman_completion`.
  - `command_generator()` feeds command-name completions for first token.
- Built-ins: `cd`, `help`, `list`, `pwd`, `quit`, `stat`, `view`; `rename/delete` intentionally disabled via `too_dangerous()`.

## Dependencies
- Readline/history APIs (`readline`, `add_history`, completion APIs).
- POSIX/filesystem APIs (`stat`, `chdir`, `getcwd`, `ctime`).
- Shell command execution via `system()` for `list`/`view`.

## Integration Role
Primary end-to-end Readline sample: line editing, history, custom completion, and command framework in one program.

## Risks
- Command injection surface: `com_list`/`com_view` interpolate user args into `system()` command strings.
- Fixed buffer `syscom[1024]` with truncated command risk (less severe due to `snprintf`, but behavior may surprise users).
- No privilege/sandbox controls; intentionally educational, not hardened.

## Study Notes
- Strong template for custom REPL command dispatch plus completion.
- Demonstrates clean separation between tokenizer, command lookup, and command implementation.
