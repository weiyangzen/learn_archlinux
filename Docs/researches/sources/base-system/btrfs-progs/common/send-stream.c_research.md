# Research: sources/base-system/btrfs-progs/common/send-stream.c

- Purpose: Decoder/dispatcher for btrfs send streams; validates headers/CRC/TLVs and invokes operation callbacks.
- Important symbols/config: `btrfs_read_and_process_send_stream`, command parser `read_cmd`, TLV extraction macros (`TLV_GET_*`), callback dispatch switch over `BTRFS_SEND_C_*`, stream version handling (supports <= `BTRFS_SEND_STREAM_VERSION`).
- Dependencies: send-stream and btrfs send uapi structs, crc32c helper, callback table from `send-stream.h`.
- Integration role: Core receive-side parsing engine used by send/receive-related functionality to replay filesystem operations.
- Risks: Stream corruption handling is strict but parser complexity is high; malformed TLVs or callback misuse can interrupt restore flows.
- Study notes: Version 2 special-case for `BTRFS_SEND_A_DATA` length and optional encoded-write compression/encryption attrs is explicitly implemented.
