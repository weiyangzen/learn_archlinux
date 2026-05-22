# Research: sources/base-system/attr/include/walk_tree.h

## Purpose
Declares a reusable filesystem tree traversal API with configurable symlink and recursion semantics, plus callback status flags for per-node processing.

## Important Symbols / Config
- Walk option flags:
  - `WALK_TREE_RECURSIVE`
  - `WALK_TREE_PHYSICAL`
  - `WALK_TREE_LOGICAL`
  - `WALK_TREE_DEREFERENCE`
  - `WALK_TREE_DEREFERENCE_TOPLEVEL`
  - `WALK_TREE_ONE_FILESYSTEM`
- Callback status flags:
  - `WALK_TREE_TOPLEVEL`
  - `WALK_TREE_SYMLINK`
  - `WALK_TREE_FAILED`
- API:
  - `walk_tree(const char *path, int walk_flags, unsigned int num, int (*func)(const char *, const struct stat *, int, void *), void *arg)`.

## Dependencies
- Forward declaration of `struct stat`; implementation/callers must include proper stat headers.
- Consumer callback function must handle flag combinations and possible null/failed metadata states (implementation-defined).

## Integration Role
Provides traversal infrastructure likely used by attr command utilities to apply operations across directories consistently, especially for recursive copy/list/set workflows.

## Risks
- Multiple symlink-related flags can be miscombined, causing ambiguous traversal behavior.
- Callback error handling contract is not documented in the header; callers must rely on implementation/source docs.
- `num` parameter purpose is not self-evident from declaration alone, raising misuse risk.

## Study Notes
- API shape resembles `nftw`-style walker but with project-specific policy flags.
- Keep an eye on how `WALK_TREE_FAILED` propagates partial failures during large recursive operations.
