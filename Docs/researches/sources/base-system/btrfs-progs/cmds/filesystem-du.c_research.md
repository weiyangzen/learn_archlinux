# Research: sources/base-system/btrfs-progs/cmds/filesystem-du.c

## Purpose
Implements `btrfs filesystem du`, estimating total/exclusive/shared bytes per file/dir using FIEMAP and recursive traversal.

## Important Symbols / Config
- Interval-tree model of shared extents:
  - `struct shared_extent`, `INTERVAL_TREE_DEFINE(...)`
  - `count_shared_bytes` computes unique shared-byte coverage by merging overlaps.
- Hardlink dedup guard:
  - `seen_inodes` rb-tree keyed by `(inode, subvol)` via `mark_inode_seen`/`inode_seen`.
- `du_calc_file_space`:
  - ioctl `FS_IOC_FIEMAP`
  - ignores inline/delalloc/unknown extents (`SKIP_FLAGS`)
  - tracks `FIEMAP_EXTENT_SHARED` extents.
- Recursive walk:
  - `du_add_file` + `du_walk_dir` with top-level set-shared aggregation.
- CLI options:
  - `-s/--summarize`
  - unit-mode support via shared unit parser.

## Dependencies
- `kernel-lib` rb-tree + interval-tree macros
- `lookup_path_rootid` from common utils for subvolume-aware hardlink detection
- `open-utils`, `units`, `messages`, `fsfeatures`.

## Integration Role
Provides file-level usage visibility complementary to chunk/profile-level reporting (`filesystem usage`, `filesystem df`).

## Risks / Edge Cases
- Requires FIEMAP support; on very old kernels shared accounting degrades (warned).
- Global static `path[PATH_MAX]` assembly can reject overly deep paths.
- Permission/ioctl failures on specific entries are tolerated selectively (`-ENOTTY`, `-EACCES`).

## Study Notes
- “Set shared” for top-level dirs is computed via interval merge, not simple sum.
- Hardlink handling is robust across subvolumes by including root id in key.
