# Research: sources/base-system/acl/man/man3/acl_add_perm.3

## Purpose
Documents `acl_add_perm(3)`, which adds one permission bit to an ACL permission set.

## Important symbols/config
- Function: `int acl_add_perm(acl_permset_t permset_d, acl_perm_t perm)`.
- Valid permission constants: `ACL_READ`, `ACL_WRITE`, `ACL_EXECUTE`.
- Idempotent behavior: adding an already-present bit is not an error.
- Error focus: `EINVAL` for invalid permset descriptor or invalid permission value.

## Dependencies
- Headers: `sys/types.h`, `sys/acl.h`.
- Library: `libacl` (`-lacl`).
- Works with `acl_get_permset`, `acl_delete_perm`, `acl_clear_perms`.

## Integration role
Low-level mutator used while constructing/modifying ACL entries before persistence via `acl_set_file`/`acl_set_fd`.

## Risks
- Passing non-entry-backed `permset_d` causes failure.
- Callers may forget mask semantics and expect granted rights to be effective without `ACL_MASK` checks.

## Study notes
Pair with `acl_get_perm(3)` for verification and `acl_calc_mask(3)` in workflows that introduce named users/groups.
