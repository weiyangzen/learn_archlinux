# Research: sources/base-system/btrfs-progs/Documentation/dev/dev-send-stream.rst

## Purpose
Formal-ish protocol description of Btrfs send stream format used for full and incremental replication workflows.

## Important symbols/config
- Stream header: `btrfs-stream` magic + little-endian version.
- Command frame: length (`u32`), command type (`u16`), CRC32C checksum (with documented seed quirk `0x0`).
- TLV attribute model with v1/v2 attribute ID tables.
- Command catalog for v1 and v2 (`SUBVOL`, `SNAPSHOT`, `WRITE`, `CLONE`, `UTIMES`, `FALLOCATE`, `FILEATTR`, `ENCODED_WRITE`, etc.).
- Notable edge cases: two-phase mkfile rename flow, parent UTIMES churn, v1 vs v2 raw data length handling constraints.

## Dependencies
- Couples userspace receive/send behavior with kernel stream emitter and on-disk inode/extent semantics.
- Depends on UUID matching, path-based operations, and filesystem capability compatibility for newer commands.

## Integration role
Primary interoperability reference for tools consuming or validating send streams and for implementing protocol extensions.

## Risks
- Receiver tolerance for unknown TLVs can hide incompatibilities unless explicitly validated.
- Large payload framing differences between v1/v2 can cause decoder bugs if mishandled.

## Study notes
- Critical for parser implementation: attribute order is not guaranteed, and type-based dispatch is required.
