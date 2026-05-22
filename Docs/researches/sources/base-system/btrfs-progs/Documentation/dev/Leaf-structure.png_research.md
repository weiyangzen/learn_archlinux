# Research: sources/base-system/btrfs-progs/Documentation/dev/Leaf-structure.png

## Type and provenance
- Path: `sources/base-system/btrfs-progs/Documentation/dev/Leaf-structure.png`
- File type: PNG image, RGB, 739x402, non-interlaced
- Size: 28,031 bytes
- Timestamp (workspace stat): May 22 12:21:01 2026

## Purpose
Binary diagram visualizing btree leaf layout (header/items/data growth directions) for conceptual understanding of Btrfs metadata packing.

## Surrounding context
- Referenced in `dev-btrfs-design.rst` (`.. image:: Leaf-structure.png`) immediately after `btrfs_header`, `btrfs_disk_key`, and `btrfs_item` structure discussion.

## Integration role
Acts as educational support for on-disk/in-memory leaf anatomy; no direct runtime consumption.

## Risks
- Diagram/text drift can mislead contributors about offsets and growth direction semantics.
- Binary diffs are opaque in code review.

## Study notes
- Keep co-located with `dev-btrfs-design.rst` due relative image reference.
- Consider pairing future updates with explicit version notes in text.
