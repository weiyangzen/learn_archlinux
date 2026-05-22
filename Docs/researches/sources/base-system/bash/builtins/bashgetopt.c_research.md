# Research: sources/base-system/bash/builtins/bashgetopt.c

Purpose: Internal option parser for builtins operating on `WORD_LIST` instead of `argv`.

Important symbols/config:
- Public state: `list_optarg`, `list_optflags`, `list_optopt`, `list_opttype`, `lcurrent`, `loptend`.
- Core APIs: `internal_getopt`, `reset_internal_getopt`.
- Option grammar extensions in optspec: `:` required arg, `;` optional arg, `#` numeric arg.

Dependencies:
- Uses shell helpers for validation/errors: `valid_number`, `sh_invalidopt`, `sh_needarg`, `sh_neednumarg`.
- Includes `common.h` for help-option handling macros.

Integration role:
- Shared parser used by nearly every builtin `.def` file in this group.
- Enables uniform handling of `--help`, `--`, and special `+option` form support.

Risks:
- Stateful globals make reentrancy/concurrency impossible (expected in shell execution model).
- Error behavior depends on correctly resetting parser state when changing lists.

Study notes:
- Understanding `loptend` is essential: most builtins treat it as canonical “post-options argument head”.
