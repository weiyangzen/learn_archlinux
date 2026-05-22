# Research: sources/base-system/btrfs-progs/Documentation/dev/dev-btrees.rst

## Purpose
High-level taxonomy of Btrfs trees and what each tree stores (root, chunk, device allocation, extent, fs trees, csum, uuid, quota, free-space, block-group, raid-stripe).

## Important symbols/config
- Core trees and responsibilities are enumerated with key-shape hints (e.g., extent tree uses extent start as objectid).
- Highlights bootstrap relationship: superblock points to root/chunk trees.
- Notes newer specialized trees/features (free-space tree v2, block-group tree, raid-stripe-tree).

## Dependencies
- Conceptually depends on on-disk object/item definitions and corresponding kernel structures.
- Closely aligned with `dev-btrfs-design.rst` and `On-disk-format.rst` explanatory layers.

## Integration role
Provides a quick mental model for where metadata lives, useful before debugging tree dumps or implementing feature changes.

## Risks
- Some sections are sparse/placeholder (e.g., data relocation, log root), so coverage is uneven.
- Should not be used as exhaustive format spec.

## Study notes
- Useful first read for contributors before deep-dive into per-item structure docs.
