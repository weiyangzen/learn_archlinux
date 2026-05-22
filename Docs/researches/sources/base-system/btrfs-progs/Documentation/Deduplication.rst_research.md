# Research: sources/base-system/btrfs-progs/Documentation/Deduplication.rst

## Purpose
Defines deduplication model, tool classes, and safety constraints.

## Important Symbols and Config
- Only out-of-band dedupe is implemented
- File-based vs block-based tooling model
- Kernel dedupe ioctl performs byte-by-byte comparison
- COW/NOCOW/NODATASUM compatibility constraint
- Send blocked during active dedupe

## Dependencies
- Depends on dedupe ioctl path and external dedupe tools.

## Integration Role
Operational behavior spec for dedupe workflows and backups.

## Risks
- Extent sharing may hurt some workloads
- Operational conflict with send can break automation

## Study Notes
- Strong safety model: final merge is content comparison, not hash-only trust.

## Metadata
- Path: sources/base-system/btrfs-progs/Documentation/Deduplication.rst
- File type: ASCII text
- File size: 3149 bytes
- Line count: 78
