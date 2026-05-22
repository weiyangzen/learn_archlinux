# Research: sources/base-system/bash/builtins/getopts.def

## Purpose
Implements shell builtin `getopts`, which parses positional parameters/argument vectors and writes results into shell variables (`OPTIND`, `OPTARG`, caller name var).

## Important symbols and config
- Entry points: `getopts_builtin`, internal `dogetopts`.
- Reset hook for assignment to `OPTIND`: `getopts_reset(int newind)` resets `sh_optind` and `sh_badopt`.
- Silent-error mode when optstring starts with `:`.
- Error classification constants: `G_EOF`, `G_INVALID_OPT`, `G_ARG_MISSING`.
- Variable update helpers: `getopts_bind_variable`, `getopts_unbind_variable`.

## Dependencies
- Uses internal parser from `getopt.c`/`getopt.h` (`sh_getopt`, parser global state).
- Integrates with shell var table APIs (`bind_variable`, `unbind_variable_noref`, identifier validation).
- Reads either explicit argv, `dollar_vars`, or composed vector from `rest_of_args`.

## Integration role
Provides script-level option parsing semantics required by POSIX shell scripts; bridges shell positional parameter model into reusable parser state and variable side effects.

## Risks and edge cases
- Must preserve exact signaling differences between invalid option and missing argument; scripts rely on this.
- Uses temporary argv rewrites (`argv[0]=dollar_vars[0]`) for diagnostics; fragile if future code assumes immutable argv.
- `OPTIND` formatting is manual; very large values rely on fixed small buffer logic.

## Study notes
- Regression-test interactions with user-set `OPTERR=0`, leading-colon mode, and explicit ARG lists.
- Audit behavior when run in functions that mutate positional parameters mid-parse.
