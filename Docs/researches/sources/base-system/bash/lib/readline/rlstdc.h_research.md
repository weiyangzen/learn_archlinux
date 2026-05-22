# Research: sources/base-system/bash/lib/readline/rlstdc.h

## Purpose
Compatibility macros for ANSI/K&R function prototypes and compiler attributes.

## Important Symbols / Config
- `PARAMS(protos)` macro for dual-style declarations.
- `__attribute__(x)` fallback when old GCC lacks support.

## Dependencies
- Compiler predefined macros (`__STDC__`, `__GNUC__`, `__cplusplus`).

## Integration Role
Shared foundational compatibility header included by many readline headers.

## Risks
- Mainly historical; minimal runtime risk but macro behavior affects declaration consistency.

## Study Notes
- Important when understanding old-style portability code in readline headers.
