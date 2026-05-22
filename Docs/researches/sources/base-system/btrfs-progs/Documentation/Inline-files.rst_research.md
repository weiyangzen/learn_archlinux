# Research: sources/base-system/btrfs-progs/Documentation/Inline-files.rst

## Purpose
Explains inline-file storage in metadata blocks and boundaries.

## Important Symbols and Config
- Default max_inline threshold 2048 bytes
- max_inline=0 disables feature
- filefrag output example with inline flag
- Explicitly says this is not tail packing

## Dependencies
- Depends on nodesize/pagesize limits and mount options.

## Integration Role
Small-file behavior documentation for space/perf expectations.

## Risks
- Incorrect expectations vs tail-packing designs in other filesystems.

## Study Notes
- Design intentionally avoids ReiserFS-style tail packing complexity.

## Metadata
- Path: sources/base-system/btrfs-progs/Documentation/Inline-files.rst
- File type: ASCII text
- File size: 2006 bytes
- Line count: 39
