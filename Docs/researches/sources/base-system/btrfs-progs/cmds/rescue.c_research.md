# rescue.c Research

## Purpose
Top-level dispatcher for `btrfs rescue` command family. Orchestrates multiple specialized repair/cleanup operations with mount-safety checks and option parsing.

## Important Symbols / Config
- Subcommands wired:
  - `chunk-recover`, `super-recover`, `zero-log`, `fix-device-size`, `fix-data-checksum`
  - `create-control-device`, `clear-ino-cache`, `clear-space-cache`, `clear-uuid-tree`
- Shared safety patterns:
  - `check_mounted` guard before destructive operations
  - exclusive-operation checks for replace/balance where relevant
- Notable internals:
  - `clear_uuid_tree(...)` performs transactional deletion of UUID tree root/items.
- External rescue entrypoints invoked:
  - `btrfs_recover_chunk_tree`, `btrfs_recover_superblocks`, `btrfs_recover_fix_data_checksum`.

## Dependencies
- Broad kernel-shared APIs for ctree open/write transactions.
- cleanup helpers (`clear_ino_cache_items`, `do_clear_free_space_cache`).
- command framework and global verbosity/config facilities.

## Integration Role
- Central user-facing rescue toolbox façade; delegates deep logic to dedicated files while maintaining consistent CLI and guardrails.

## Risks
- Contains highly destructive flows if run on wrong or mounted device.
- `create-control-device` writes `/dev/btrfs-control` and may fail under restricted environments.
- Some operations rely on partial ctree opens and can still fail mid-transaction.

## Study Notes
- For each subcommand, pair this file with corresponding implementation file to see full risk envelope.
- Command behavior/exit statuses are not uniform across subcommands; script callers should test individually.
