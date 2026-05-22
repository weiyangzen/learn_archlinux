# Research: sources/base-system/bash/builtins/bashgetopt.h

Purpose: Public declarations/constants for builtin-local getopt engine.

Important symbols/config:
- Constants: `GETOPT_EOF = -1`, `GETOPT_HELP = -99`.
- Extern parser state variables (`list_optarg`, `list_optflags`, `list_optopt`, `list_opttype`, `lcurrent`, `loptend`).
- Function declarations for `internal_getopt` and `reset_internal_getopt`.

Dependencies:
- Depends on shell `WORD_LIST` type and `stdc.h`.

Integration role:
- Shared include contract used by all builtin implementations that parse options.
- Bridges `bashgetopt.c` state into `.def`-generated compilation units.

Risks:
- Global parser state leaks between calls if `reset_internal_getopt()` discipline is violated.

Study notes:
- This header plus `common.h`’s `CASE_HELPOPT` macro define the standard builtin option-handling idiom.
