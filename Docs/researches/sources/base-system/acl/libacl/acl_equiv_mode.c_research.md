# Research: sources/base-system/acl/libacl/acl_equiv_mode.c

## Purpose
Determines whether an ACL is equivalent to plain Unix mode bits and optionally computes resulting mode.

## Important symbols/config
- `acl_equiv_mode(acl_t acl, mode_t *mode_p)`.
- Maps `ACL_USER_OBJ/GROUP_OBJ/OTHER` perms into mode bits.
- Marks non-equivalence when mask or named user/group entries are present.
- If mask exists, replaces group mode bits with mask perms.

## Dependencies
- Internal ACL traversal and `sys/stat.h` mode macros.

## Integration role
Bridge for interoperability between ACL-aware and mode-only code paths.

## Risks
- Returns `not_equiv` (`0/1`) and `-1` for errors; callers must distinguish carefully.

## Study notes
Even when not equivalent, function still produces a mode projection if `mode_p` is non-null.
