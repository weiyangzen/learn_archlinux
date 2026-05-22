# Research: sources/base-system/btrfs-progs/Documentation/btrfs-balance.rst

## Purpose
Manual page for btrfs balance operations and filter semantics.

## Important Symbols and Config
- Subcommands: start, status, pause, resume, cancel
- Options include d/m/s filters, force, background, enqueue
- Warns on full balance and RAID5/6 conversion
- Explains workspace ENOSPC model and usage=0 reclaim pattern
- Defines detailed exit status behavior

## Dependencies
- Depends on kernel balance ioctls and block-group relocation behavior.

## Integration Role
Primary operational manual for data-layout compaction and profile conversion.

## Risks
- Unfiltered full balance can be very long
- Workspace misunderstanding causes failed operations despite apparent free space

## Study Notes
- Includes practical before/after examples for usage filters.

## Metadata
- Path: sources/base-system/btrfs-progs/Documentation/btrfs-balance.rst
- File type: ASCII text
- File size: 10439 bytes
- Line count: 274
