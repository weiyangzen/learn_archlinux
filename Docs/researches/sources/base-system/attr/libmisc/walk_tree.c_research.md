# Research: sources/base-system/attr/libmisc/walk_tree.c

## Purpose
Provides a configurable filesystem tree walker (`walk_tree`) with symlink policy controls, callback-based processing, loop prevention, and file-descriptor pressure handling.

## Important Symbols / Config
- Public API:
  - `int walk_tree(const char *path, int walk_flags, unsigned int num, int (*func)(const char *, const struct stat *, int, void *), void *arg)`.
- Internal structs:
  - `entry_handle`: doubly-linked node tracking visited/open directories (`dev`, `ino`, `DIR *`, position).
  - `walk_tree_args`: traversal state (`path`, flags, depth, visited list, fd-budget, callback, root device).
- Flag behavior (from `walk_tree.h`):
  - traversal and symlink policy: `WALK_TREE_RECURSIVE`, `PHYSICAL`, `LOGICAL`, `DEREFERENCE`, `DEREFERENCE_TOPLEVEL`, `ONE_FILESYSTEM`.
  - callback status bits: `TOPLEVEL`, `SYMLINK`, `FAILED`.
- Core internals:
  - `walk_tree_visited`: inode/device cycle detection.
  - `walk_tree_rec`: recursive traversal with callback invocation before descent.

## Dependencies
- POSIX filesystem APIs: `lstat/stat`, `opendir/readdir/closedir`, `telldir/seekdir`, `getrlimit`.
- `walk_tree.h` contract and flag definitions.

## Integration Role
Acts as the engine for recursive operations in attr tools (notably `getfattr` recursive mode), abstracting traversal edge cases away from business logic.

## Risks
- Uses fixed `FILENAME_MAX` buffer and manual `strcpy`; guarded, but path truncation surfaces as callback failures.
- Callback error aggregation is additive (`err += ...`), so semantics depend on callback return discipline.
- Complex descriptor-reopen logic under `ENFILE` can be hard to reason about and test.
- Recursive design could still hit deep recursion limits on pathological directory depth.

## Study Notes
- Robustly avoids symlink loops by tracking `(st_dev, st_ino)` of traversed directories.
- If `num` is zero, directory-handle budget defaults to roughly half of current `RLIMIT_NOFILE`, balancing speed and fd usage.
- Handles dead or non-directory symlink targets without hard-failing unless unexpected `errno` occurs.
