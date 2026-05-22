# Research: sources/base-system/btrfs-progs/image/main.c

## Purpose
CLI entrypoint for `btrfs-image`; parses options, validates mode constraints, configures threading/compression/sanitization, and dispatches to create or restore workflows.

## Important Symbols / Config
- `image_usage[]`: command help text and option semantics.
- `BOX_MAIN(image)`: main command handler.
- Mode switches/options:
  - `-r` restore mode, `-m` multi-device restore mode.
  - `-c` compression level 0..9, `-t` threads up to `MAX_WORKER_THREADS`.
  - `-s` name sanitization (`NAMES`, then `COLLISIONS` on repeat).
  - `-w` walk trees fallback for broken extent tree, `-d` dump data (experimental).
  - `-o` old restore behavior (no chunk-tree rewrite style).
- Validation rules enforce mutually exclusive/meaningful combinations.
- Multi-device post-step:
  - Opens restored FS metadata, updates superblocks on additional devices via `update_disk_super_on_device()`.
  - Runs second restore pass with `fixup_offset=1` to rewrite metadata mapping.

## Dependencies
- Command framework/utilities (`cmds/commands.h`, `common/help.h`, `common/utils.h`).
- CPU/hash init helpers.
- Image engines: `create_metadump()` and `restore_metadump()`.
- Mount-state check helper (`check_mounted`).

## Integration Role
Top-level orchestration layer connecting user intent to metadump engine behavior and enforcing safe argument contracts.

## Risks
- Output file opened with `"w+"`; incorrect target path can truncate existing files.
- Multi-device flow has multiple failure exits where partially restored state may remain on disk.
- Some error paths call `exit(1)` instead of unified cleanup.

## Study Notes
- Auto thread count uses online CPU count when compression/restore is active.
- On create failure, target file is unlinked (best effort) to avoid stale partial dumps.
