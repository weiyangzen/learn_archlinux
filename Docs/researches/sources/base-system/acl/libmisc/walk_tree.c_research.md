# Research: sources/base-system/acl/libmisc/walk_tree.c

## Purpose
Implements recursive filesystem traversal with configurable symlink behavior, filesystem boundary control, and descriptor-pressure mitigation.

## Important symbols/config
- Core API:
  - `int walk_tree(const char *path, int walk_flags, unsigned int num, int (*func)(const char *, const struct stat *, int, void *), void *arg)`
- Internal structures:
  - `struct entry_handle`: doubly-linked list node for active/closed directory handles, stores `dev`, `ino`, `DIR*`, saved position.
  - `struct walk_tree_args`: traversal state (path buffer, callback, flags, depth, FD budget, current stat).
- Key behaviors:
  - `walk_tree_visited` detects revisits by `(dev, ino)` to break symlink-induced loops.
  - Symlink policy controlled by `WALK_TREE_LOGICAL`, `WALK_TREE_PHYSICAL`, `WALK_TREE_DEREFERENCE`, `WALK_TREE_DEREFERENCE_TOPLEVEL`, plus `WALK_TREE_TOPLEVEL` tagging.
  - Optional `WALK_TREE_ONE_FILESYSTEM` enforces same `st_dev` as root.
  - On low descriptor budget / `ENFILE`, closes older directory handles, stores `telldir` position, later reopens and `seekdir` resumes.
  - Emits callback with `WALK_TREE_FAILED` on stat/open/close/path-limit failures.
- Path handling:
  - Uses fixed `char path[FILENAME_MAX]` and appends child names in-place.
  - Rejects overlong root/child paths with `ENAMETOOLONG` and failure callback.

## Dependencies
- POSIX filesystem APIs: `lstat`, `stat`, `opendir`, `readdir`, `closedir`, `telldir`, `seekdir`.
- Resource limit API: `getrlimit(RLIMIT_NOFILE)` for default handle budget (`rlim_cur / 2`, minimum 1).
- Flag definitions and callback contract from local `walk_tree.h`.

## Integration role
General traversal engine likely reused by ACL recursive operations (e.g., applying ACLs over directory trees) while keeping callback logic separate from traversal mechanics.

## Risks
- Uses `FILENAME_MAX` fixed buffer; very deep or long mount paths degrade to callback failures.
- Callback error accumulation (`err += ...`) assumes additive semantics; callers must define callback return values carefully.
- Mixed symlink flags can be subtle; incorrect combination may cause unexpected traversal breadth.
- Directory handle reopen+seek may be filesystem-dependent in edge cases.

## Study notes
- Implementation balances portability and robustness against FD exhaustion without requiring full path stack allocation.
- Local `dir` node is linked into list during recursion; code carefully unlinks before return, but this pattern is delicate and worth regression tests.
