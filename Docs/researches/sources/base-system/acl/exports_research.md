# Research: sources/base-system/acl/exports

## Purpose
GNU ld/libtool symbol version script for `libacl`, defining exported API sets by ABI version namespace and hiding internal symbols.

## Important Symbols / Config
- Version block `ACL_1.0` exports POSIX draft ACL APIs and Linux extensions.
- Version block `ACL_1.1` (inherits `ACL_1.0`) adds:
  - `perm_copy_fd`
  - `perm_copy_file`
- Version block `ACL_1.2` (inherits `ACL_1.1`) adds:
  - `acl_extended_file_nofollow`
- `local: *;` in `ACL_1.0` marks non-listed symbols as internal/private.

## Dependencies
- Consumed by linker/libtool build rules in library module build files.
- Must stay aligned with implemented symbols in `libacl` sources and installed headers.

## Integration Role
- Enforces ABI stability and controlled symbol exposure across releases.
- Documents API evolution timeline via versioned symbol namespaces.

## Risks
- Missing new public symbols here can cause runtime/link-time availability issues despite implementation.
- Incorrectly exported internal symbols can create accidental ABI commitments.

## Study Notes
- File reflects dual scope: baseline POSIX interface plus Linux-specific extension growth.
- Explicit inheritance chain (`ACL_1.2` -> `ACL_1.1` -> `ACL_1.0`) is key for backward compatibility.
