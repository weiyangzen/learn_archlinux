# Research: sources/base-system/btrfs-progs/Documentation/Reflink.rst

## Purpose
Describes reflink shallow-copy behavior and constraints.

## Important Symbols and Config
- Example cp --reflink=always usage
- Cross-filesystem disallowed
- Cross-mount behavior changed after kernel 5.18
- Source and target must match NOCOW/checksum status

## Dependencies
- Depends on clone-range support and file attribute semantics.

## Integration Role
Practical reference for fast copy and shared extent workflows.

## Risks
- Attribute mismatch causes operation failures that look like generic copy errors.

## Study Notes
- Critical companion to dedupe and snapshot space-planning topics.

## Metadata
- Path: sources/base-system/btrfs-progs/Documentation/Reflink.rst
- File type: ASCII text
- File size: 1502 bytes
- Line count: 33
