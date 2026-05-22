# Research: sources/base-system/btrfs-progs/Documentation/Custom-ioctls.rst

## Purpose
High-level overview of Btrfs-specific ioctl capabilities.

## Important Symbols and Config
- Mentions logical-resolve and inode-resolve inspect-internal commands
- Highlights privileged tree search and feature query/set ioctls
- Points to btrfs-ioctl manual

## Dependencies
- Depends on kernel ioctl ABI and userspace wrappers.

## Integration Role
API map between advanced admin tasks and low-level control paths.

## Risks
- Privileged metadata search can be misused without context.

## Study Notes
- Intentionally conceptual; programming details are elsewhere.

## Metadata
- Path: sources/base-system/btrfs-progs/Documentation/Custom-ioctls.rst
- File type: ASCII text
- File size: 1029 bytes
- Line count: 24
