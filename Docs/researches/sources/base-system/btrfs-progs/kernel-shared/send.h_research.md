# Research: sources/base-system/btrfs-progs/kernel-shared/send.h

## Purpose
Defines Btrfs send-stream protocol constants, command/attribute enums, wire-format headers, and ioctl entry declaration.

## Important Symbols / Config
- Stream identity/version:
  - `BTRFS_SEND_STREAM_MAGIC`
  - `BTRFS_SEND_STREAM_VERSION` (`3` only when `EXPERIMENTAL`, else `2`)
- Buffer sizing:
  - `BTRFS_SEND_BUF_SIZE_V1` (64K)
  - `BTRFS_SEND_BUF_SIZE_V2` (aligned header + max compressed extent)
- Packed wire headers:
  - `struct btrfs_stream_header`
  - `struct btrfs_cmd_header`
  - `struct btrfs_tlv_header`
- Command enum `enum btrfs_send_cmd`:
  - v1 core file ops + clone/write
  - v2 additions (`FALLOCATE`, `FILEATTR`, `ENCODED_WRITE`)
  - v3 `ENABLE_VERITY`
- Attribute enum (`BTRFS_SEND_A_*`) with versioned maxima and special semantics for `BTRFS_SEND_A_DATA` in v2.
- Entry point declaration: `btrfs_ioctl_send(...)`.

## Dependencies
- `kernel-lib/sizes.h`, accessors, forward decls for inode/ioctl args.

## Integration Role
Protocol contract shared by send implementation and receivers/parsers. Controls backward compatibility and feature gating by stream version.

## Risks
- Version drift can break interoperability; comments indicate conditional experimental behavior must be coordinated.
- TLV parsing must honor v2 `A_DATA` “last attribute with implicit remaining length” rule.

## Study Notes
- Enums preserve max-per-version sentinels, helpful for compatibility guards and validation logic.
