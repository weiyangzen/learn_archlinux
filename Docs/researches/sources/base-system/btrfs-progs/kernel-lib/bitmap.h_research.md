# Research: sources/base-system/btrfs-progs/kernel-lib/bitmap.h

## Purpose
Provides a minimal userspace bitmap helper layer for btrfs-progs, mainly allocation/free and bit-counting (`bitmap_weight`) over `unsigned long` bitmaps.

## Important symbols/config
- `bitmap_zalloc(nbits)`: allocates zeroed bitmap storage using `BITS_TO_LONGS`.
- `bitmap_free(bitmap)`: releases bitmap memory.
- `BITMAP_LAST_WORK_MASK(nbits)`: local tail-mask macro (appears unused).
- `bitmap_weight(bitmap, nbits)`: sums set bits across full words, then tail bits.

## Dependencies
- `kerncompat.h` for basic kernel-style compatibility macros/types.
- `kernel-lib/bitops.h` for `BITS_TO_LONGS`, `BITS_PER_LONG`, `hweight_long`, and `BITMAP_LAST_WORD_MASK`.
- `stdlib.h` for `calloc`/`free`.

## Integration role
Acts as a tiny adapter so other btrfs-progs code can use kernel-like bitmap APIs without pulling full kernel bitmap implementation.

## Risks
- `bitmap_weight()` tail handling adds `bitmap[i] & BITMAP_LAST_WORD_MASK(nbits)` directly to the count, not a popcount; this can overcount unless masked value is guaranteed sparse.
- `BITMAP_LAST_WORK_MASK` naming differs from `BITMAP_LAST_WORD_MASK`; likely typo or dead macro.
- No synchronization guarantees; intended for single-threaded or externally synchronized use.

## Study notes
This file is intentionally narrow in scope. It should be validated against kernel semantics if bit counting is relied on for correctness-sensitive logic.
