# Research: `sources/base-system/bash/unwind_prot.h`

## Purpose
Header contract for Bash unwind-protect mechanism, defining cleanup function type, frame APIs, and convenience macros for variable protection.

## Important symbols and config
- Cleanup type: `typedef void sh_uwfunc_t (void *);`
- Frame and stack APIs:
  - `begin_unwind_frame`, `discard_unwind_frame`, `run_unwind_frame`
  - `add_unwind_protect`, `remove_unwind_protect`, `run_unwind_protects`, `clear_unwind_protect_list`
  - `have_unwind_protects`, `unwind_protect_tag_on_stack`
- Variable protection helpers:
  - `unwind_protect_mem(char *, int)`
  - `unwind_protect_var(X)` macro and compatibility aliases (`unwind_protect_int`, etc.)
- Stylistic no-op macro: `end_unwind_frame()`.

## Dependencies
- No heavy includes; relies on consumer include graph for standard types.
- Implemented in `unwind_prot.c`.

## Integration role
- Unified API used across Bash internals to guarantee cleanup under normal return and longjmp paths.

## Risks and edge cases
- API is intentionally low-level; passing non-pointer data through `void *` requires safe casts (as noted in comments).
- Macro-based variable capture can hide copy-cost for large structs.

## Study notes
- Use this header to standardize cleanup patterns and avoid ad-hoc manual rollback logic.
