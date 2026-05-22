# Research: sources/base-system/btrfs-progs/libbtrfsutil/stubs.c

## Purpose
Compatibility shim providing `reallocarray()` when unavailable on target libc/platform.

## Important symbols/config
- Compiled only when `HAVE_REALLOCARRAY != 1`.
- Implements overflow check (`nmemb * size`) before delegating to `realloc`.
- Sets `errno = ENOMEM` on overflow.

## Dependencies
- Uses `stubs.h`; referenced by code paths using `reallocarray` (notably iterator growth in `subvolume.c`).

## Integration role
- Prevents integer-overflow-to-undersized-allocation bugs on older environments lacking native `reallocarray`.

## Risks
- Overflow check is simple multiplicative comparison; adequate for size_t wrap detection but still depends on correct caller semantics.

## Study notes
- Defensive portability utility; low complexity but security-relevant.
