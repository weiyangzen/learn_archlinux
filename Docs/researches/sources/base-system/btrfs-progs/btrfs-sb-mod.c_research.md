# Research: sources/base-system/btrfs-progs/btrfs-sb-mod.c

## Purpose
`btrfs-sb-mod` is a low-level offline superblock editor for Btrfs images/devices. It reads the primary superblock at `BTRFS_SUPER_INFO_OFFSET`, applies field-level operations, recalculates checksum if needed, and writes back one 4KiB block.

## Important symbols/config
- `BLOCKSIZE` and static `buf[4096]`: fixed-size read/write unit for superblock I/O.
- `check_csum_superblock(void *sb)`: verifies checksum over superblock payload.
- `update_block_csum(void *block)`: recomputes and writes header checksum.
- `arg_strtou64(const char *str)`: strict numeric parser (rejects suffix garbage, negative numbers, `ULLONG_MAX` overflow sentinel).
- Enums:
  - `enum field_op`: `GET/SET/ADD/SUB/XOR/NAND/BSWAP`.
  - `enum field_type`: `U8/U16/U32/U64` used for usage listing.
- `known_fields[]`: allowlist of editable superblock fields, including nested `dev_item.*` fields.
- Macro families `MOD_FIELD*`/`MOD_DEV_FIELD*`: map string field names to concrete typed reads/writes with endian conversion.
- `arg_to_op_value()`: operation syntax parser (`.`/`?`, `=`, `+`, `-`, `^`, `~`, `@`).
- `sb_edit()`: dispatches operation semantics and writes transformed value.

## Dependencies
- Internal Btrfs headers and helpers:
  - `kernel-shared/disk-io.h` for superblock structures/constants and csum utilities.
  - `crypto/crc32c.h` and `btrfs_csum_data()` pipeline.
  - `common/messages.h` for memory error helpers.
- POSIX I/O (`open`, `pread`, `pwrite`, `fsync`, `close`) and endian helpers (`byteswap.h`, `leXX_to_cpu`, `cpu_to_leXX`).

## Integration role
- Standalone maintenance utility in `btrfs-progs` for testing/recovery scenarios where selective superblock mutation is required.
- Complements read-only inspection tools (e.g., dump-super) by allowing direct value edits with checksum maintenance.
- Uses `O_RDWR | O_EXCL`, indicating intent for exclusive device access during mutation.

## Risks
- Very high-risk by design: direct on-disk metadata modification can permanently corrupt filesystems.
- Only the primary superblock is directly edited; mirror handling is not part of this tool.
- `OP_NAND` is explicitly commented as “broken” in enum comment area and should be treated with caution.
- Field matching is string-based macro dispatch; typo handling exists, but unsupported fields hard-fail.
- Uses fixed `spec[128]` without explicit argument-count guard beyond CLI structure; practical but static limit.

## Study notes
- CLI expects paired args: `<field> <op-spec>` after image path.
- A pure read operation (`.`/`?`) avoids write path and prints `Nothing changed`.
- Checksum verification warns on mismatch but does not abort; any write path will re-seal checksum.
- Good reference for how btrfs-progs converts between on-disk little-endian metadata and host-endian arithmetic.
