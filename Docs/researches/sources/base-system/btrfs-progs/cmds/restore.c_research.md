# Research: `sources/base-system/btrfs-progs/cmds/restore.c`

## Purpose
Implements `btrfs restore`, an offline recovery command that traverses Btrfs trees directly and copies files/directories/symlinks/xattrs/metadata from a damaged, unmounted filesystem to a target path.

## Important symbols and control surface
- Command entry: `cmd_restore(...)`, registered via `DEFINE_SIMPLE_COMMAND(restore, "restore")`.
- Recovery pipeline:
  - Tree walking: `next_leaf`, `search_dir`, `find_first_dir`.
  - File copy: `copy_file`, `copy_one_extent`, `copy_one_inline`.
  - Symlink restore: `copy_symlink`.
  - Metadata/xattrs: `copy_metadata`, `set_file_xattrs`.
- Compression handling: `decompress_zlib`, `decompress_lzo`, `decompress_zstd`, dispatcher `decompress`.
- FS open strategy: `open_fs(...)` with `OPEN_CTREE_PARTIAL | OPEN_CTREE_NO_BLOCK_GROUPS | OPEN_CTREE_ALLOW_TRANSID_MISMATCH` and superblock fallback loop.
- Global behavior flags: `get_snaps`, `restore_metadata`, `restore_symlinks`, `ignore_errors`, `overwrite`, `get_xattrs`, `dry_run`.

## Dependencies
- Kernel-shared Btrfs internals: `ctree`, `disk-io`, `file-item`, tree accessor APIs, chunk/mirror helpers.
- Compression libs: zlib always; LZO/ZSTD guarded by compile-time macros.
- Common CLI/util layers: argument parsing, mount checks, logging, open helpers, string helpers.

## Integration role
This file is a low-level disaster-recovery path that intentionally bypasses normal mounted FS semantics. It integrates with command framework and shared tree primitives, and cooperates with global verbosity/logging and argument parsing conventions used by other `btrfs-progs` commands.

## Risks and edge cases
- Recovery robustness relies on direct tree reads from potentially corrupted structures; many paths use best-effort continuation when `-i` is set.
- Large global mutable state (`fs_name`, `path_name`, option globals) makes reentrancy/thread safety impossible (acceptable for CLI, but relevant for refactors).
- Decompression and extent offset validation are critical correctness points; partial corruption can trigger mirror retries but still fail hard.
- `overwrite`/symlink replacement logic (`unlink` before `symlink`) can be destructive in target path if misused.
- Path construction uses fixed buffers (`PATH_MAX`); guarded checks exist but still worth reviewing for truncation assumptions.

## Study notes
- Start from `cmd_restore` option matrix (`-D/-i/-m/-S/-s/-x/-l/-r/-f/-t/-u/--path-regex`) to understand behavior pivots.
- Then follow `search_dir` recursion: it is the central dispatcher for object types and snapshot/subvolume transitions.
- `open_fs` and the special ctree open flags explain why restore can work on heavily damaged filesystems better than standard mount flows.
