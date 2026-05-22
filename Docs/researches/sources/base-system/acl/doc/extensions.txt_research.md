# Research: sources/base-system/acl/doc/extensions.txt

## Purpose
Describes non-POSIX extension APIs exposed by ACL user library via `<acl/libacl.h>`.

## Important Symbols / Config / Interfaces
- Header requirements:
  - Standard POSIX ACL APIs in `<sys/acl.h>`.
  - Extensions in `<acl/libacl.h>`.
- Extended functions documented:
  - `acl_to_any_text()`
  - `acl_entry_to_any_str()`
  - `acl_cmp()`
  - `acl_check()`
  - `acl_equiv_mode()`
  - `acl_entries()`
  - `acl_error()`
  - `acl_get_perm()`
- Behavioral notes include return conventions and `errno`/error-code usage.

## Dependencies
- Requires linking against ACL library (`libacl`, text mentions `libacl.a`).
- Ties to ACL text/format conversion and validation facilities.

## Integration Role
Bridges gap between strict POSIX interfaces and practical Linux ACL tooling needs; enables richer formatting/validation/comparison workflows used by utilities.

## Risks / Watchpoints
- Non-standard extensions reduce portability across non-Linux/non-libacl platforms.
- Some interfaces combine positive return codes with `-1`/`errno` failure patterns; callers must handle both correctly.

## Study Notes
- For portable code paths, isolate extension usage behind adapters and keep fallback POSIX paths.
- Review how `ACL_MASK` handling affects displayed effective permissions when using text helpers.
