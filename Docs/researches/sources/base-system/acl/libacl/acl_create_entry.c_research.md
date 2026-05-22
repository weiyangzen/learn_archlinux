# Research: sources/base-system/acl/libacl/acl_create_entry.c

## Purpose
Creates new ACL entry objects and appends them to the ACL ring; exposes public `acl_create_entry`.

## Important symbols/config
- Internal `__acl_create_entry_obj(acl_obj *acl_obj_p)` allocates from prealloc pool or malloc.
- Initializes ring links (`eprev/enext`), container pointer, and default undefined entry state.
- Public `acl_create_entry(acl_t *acl_p, acl_entry_t *entry_p)` validates pointers and returns external handle.

## Dependencies
- Internal object allocator macros and entry initializer macro.

## Integration role
Foundation for any ACL assembly process (parser, user API calls, dup/copy flows).

## Risks
- Appending before semantic initialization means malformed intermediate entries can exist until caller fills fields.
- Pointer-argument API requires careful null handling by callers.

## Study notes
Preallocation strategy reduces small allocation churn when expected entry count is known.
