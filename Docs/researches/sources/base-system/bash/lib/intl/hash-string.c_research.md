# Research: sources/base-system/bash/lib/intl/hash-string.c
- Purpose: Implements `__hash_string` (PJW/hashpjw) for catalog hash-table lookups.
- Important symbols/config: `HASHWORDBITS` usage and nibble-shift/xor mixing loop.
- Dependencies: `hash-string.h`.
- Integration role: Used by message lookup in `dcigettext` and hash augmentation in `loadmsgcat`.
- Risks: Assumes at least 32-bit `unsigned long`; collisions are possible by design but handled by probing logic elsewhere.
- Study notes: Performance-sensitive primitive; deterministic and allocation-free.
