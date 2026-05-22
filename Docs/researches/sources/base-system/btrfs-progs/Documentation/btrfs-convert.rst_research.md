# Research: sources/base-system/btrfs-progs/Documentation/btrfs-convert.rst

## Purpose
Manual page for converting existing filesystems into Btrfs.

## Important Symbols and Config
- Options for checksum type, no-datasum, no-inline, nodesize, features, UUID policy, rollback, labels
- Supports feature list query and progress controls

## Dependencies
- Depends on source filesystem libraries and selected kernel feature support.

## Integration Role
Migration reference for in-place conversion workflows.

## Risks
- Aggressive option choices can reduce compatibility or integrity guarantees
- Rollback is conditional and state-dependent

## Study Notes
- Cross-links to mkfs feature definitions for option semantics.

## Metadata
- Path: sources/base-system/btrfs-progs/Documentation/btrfs-convert.rst
- File type: ASCII text
- File size: 2541 bytes
- Line count: 79
