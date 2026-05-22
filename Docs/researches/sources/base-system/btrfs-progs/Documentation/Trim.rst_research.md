# Research: sources/base-system/btrfs-progs/Documentation/Trim.rst

## Purpose
Explains discard and trim modes, defaults, and tradeoffs.

## Important Symbols and Config
- Modes: discard sync, discard async, manual fstrim
- Notes async default behavior on capable devices since kernel 6.2
- Describes trim as hint not guaranteed execution

## Dependencies
- Depends on device firmware behavior and kernel discard handling.

## Integration Role
Operational tuning guide for space reclamation on flash/thin layers.

## Risks
- Synchronous discard can cause severe performance penalties.

## Study Notes
- Async discard is the generally preferred mode.

## Metadata
- Path: sources/base-system/btrfs-progs/Documentation/Trim.rst
- File type: ASCII text
- File size: 2216 bytes
- Line count: 43
