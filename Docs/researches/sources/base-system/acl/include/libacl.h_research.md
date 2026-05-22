# Research: sources/base-system/acl/include/libacl.h

## Purpose
Public libacl extension header layered on `<sys/acl.h>` with convenience APIs, comparison/check helpers, text formatting options, and permission-copy utilities.

## Important symbols/config
- Includes `<sys/acl.h>` and provides additive API.
- Text output option flags for `acl_to_any_text`:
- `TEXT_SOME_EFFECTIVE`, `TEXT_ALL_EFFECTIVE`
- `TEXT_SMART_INDENT`
- `TEXT_NUMERIC_IDS`
- `TEXT_ABBREVIATE`
- Validation/error classes for `acl_check`:
- `ACL_MULTI_ERROR`, `ACL_DUPLICATE_ERROR`, `ACL_MISS_ERROR`, `ACL_ENTRY_ERROR`.
- Core helpers:
- Conversion/equivalence: `acl_from_mode`, `acl_equiv_mode`.
- Capability checks: `acl_extended_file`, `acl_extended_file_nofollow`, `acl_extended_fd`.
- Introspection: `acl_entries`, `acl_get_perm`, `acl_cmp`, `acl_error`.
- Copy support:
- `perm_copy_file`, `perm_copy_fd` using forward-declared `struct error_context`.

## Dependencies
- Depends on base ACL types and contracts from `acl.h`.
- `perm_copy_*` depends on an external/internal error reporting context definition.
- Uses `EXPORT` symbol decoration flow from build system.

## Integration role
Supplies higher-level ergonomic and diagnostic APIs above the strict POSIX surface, and supports ACL/permission replication workflows used by tools/utilities.

## Risks
- Flag combinations in `acl_to_any_text` can change output stability; parsers depending on exact format may be fragile.
- `struct error_context` is opaque here; mismatch with implementation can cause ABI/API friction.
- Multiple “extended ACL present” probes (`file`, `fd`, `nofollow`) must remain semantically consistent.

## Study notes
- This header is the main “value-add” layer for libacl beyond POSIX baseline.
- Error-class constants imply `acl_check` can emit categorized structural ACL diagnostics, useful in tooling.
