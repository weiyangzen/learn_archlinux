# Research: sources/base-system/acl/doc/libacl.txt

## Purpose
Internal design note for `libacl` object model and data-structure strategy.

## Important Symbols / Config / Interfaces
- Internal object classes discussed:
  - ACL object (`acl_t` backing object)
  - ACL entry object (`acl_entry_t`)
  - Permission-set object (`acl_permset_t`)
  - String objects and qualifier objects returned by APIs
- Memory-management contract: objects marked freeable must be released via `acl_free()`.
- Internal conversion/allocator macros:
  - `ext2int()`, `int2ext()`
  - `new_obj_p()`, `new_var_obj_p()`
- Structure integrity marker: `p_magic` with `<object_name>_MAGIC`.
- ACL entry storage: sorted doubly linked list with sentinel-style trick using ACL object head; reordering via `__acl_reorder_obj_p()`.

## Dependencies
- Depends on internal headers (`<lib/libacl.h>` referenced in text) and private struct layout.
- Influences complexity/perf of many user-visible API operations.

## Integration Role
Explains why library internals look pseudo-object-oriented in C and how pointer indirection/sentinel list design supports POSIX API semantics.

## Risks / Watchpoints
- O(n^2) reorder path noted explicitly; acceptable for small ACLs but a scaling risk for atypically large ACL sets.
- Sentinel/list aliasing trick is fragile; incorrect field access can corrupt structure invariants.
- Document appears historical and may not exactly match modern source internals.

## Study Notes
- Use as conceptual map when debugging memory/object lifetime issues in `libacl`.
- Confirm any internal symbol names against current headers before making structural refactors.
