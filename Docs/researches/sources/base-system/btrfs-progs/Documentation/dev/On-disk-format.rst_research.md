# Research: sources/base-system/btrfs-progs/Documentation/dev/On-disk-format.rst

## Purpose
Large reference for Btrfs on-disk structures: keys, superblock/header/node layouts, object IDs, tree roles, and many item-type structures.

## Important symbols/config
- Includes explicit warning: document is outdated/incomplete and partially migrated from old wiki.
- Core layout sections: superblock mirrors, node header, internal/leaf node formats.
- Reserved object IDs for major trees (`ROOT_TREE`, `CHUNK_TREE`, `EXTENT_TREE`, etc.).
- Item content sections for key types (`INODE_ITEM`, `DIR_ITEM`, `EXTENT_ITEM`, `METADATA_ITEM`, `BLOCK_GROUP_ITEM`, `DEV_ITEM`, `CHUNK_ITEM`, etc.).
- Recovery logic notes around root orphan handling (`BTRFS_ORPHAN_OBJECTID`, drop progress/level semantics).

## Dependencies
- Strongly tied to kernel `ctree`/disk-structure definitions and tooling like `btrfs inspect-internal dump-tree`.
- Relies on feature-flag semantics (`compat`, `compat_ro`, `incompat`) and checksum type fields.

## Integration role
Serves as canonical-ish human map for disk-format reasoning, debugging, and interoperability checks, despite known incompleteness.

## Risks
- High risk of stale or partial guidance (numerous TODO markers).
- Unsafe to treat as sole source for implementation decisions; must verify against current headers/code.

## Study notes
- Use this document as orientation, then validate any critical field details against live source structures.
