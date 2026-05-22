# Research: sources/base-system/btrfs-progs/check/mode-lowmem.h

## Purpose
Defines lowmem-mode error bitmap constants and declares the two lowmem check entrypoints.

## Important Symbols/Config
- Fs-tree/content error bits: `DIR_ITEM_*`, `INODE_*`, `FILE_EXTENT_ERROR`, `CSUM_ITEM_MISSING`, `LINK_COUNT_ERROR`, `UNKNOWN_KEY`, `SUPER_BYTES_USED_ERROR`, etc.
- Backref/extent/chunk error bits: `BACKREF_*`, `REFERENCER_*`, `ACCOUNTING_MISMATCH`, `CHUNK_TYPE_MISMATCH`, `BACKREF_OUT_OF_ORDER`.
- Entry APIs: `check_fs_roots_lowmem()`, `check_chunks_and_extents_lowmem()`.

## Dependencies
- Minimal header-only macro/prototype contract; consumed by lowmem implementation and callers interpreting result bitmaps.

## Integration Role
Provides the stable error-class protocol used during lowmem traversal so checks can continue and accumulate categorized findings.

## Risks
- Bit aliasing exists: `REFERENCER_MISMATCH` and `CROSSING_STRIPE_BOUNDARY` both use `(1U << 4)`, which can blur diagnostics if consumers assume unique bit meanings.
- Large bitmap surface requires disciplined logging to keep triage interpretable.

## Study Notes
This file is the decoder for lowmem error outputs; split interpretation into fs-tree integrity bits vs extent/backref/accounting bits.
