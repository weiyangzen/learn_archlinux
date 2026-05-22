# Research: sources/base-system/bash/tests/misc/read-nchars.tests

## Purpose
Interactive test for `read -n` character-count behavior with and without Readline (`-e`).

## Important symbols and config
- `read -n 3 -p ... xyz`: raw tty read of exactly three chars.
- `read -p ... -e -n 3 abc`: Readline-enabled read with same char limit.
- Comment documents newline difference when using Readline.

## Dependencies
- Interactive terminal/tty.
- Bash `read` builtin with Readline support for `-e` branch.

## Integration role
Validates user-input edge behavior in interactive mode, especially prompt/newline handling.

## Risks
- Non-automatable in headless CI without pseudo-tty scripting.
- Output formatting differences may vary across terminal/readline configurations.

## Study notes
Script intentionally separates tty mode from Readline mode to capture behavioral contrast in one file.
