# Research: sources/base-system/bash/lib/readline/xfree.c

## Purpose
Implements `xfree`, a small wrapper around `free` that ignores null pointers.

## Important symbols and config
- Function: `void xfree (PTR_T string)`.
- Behavior: guard `if (string) free(string);`.

## Dependencies
- `xmalloc.h` for `PTR_T` and declaration consistency.
- Standard `free` from libc.

## Integration role
Used throughout Readline to centralize safe deallocation semantics and provide a stable function pointer target for unwind/cleanup paths.

## Risks
- Minimal logic; main risk is assuming `xfree` does more than null-checking (it does not track ownership).

## Study notes
- Tiny adapter file; paired with `xmalloc.c`/`xmalloc.h` allocation wrappers.
