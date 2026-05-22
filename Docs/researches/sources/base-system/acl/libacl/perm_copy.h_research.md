# Research: sources/base-system/acl/libacl/perm_copy.h

## Purpose
Feature-override header for permission-copy utilities, forcing availability macros for ACL-related APIs.

## Important symbols/config
- Defines `HAVE_ACL_*` and related config flags to `1` for key ACL functions/headers.
- Includes `config.h` and `misc.h` afterward.

## Dependencies
- Build system injects this header globally via `-include` (see `Makemodule.am`).

## Integration role
Stabilizes compilation of `perm_copy_fd.c` and `perm_copy_file.c` by ensuring expected feature branches are enabled.

## Risks
- Hardcoding feature macros can conflict with true platform capabilities if misused outside intended build context.

## Study notes
This is effectively a compatibility shim controlling preprocessor behavior project-wide for these modules.
