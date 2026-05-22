# Research: sources/base-system/bash/builtins/getopt.h

## Purpose
Declares Bash-private getopt interface and parser state contract shared across builtins.

## Important symbols and config
- Extern parser variables: `sh_optarg`, `sh_optind`, `sh_opterr`, `sh_optopt`, `sh_badopt`.
- Parser function: `sh_getopt(...)`.
- Serializable state struct: `sh_getopt_state_t` (`gs_optarg`, `gs_optind`, `gs_curopt`, `gs_nextchar`, `gs_charindex`, `gs_flags`).
- State lifecycle APIs: alloc/dispose/save/restore and `sh_getopt_restore_state`.

## Dependencies
- Includes `stdc.h` for portability prototypes/macros.
- Bound to implementation in `getopt.c`; not ABI-stable outside Bash internals.

## Integration role
Defines uniform option-parsing ABI inside Bash source tree; critical for builtins that need resumable parsing or parser-state isolation.

## Risks and edge cases
- Header exposes internals (`gs_nextchar` raw pointer), so misuse can create invalid restored parser position.
- External code treating it as GNU libc `getopt.h` replacement would be incorrect.

## Study notes
- Keep this header coupled with `getopt.c`; field changes require all save/restore users audit.
