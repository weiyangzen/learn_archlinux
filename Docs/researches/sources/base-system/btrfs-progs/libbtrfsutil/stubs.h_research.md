# Research: sources/base-system/btrfs-progs/libbtrfsutil/stubs.h

## Purpose
Declares compatibility stub prototypes used by `libbtrfsutil` implementation.

## Important symbols/config
- Declares `void *reallocarray(void *ptr, size_t nmemb, size_t size);`.

## Dependencies
- Included by `subvolume.c` and `stubs.c`.

## Integration role
- Uniform declaration point regardless of whether function comes from libc or local stub object.

## Risks
- Must stay consistent with actual implementation/feature guards to avoid duplicate definition conflicts.

## Study notes
- Minimal header, purely portability scaffolding.
