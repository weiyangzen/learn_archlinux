# Research: sources/base-system/bash/lib/malloc/alloca.c

## Purpose
Portable fallback implementation of `alloca()` for compilers/systems lacking native support.

## Important Symbols / Config
- Compiled only when `!defined(__GNUC__) || __GNUC__ < 2` and `alloca` is undefined.
- Core APIs: `alloca(size_t)`, `find_stack_direction()`.
- Metadata chain: `union hdr` (`next`, `deep`) via `last_alloca_header`.
- Stack direction logic: `STACK_DIRECTION`, runtime detection via recursion.
- CRAY-specific address metric support through `i00afunc` and stack segment structs.

## Dependencies
Uses `xmalloc` (non-emacs path), `free`, and platform macros/types from `config.h`/`bashtypes.h`.

## Integration Role
Provides automatic-storage-like allocations used by older portability targets without compiler builtin alloca.

## Risks
- Heuristic garbage collection by stack depth may delay reclamation.
- Complex CRAY code paths are niche and difficult to validate.
- Stack-direction assumptions can fail on unusual ABIs.

## Study Notes
Track how `alloca(0)` triggers reclamation; this is central to the design and debugging behavior.
