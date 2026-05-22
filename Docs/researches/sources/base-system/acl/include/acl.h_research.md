# Research: sources/base-system/acl/include/acl.h

## Purpose
Primary public POSIX ACL API header (`sys/acl.h` style) defining core ACL types, constants, and object/entry/permission/file operations.

## Important symbols/config
- Opaque handle types: `acl_t`, `acl_entry_t`, `acl_permset_t` (forward-declared structs).
- Core enums/constants:
- Permission bits: `ACL_READ`, `ACL_WRITE`, `ACL_EXECUTE`.
- Tag types: `ACL_USER_OBJ`, `ACL_USER`, `ACL_GROUP_OBJ`, `ACL_GROUP`, `ACL_MASK`, `ACL_OTHER`.
- ACL types: `ACL_TYPE_ACCESS`, `ACL_TYPE_DEFAULT`.
- Iteration markers: `ACL_FIRST_ENTRY`, `ACL_NEXT_ENTRY`.
- Major API families:
- ACL lifecycle/validation: `acl_init`, `acl_dup`, `acl_free`, `acl_valid`.
- Entry manipulation: `acl_create_entry`, `acl_delete_entry`, `acl_get_entry`, `acl_copy_entry`.
- Permission set operations: `acl_add_perm`, `acl_delete_perm`, `acl_clear_perms`, `acl_get_permset`, `acl_set_permset`, `acl_calc_mask`.
- Tag/qualifier operations: `acl_get_tag_type`, `acl_set_tag_type`, `acl_get_qualifier`, `acl_set_qualifier`.
- Serialization/text: `acl_copy_ext`, `acl_copy_int`, `acl_from_text`, `acl_to_text`, `acl_size`.
- Filesystem I/O: `acl_get_fd`, `acl_set_fd`, `acl_get_file`, `acl_set_file`, `acl_delete_def_file`.

## Dependencies
- Includes `<sys/types.h>` for `id_t`, `ssize_t`, etc.
- Uses `EXPORT` decoration expected to be defined by build context and rewritten for installed headers.
- ABI coupling with implementation structures hidden behind opaque pointers.

## Integration role
Defines the canonical ACL contract consumed by applications and by libacl helper APIs. Other headers (`libacl.h`) extend this base contract.

## Risks
- Bitmask values and semantic constants form ABI expectations; changing them breaks compatibility.
- Opaque pointer ABI can hide layout changes, but function signatures are stable surface and must remain backward-compatible.
- `acl_get_qualifier` ownership semantics rely on caller using `acl_free`; misuse risks leaks.

## Study notes
- Header aligns with POSIX ACL nomenclature and section comments (`23.x.x`) for standards traceability.
- Split between object-level ACL and filesystem-bound ACL operations suggests clean layering of in-memory model vs persistence.
