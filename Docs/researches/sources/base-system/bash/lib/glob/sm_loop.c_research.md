# Research: sources/base-system/bash/lib/glob/sm_loop.c

## Purpose
`sm_loop.c` is the core pattern-matching engine template used to implement Bash’s `strmatch` behavior (including extglob). It performs recursive matching with support for POSIX filename rules and optional pathname semantics.

## Important symbols/config
- Entry macro/function (`FCT`) delegates to `GMATCH`.
- `GMATCH` handles tokens: literal, `?`, `*`, `[ ... ]`, escape handling, and `FNM_*` rules (`PATHNAME`, `PERIOD`, `DOTDOT`, `NOESCAPE`, `LEADING_DIR`).
- Bracket subsystem:
- `PARSE_SUBBRACKET` for `[.sym.]`, `[=eq=]`, `[:class:]` scanning.
- `BRACKMATCH` for class/range/equivalence evaluation with negation support.
- Extglob subsystem (if enabled): `PATSCAN`, `STRCOMPARE`, `EXTMATCH` for `?()`, `*()`, `+()`, `@()`, `!()`.

## Dependencies
- Strong macro parameterization from `smatch.c` for char types, folding, collation functions, char-class predicates, and helper names.
- Uses global interrupt flags and recursion depth context managed by caller.

## Integration role
- Shared algorithm body compiled twice (single-byte and wide-char), forming the operational matcher used by `xstrmatch` and glob expansion decisions.
- Central semantics source for Bash-compatible wildcard behavior.

## Risks
- Recursive/extglob paths can be computationally heavy on crafted patterns.
- Complex branch interactions among `FNM_PERIOD`, `FNM_DOTDOT`, and extglob negation are easy to regress.
- Template indirection complicates debugging and static reasoning.

## Study notes
- The glibc-inspired “end marker” optimization avoids naive backtracking for `*`.
- `PATSCAN` correctness is foundational; malformed extglob groups fall back to string-compare paths in some cases.
