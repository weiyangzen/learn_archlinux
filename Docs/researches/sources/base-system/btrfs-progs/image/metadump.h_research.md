# Research: sources/base-system/btrfs-progs/image/metadump.h

## Purpose
Central format/runtime header for `btrfs-image` metadump create/restore implementation. Defines on-disk cluster layout, runtime worker structs, chunk mapping structs, supported dump-version metadata, and public create/restore APIs.

## Important Symbols / Config
- Format constants:
  - `IMAGE_BLOCK_SIZE=1K`, `IMAGE_BLOCK_MASK`.
  - `ITEMS_PER_CLUSTER` derived from block size and item/header structs.
  - Compression IDs: `COMPRESS_NONE`, `COMPRESS_ZLIB`.
  - `MAX_WORKER_THREADS=32`.
- Version contract:
  - `struct dump_version { magic_cpu, version, max_pending_size, extra_sb_flags }`.
  - `dump_versions[]`, `current_version` externs.
- On-disk layout:
  - `meta_cluster_header`, `meta_cluster_item`, `meta_cluster`.
- Runtime work item:
  - `struct async_work` queue node with start/size/buffer/error.
- Restore mapping:
  - `struct fs_chunk` logical/physical(+dup) and RB/list links.
- Stateful contexts:
  - `struct metadump_struct` for dump pipeline.
  - `struct mdrestore_struct` for restore pipeline, sys chunk ranges, chunk trees, device identifiers, mode flags.
- Public APIs:
  - `create_metadump(...)`, `restore_metadump(...)`.

## Dependencies
- Btrfs ctree and extent structures.
- pthread primitives.
- sanitize mode/type declarations.

## Integration Role
Shared contract between `main.c`, `common.c`, `image-create.c`, and `image-restore.c`. Any format/struct change here impacts both producer and consumer compatibility.

## Risks
- Packed struct layout is ABI-critical; accidental field changes break dump compatibility.
- `current_version` global drives size limits/flags and must be coordinated across create/restore paths.

## Study Notes
- `physical_dup` comment documents current restore support bias toward single and DUP profiles.
