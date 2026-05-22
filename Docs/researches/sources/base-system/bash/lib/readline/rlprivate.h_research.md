# Research: sources/base-system/bash/lib/readline/rlprivate.h

## Purpose
Internal-only shared interface for readline modules: private structs, macros, pseudo-global variables, and internal function declarations.

## Important Symbols / Config
- Convenience predicates/macros: `EMACS_MODE`, `VI_COMMAND_MODE`, `RL_CHECK_SIGNALS`, etc.
- Internal context structs: `_rl_search_cxt`, `_rl_readstr_cxt`, `_rl_keyseq_cxt`, `_rl_vimotion_cxt`, `_rl_cmd`.
- Search/read flags: `RL_SEARCH_*`, `SF_*`, `READSTR_*`, `KSEQ_*`, `VMSTATE_*`.
- Extern declarations for nearly all internal subsystems (`_rl_*` symbols).
- Bracketed paste constants: `BRACK_PASTE_*`.

## Dependencies
- Includes `rlconf.h`, `rlstdc.h`, `posixjmp.h`, `rlmbutil.h`.

## Integration Role
Acts as the internal ABI between C files in `lib/readline`; without it, cross-module linkage is fragmented.

## Risks
- Very broad surface area; accidental external use by consumers creates fragile coupling.
- Global mutable internals increase side-effect complexity during refactors.

## Study Notes
- Treat as internal map of module responsibilities; useful for tracing symbol ownership quickly.
