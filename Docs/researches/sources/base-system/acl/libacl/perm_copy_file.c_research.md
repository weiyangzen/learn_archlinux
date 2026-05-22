# Research: sources/base-system/acl/libacl/perm_copy_file.c

## Purpose
Copies permissions between filesystem paths, including access ACL and directory default ACL when available.

## Important symbols/config
- Main API: `perm_copy_file(const char *src_path, const char *dst_path, struct error_context *ctx)`.
- Helper `set_acl` applies access ACL from mode and clears/sets default ACL depending on directory semantics.
- For directories, also copies default ACL (`ACL_TYPE_DEFAULT`), with `acl_delete_def_file` optimization when source default ACL is empty.
- Uses `__acl_apply_mask_to_mode` and chmod fallback when ACL set fails.

## Dependencies
- ACL getters/setters, delete/default ACL APIs, `stat`, `chmod`.
- Feature macro shims similar to `perm_copy_fd.c`.
- `error_context` quote/error helpers.

## Integration role
Path-based permission replication utility for cp/install-like workflows.

## Risks
- Same duplicate declaration issue in local `acl_entries` shim branch.
- ACL unsupported fallback degrades to mode-only copy, losing named entries/default ACL semantics.
- Multiple syscall steps can leave partial state if intermediate operations fail.

## Study notes
Directory handling is richer than FD variant because it explicitly attempts default ACL transfer.
