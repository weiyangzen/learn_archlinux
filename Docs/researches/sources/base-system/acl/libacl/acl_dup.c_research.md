# Research: sources/base-system/acl/libacl/acl_dup.c

## Purpose
Creates a deep copy of an ACL object and its entries.

## Important symbols/config
- `acl_dup(acl_t acl)` allocates destination with prealloc count equal to source `aused`.
- Copies each entry’s tag/qualifier/perm fields.

## Dependencies
- Internal init/create/free helpers and ring traversal.

## Integration role
Used for safe ACL transformations without mutating original handle.

## Risks
- Copy loop assumes source ACL ring is intact; corrupted source may propagate issues.

## Study notes
No post-copy reorder is needed because insertion order follows source traversal.
