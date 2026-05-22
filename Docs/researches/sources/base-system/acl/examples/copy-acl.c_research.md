# Research: sources/base-system/acl/examples/copy-acl.c

## Purpose
CLI utility sample that copies both access ACL and default ACL from a source file/directory to one or more destination paths.

## Important Symbols/Config
- `progname` global initialized with `basename(argv[0])` for contextual messages.
- Source ACL fetch:
  - `acl_get_file(argv[1], ACL_TYPE_ACCESS)`
  - `acl_get_file(argv[1], ACL_TYPE_DEFAULT)`
- Destination apply loop (`n = 2..argc-1`) uses:
  - `acl_set_file(dst, ACL_TYPE_ACCESS, acl)`
  - `acl_set_file(dst, ACL_TYPE_DEFAULT, default_acl)`
- Returns `ret` to indicate if any destination update failed.

## Dependencies
- C runtime headers: `stdio.h`, `string.h`, `errno.h`, `libgen.h`.
- POSIX ACL API via `sys/acl.h` and link against `-lacl`.

## Integration Role
Demonstrates end-to-end ACL object retrieval and reuse across multiple files; useful as a reference for migration/replication tooling.

## Risks
- Always tries to copy default ACL. For non-directory targets, setting `ACL_TYPE_DEFAULT` can fail and mark operation as partial failure.
- If fetching source default ACL fails, program exits immediately; it does not treat missing default ACL as optional.
- No atomicity across destinations; mixed success can leave inconsistent ACL state.

## Study Notes
- Memory lifecycle is explicit: ACL objects freed once after loop.
- Good example of batched operations with shared ACL handles.
