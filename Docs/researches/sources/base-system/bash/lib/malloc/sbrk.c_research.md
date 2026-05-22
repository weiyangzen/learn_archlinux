# Research: sources/base-system/bash/lib/malloc/sbrk.c

## Purpose
Compatibility `sbrk` implementation layered over `brk` for systems with `brk(2)` but without libc `sbrk(3)`.

## Important Symbols / Config
- Active under `HAVE_BRK && !HAVE_SBRK`.
- State: `initialbrk`, `curbrk`.
- Functions: `initbrk()`, `sbrk(intptr_t incr)`.
- Includes overflow/bounds checks and `errno` propagation (`ENOMEM`, `EINVAL`).

## Dependencies
Relies on `<unistd.h>` `brk`, integer pointer arithmetic macros/types.

## Integration Role
Enables `malloc.c` to keep using `sbrk`-based heap extension on legacy platforms.

## Risks
- Pointer arithmetic on `void *` is compiler-extension-dependent.
- Process-global break manipulation is inherently fragile with mixed allocators.

## Study Notes
Modern systems usually bypass this via native `sbrk` or mmap-heavy paths, but this remains key portability glue.
