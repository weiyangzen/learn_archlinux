# Research: sources/base-system/btrfs-progs/kernel-shared/compression.h

## Purpose
Declares compression/decompression interfaces, limits, and workspace management abstractions for Btrfs compressed I/O.

## Important Symbols / Config
- Size limits:
  - `BTRFS_MAX_COMPRESSED` = 128 KiB
  - `BTRFS_MAX_UNCOMPRESSED` = 128 KiB
  - `BTRFS_MAX_COMPRESSED_PAGES` and page alignment assertion.
- Compression enum: `BTRFS_COMPRESS_{NONE,ZLIB,LZO,ZSTD}`.
- `struct compressed_bio`: carries compressed folios, logical range, compressed length/type, and read/write union state.
- `struct workspace_manager` and `struct btrfs_compress_op`: workspace pooling and per-algorithm level bounds.
- Public API categories:
  - Init/exit and validation (`btrfs_init_compress`, `btrfs_compress_level_valid`, etc.)
  - Compress/decompress operations
  - Compressed submit paths
  - Workspace allocation/get/put per algorithm
  - Heuristic decision support (`btrfs_compress_heuristic`)
- Userspace parity stub: empty `struct btrfs_bio` placeholder for kernel-user build compatibility.

## Dependencies
- Includes `kerncompat.h`, `kernel-lib/sizes.h`.
- Forward declares VM/I/O structs (`folio`, `address_space`, `btrfs_inode`, etc.).

## Integration Role
Defines the contract used by file and extent I/O layers to perform algorithm-specific compression while keeping resource control (workspace pools) centralized.

## Risks
- Header-only contract; incorrect implementation pairing can break workspace lifetime and memory pressure behavior.
- Tight extent size caps are correctness/perf critical and must match implementation assumptions.

## Study Notes
- Distinguish "type+level bit packing" helpers from algorithm selection logic.
- Workspace manager semantics are central for throughput and contention.
