# Research: sources/base-system/acl/libacl/acl_set_permset.c

## Purpose
Assigns a permission set object to an ACL entry.

## Important symbols/config
- `acl_set_permset(acl_entry_t entry_d, acl_permset_t permset_d)`.
- Copies opaque internal storage field (`entry_obj_p->eperm.i = acl_permset_obj_p->i`).

## Dependencies
- Internal handle conversion for entry and permset.

## Integration role
Mutation primitive used by API callers composing ACL entries from perm templates.

## Risks
- Blind struct assignment bypasses per-bit validation; assumes source permset already valid.

## Study notes
Cheaper than mutating individual bits when replacing whole permission tuple.
