# Research: sources/base-system/acl/libacl/perm_copy_fd.c

## Purpose
Copies permission metadata (mode + access ACL) from source FD/path to destination FD/path, with graceful fallback when ACLs unsupported.

## Important symbols/config
- Main API: `perm_copy_fd(const char *src_path, int src_fd, const char *dst_path, int dst_fd, struct error_context *ctx)`.
- Helpers/fallbacks:
  - local `acl_entries` shim if missing,
  - local `acl_from_mode` shim if needed,
  - `set_acl_fd` uses `acl_set_fd` then fallback `fchmod`.
- Uses `__acl_apply_mask_to_mode` when ACL set fails to keep group bits aligned.

## Dependencies
- ACL APIs (`acl_get_fd`, `acl_set_fd`, `acl_free`, etc.) via feature macros.
- `stat/fstat`, `fchmod`, errno (`ENOSYS`, `ENOTSUP`).
- Error reporting and quoting via `error_context` helpers.

## Integration role
Used by tooling that duplicates file permissions while preserving ACL semantics when possible.

## Risks
- Contains duplicate local variable declaration in fallback `acl_entries` shim (`int entries` twice), which may rely on macro branches to avoid compile issues.
- Falls back to mode bits when ACL operations unsupported, potentially losing rich ACL data.

## Study notes
Error path design tries to preserve actionable context (`src_path` vs `dst_path`) for diagnostics.
