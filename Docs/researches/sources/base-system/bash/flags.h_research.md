# Research: sources/base-system/bash/flags.h

## Purpose
Declares shell flag constants, global option variables, and the API for flag lookup/mutation/state capture.

## Important symbols/config
- Control constants: `FLAG_ON ('-')`, `FLAG_OFF ('+')`, `FLAG_ERROR`, `FLAG_UNKNOWN`.
- `struct flags_alist` and `shell_flags[]` declaration.
- Global flag externs covering POSIX and Bash-specific options.
- APIs: `find_flag`, `change_flag`, `which_set_flags`, `get_current_flags`, `set_current_flags`, `reset_shell_flags`, `initialize_flags`.
- `optflags[]`: exported list of recognized short options.

## Dependencies
- Minimal dependency (`stdc.h`), but referenced symbols are owned primarily by `flags.c` and consumed shell-wide.

## Integration role
Header-level schema for any component that needs to inspect or manipulate shell option state.

## Risks
- Large extern surface encourages direct writes; bypassing `change_flag` can skip required side effects.

## Study notes
Prefer using `change_flag` for semantic correctness; raw variable writes should be reserved for initialization/restore logic.
