# Research: sources/base-system/acl/libacl/acl_calc_mask.c

## Purpose
Computes/recomputes ACL mask entry permissions from group-class entries.

## Important symbols/config
- `acl_calc_mask(acl_t *acl_p)`.
- Aggregates permissions from `ACL_USER`, `ACL_GROUP_OBJ`, `ACL_GROUP` entries.
- Creates `ACL_MASK` entry if missing, then reorders with `__acl_reorder_entry_obj_p`.

## Dependencies
- Internal ACL object iteration and entry creation helper.
- Public pointer-style API contract (`acl_t *`).

## Integration role
Key correctness operation before applying ACLs where mask semantics must reflect effective group-class rights.

## Risks
- Treats unknown tags as `EINVAL`; malformed ACL objects fail hard.
- Caller passes pointer-to-handle; null pointer mistakes are common integration bug.

## Study notes
Mask generation excludes `ACL_USER_OBJ` and `ACL_OTHER`, matching POSIX ACL model.
