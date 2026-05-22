# Research: sources/base-system/acl/libacl/acl_set_tag_type.c

## Purpose
Sets ACL entry tag type with validation against supported POSIX ACL tag constants.

## Important symbols/config
- `acl_set_tag_type(acl_entry_t entry_d, acl_tag_t tag_type)`.
- Allows: `ACL_USER_OBJ`, `ACL_USER`, `ACL_GROUP_OBJ`, `ACL_GROUP`, `ACL_MASK`, `ACL_OTHER`.
- Reorders entry after tag update.

## Dependencies
- Internal entry conversion and reorder helper.

## Integration role
Core tag mutation API used during ACL editing/parsing.

## Risks
- Changing tag does not auto-adjust qualifier validity; caller may need subsequent qualifier updates.

## Study notes
Rejects unknown tags early with `EINVAL`, preserving canonical tag domain.
