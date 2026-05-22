# Research: sources/base-system/acl/libacl/acl_init.c

## Purpose
Initializes ACL objects, including optional preallocated entry storage.

## Important symbols/config
- Internal `__acl_init_obj(int count)` sets ring sentinel, cursor, and prealloc window.
- Public `acl_init(int count)` validates non-negative count and returns external handle.

## Dependencies
- Internal object allocation macros.

## Integration role
Entry point for new ACL construction and used by multiple import/copy routines.

## Risks
- Prealloc block allocation failure falls back to NULL pointers; later entry creation switches to malloc, so behavior is tolerant but not explicit.

## Study notes
Preallocated entries are consumed from end toward start via decrementing `aprealloc_end`.
