# Research: sources/base-system/bash/lib/readline/examples/rltest.c

## Purpose
Basic interactive Readline test program with history recording and simple built-in commands.

## Important Symbols/Config
- Main loop repeatedly calls `readline("readline$ ")`.
- Adds non-empty lines to history via `add_history()`.
- Built-in controls:
  - `quit` ends loop.
  - `list` dumps entries from `history_list()`.
- Uses stderr with CRLF-style output (`\r\n`) for visible test behavior.

## Dependencies
- Readline/history APIs.
- Locale setup via `setlocale` when available.

## Integration Role
Serves as smoke-test harness for verifying baseline Readline + history functionality.

## Risks
- Terminates with exit code `1` on EOF, which may be interpreted as error in automation.
- Minimal command parser (`strcmp` checks) not extensible without refactor.

## Study Notes
- Fastest file to understand the minimal event model for blocking `readline()` usage.
