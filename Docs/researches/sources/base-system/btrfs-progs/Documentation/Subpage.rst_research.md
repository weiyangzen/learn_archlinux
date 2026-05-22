# Research: sources/base-system/btrfs-progs/Documentation/Subpage.rst

## Purpose
Explains subpage support and sectorsize/page-size portability.

## Important Symbols and Config
- Notes default 4KiB sectorsize since btrfs-progs 6.7
- Mentions 64KiB custom sectorsize and kernel 5.15 baseline
- Points to status compatibility table

## Dependencies
- Depends on architecture page size and mkfs sectorsize selection.

## Integration Role
Cross-architecture compatibility guidance.

## Risks
- Non-default sectorsizes can limit mount portability.

## Study Notes
- Default change is primarily about interoperability.

## Metadata
- Path: sources/base-system/btrfs-progs/Documentation/Subpage.rst
- File type: ASCII text
- File size: 1395 bytes
- Line count: 29
