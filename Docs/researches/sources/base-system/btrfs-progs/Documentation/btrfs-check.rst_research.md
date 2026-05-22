# Research: sources/base-system/btrfs-progs/Documentation/btrfs-check.rst

## Purpose
Manual page for integrity checking and guarded repair workflows.

## Important Symbols and Config
- Safe options: readonly, mode, backup root, super copy, qgroup report
- Dangerous options: repair, init-csum-tree, init-extent-tree
- Force mode allows mounted checks with warnings
- Deprecated clear-space-cache option is redirected to rescue command

## Dependencies
- Depends on metadata graph checks, mirror selection, and runtime state of filesystem.

## Integration Role
Critical recovery/diagnostic documentation.

## Risks
- Repair may worsen corruption
- Mounted repair is especially risky
- Large memory usage on big filesystems

## Study Notes
- Separation of advisory vs dangerous options is explicit and useful.

## Metadata
- Path: sources/base-system/btrfs-progs/Documentation/btrfs-check.rst
- File type: ASCII text
- File size: 5882 bytes
- Line count: 173
