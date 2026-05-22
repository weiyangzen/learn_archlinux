# Research: sources/base-system/bash/lib/readline/examples/Inputrc

## Purpose
Sample `inputrc` configuration demonstrating GNU Readline key bindings, conditional sections, and program-specific behavior.

## Important Symbols/Config
- Global binding: `"\C-x\C-r": re-read-init-file` for reloading settings.
- Terminal-specific conditionals: `$if TERM=xterm` remaps arrow key escape sequences.
- Program-specific conditionals: `$if Bash` adds shell helpers (`show-bash-version`, `shell-expand-line`) and function-key macros.
- App-specific example: `$if Ftp` defines `get/put` helpers and `yank-last-arg`.
- Uses `$endif` blocks to scope behavior.

## Dependencies
- Consumed by Readline-enabled apps (e.g., Bash, FTP clients with Readline support).
- Relies on Readline init-file parser syntax and command names.

## Integration Role
Acts as a reference config showing how the `rl_readline_name` and terminal name influence keymap selection. Complements example programs that set `rl_readline_name` (e.g., `FileMan`).

## Risks
- Escape sequence mismatches across terminals can break expected key behavior.
- Macro insertions may inject unintended text if reused blindly.
- Assumes legacy `xterm` keycodes; modern terminals may differ.

## Study Notes
- Good starter for testing conditional parsing behavior.
- Useful for learning difference between key bindings to functions vs. literal macro strings.
