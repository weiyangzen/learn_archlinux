# Research: sources/base-system/btrfs-progs/crypto/xxhash.c

## Purpose
Translation unit that instantiates xxHash implementation from `xxhash.h`.

## Important symbols/config
- Defines `XXH_STATIC_LINKING_ONLY` and `XXH_IMPLEMENTATION` before including header.

## Dependencies
- `xxhash.h` (single-header implementation).

## Integration role
- Produces concrete compiled symbols such as `XXH64` used by `hash.c`.

## Risks
- Multiple translation units defining `XXH_IMPLEMENTATION` can create duplicate symbols.

## Study notes
- Keep this file minimal; all algorithmic behavior lives in the header.
