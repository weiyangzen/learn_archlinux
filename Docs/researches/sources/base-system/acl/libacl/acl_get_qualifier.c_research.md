# Research: sources/base-system/acl/libacl/acl_get_qualifier.c

## Purpose
Extracts a copy of user/group qualifier ID from a named ACL entry.

## Important symbols/config
- `acl_get_qualifier(acl_entry_t entry_d)`.
- Valid only for `ACL_USER` and `ACL_GROUP`; other tags -> `EINVAL`.
- Allocates standalone `qualifier_obj` and copies `qid`.

## Dependencies
- Internal object allocator.

## Integration role
Provides POSIX API for reading entry qualifiers without exposing internal entry memory directly.

## Risks
- Caller must `acl_free` returned qualifier object to avoid leaks.

## Study notes
Qualifier is copied, so later entry mutations do not retroactively change returned object.
