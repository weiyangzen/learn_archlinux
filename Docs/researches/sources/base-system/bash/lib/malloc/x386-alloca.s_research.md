# Research: sources/base-system/bash/lib/malloc/x386-alloca.s

## Purpose
MASM-syntax `alloca` implementation for SCO Xenix/386 environments.

## Important Symbols / Config
- Exported symbol: `_alloca`.
- Rounds size to 4-byte boundary and enforces minimum allocation amount.
- Moves stack pointer, copies presumed saved register variables, returns via saved address in `edx`.

## Dependencies
Requires 32-bit Xenix/Microsoft assembler conventions (`.386`, MASM segments/proc syntax).

## Integration Role
Platform-specific assembly alternative to AT&T i386 version and C fallback.

## Risks
- Highly ABI/toolchain-specific and obsolete for modern targets.
- Assumes stack layout details that may not hold outside intended environment.

## Study Notes
Comments explain historical motivation: syntax/toolchain incompatibility rather than algorithmic difference.
