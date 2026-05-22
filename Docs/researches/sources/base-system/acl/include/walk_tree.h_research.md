# Research: sources/base-system/acl/include/walk_tree.h

## Purpose
Declares a filesystem tree-walking interface with configurable traversal flags and callback dispatch for ACL-related recursive operations.

## Important symbols/config
- Traversal behavior flags:
- `WALK_TREE_RECURSIVE`, `WALK_TREE_PHYSICAL`, `WALK_TREE_LOGICAL`
- `WALK_TREE_DEREFERENCE`, `WALK_TREE_DEREFERENCE_TOPLEVEL`
- `WALK_TREE_ONE_FILESYSTEM`
- Callback state flags:
- `WALK_TREE_TOPLEVEL`, `WALK_TREE_SYMLINK`, `WALK_TREE_FAILED`.
- API aliasing:
- `#define walk_tree __acl_walk_tree` (namespace protection against external symbol collisions).
- Function signature:
- `int walk_tree(const char *path, int walk_flags, unsigned int num, int (*func)(const char *, const struct stat *, int, void *), void *arg);`

## Dependencies
- Forward declaration of `struct stat` for callback metadata.
- Relies on caller-provided callback semantics and integer flag interpretation.

## Integration role
Used by ACL utilities to iterate files/dirs with precise symlink and mount-boundary behavior while delegating operation logic through callback.

## Risks
- Complex flag combinations can produce surprising traversal semantics if callers mix logical/physical/dereference modes.
- Callback must handle `WALK_TREE_FAILED` and potentially null/invalid stat context robustly.
- Macro renaming to `__acl_walk_tree` requires consistent use across compilation units to avoid linkage confusion.

## Study notes
- The interface is generic enough for reuse across setfacl/getfacl style operations.
- `num` parameter likely supports batched roots or progress accounting; worth tracing in implementation for exact semantics.
