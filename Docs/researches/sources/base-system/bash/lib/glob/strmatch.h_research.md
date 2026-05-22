# Research: sources/base-system/bash/lib/glob/strmatch.h

## Purpose
`strmatch.h` defines the pattern-matching flag contract and function prototypes for Bash’s internal fnmatch-like engine.

## Important symbols/config
- Core flags:
- `FNM_PATHNAME`, `FNM_NOESCAPE`, `FNM_PERIOD`.
- Extended flags:
- `FNM_LEADING_DIR`, `FNM_CASEFOLD`, `FNM_EXTMATCH`, `FNM_FIRSTCHAR`, `FNM_DOTDOT`.
- Return constant: `FNM_NOMATCH` (`1`).
- Prototypes: `strmatch(...)`, and `wcsmatch(...)` under `HANDLE_MULTIBYTE`.
- Undefines potentially pre-existing system macros first to avoid collisions.

## Dependencies
- Includes `config.h` and `stdc.h` portability layers.
- Consumed by `strmatch.c`, `smatch.c`, and indirectly by globbing code.

## Integration role
- Single source of truth for matcher behavior bits passed throughout glob and shell pattern matching flows.
- Ensures Bash matcher flags are available even when libc `fnmatch.h` differs.

## Risks
- Divergence from system `fnmatch` constants can confuse mixed-code integrations.
- Adding flags requires strict auditing of all matcher branches to avoid silent no-op behavior.

## Study notes
- `FNM_DOTDOT` is Bash-specific and central to explicit `.`/`..` handling policy.
- `FNM_EXTMATCH` gates ksh-style extglob semantics in the shared matcher core.
