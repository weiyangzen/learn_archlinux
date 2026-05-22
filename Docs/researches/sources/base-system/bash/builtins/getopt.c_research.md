# Research: sources/base-system/bash/builtins/getopt.c

## Purpose
Provides Bash-internal option parser `sh_getopt` used by builtins and by `getopts` implementation, independent from system `getopt`.

## Important symbols and config
- Public state vars: `sh_optarg`, `sh_optind`, `sh_opterr`, `sh_optopt`, `sh_badopt`.
- Internal scan state: `sh_curopt`, `nextchar`, `sh_charindex`.
- Primary API: `int sh_getopt(int argc, char *const *argv, const char *optstring)`.
- State snapshot API for nested parsing/interruption:
  - `sh_getopt_save_istate`, `sh_getopt_restore_istate`
  - `sh_getopt_restore_state(char **argv)`.
- Error message format macros `BADOPT` and `NEEDARG` align with POSIX style.

## Dependencies
- Uses shell i18n/error conventions (`bashintl`, `_()` messages).
- Allocators from `memalloc.h` for state structs.

## Integration role
Foundational parser for nearly all builtin option handling; enables consistent semantics (including `--`, clustered short options, colon-required args) across internal commands.

## Risks and edge cases
- Global mutable state means non-reentrant behavior unless callers correctly save/restore around recursive parsing.
- `nextchar` pointer restoration depends on original argv storage stability.
- Distinguishing missing-arg (`sh_optarg=""`) vs invalid option (`sh_optarg==NULL`) is subtle but required by `getopts`.

## Study notes
- Review every caller that interleaves parsing and word list mutation.
- Validate compliance with POSIX requirement around initial `OPTIND` behavior (`sh_optind` comment notes divergence history).
