# Research: sources/base-system/bash/include/memalloc.h

## Purpose
Consolidates `alloca` availability detection and declaration strategy across compiler/system combinations.

## Important Symbols / Config
- Include guard: `_MEMALLOC_H_`.
- Heuristic defines for `HAVE_ALLOCA_H` and `HAVE_ALLOCA` under specific toolchains.
- For GCC (non-`C_ALLOCA`): `alloca` mapped to `__builtin_alloca`.
- Non-GCC path includes `<alloca.h>` or `<malloc.h>` (`IBMESA` special-case), else declares `extern void *alloca(size_t);`.

## Dependencies
- Build macros: `__GNUC__`, `C_ALLOCA`, `HAVE_ALLOCA_H`, `HAVE_ALLOCA`, platform tags.

## Integration Role
Gives Bash internals a single include for stack-allocation capability, reducing per-file portability clutter.

## Risks
- `alloca` usage remains inherently risky for large/unbounded allocations (stack growth).
- Manual prototype fallback may mismatch exotic ABIs.

## Study Notes
- This is compatibility scaffolding; allocation policy safety is handled at call sites.
