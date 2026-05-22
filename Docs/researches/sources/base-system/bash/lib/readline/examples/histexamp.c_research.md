# Research: sources/base-system/bash/lib/readline/examples/histexamp.c

## Purpose
Standalone example of GNU History library usage without Readline line editing.

## Important Symbols/Config
- Initializes history via `using_history()`.
- Expands history references with `history_expand(line, &expansion)`.
- Persists history with `write_history("history_file")` and `read_history("history_file")`.
- Enumerates entries via `history_list()` and timestamps via `history_get_time()`.
- Deletes entries using `remove_history(index)` and manually frees returned entry memory.

## Dependencies
- History library API (`readline/history.h`).
- Standard I/O (`fgets`, `printf`) loop.

## Integration Role
Demonstrates how applications can use history substitution and storage independently from `readline()`.

## Risks
- History file path is fixed (`history_file`) and relative.
- Manual memory management after `remove_history()` is easy to misuse in adapted code.
- Limited input buffer (`line[1024]`) may truncate long commands.

## Study Notes
- Good reference for implementing `!` expansion semantics and simple history CRUD behavior.
