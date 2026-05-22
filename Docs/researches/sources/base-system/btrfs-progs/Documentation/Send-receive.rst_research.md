# Research: sources/base-system/btrfs-progs/Documentation/Send-receive.rst

## Purpose
Conceptual specification of send/receive replication model.

## Important Symbols and Config
- Full vs incremental send modes
- Receive reconstruction caveat for inode/UUID identity
- Per-command CRC32C integrity in stream
- References btrfs-send, btrfs-receive and send-stream developer doc

## Dependencies
- Depends on snapshot lineage and protocol compatibility.

## Integration Role
Core backup/mirroring concept page.

## Risks
- Assuming identity-preserving replication can break tooling assumptions.

## Study Notes
- Good architectural primer before scripting backup pipelines.

## Metadata
- Path: sources/base-system/btrfs-progs/Documentation/Send-receive.rst
- File type: ASCII text
- File size: 1513 bytes
- Line count: 25
