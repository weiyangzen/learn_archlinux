# Research: sources/base-system/attr/exports

## Purpose
GNU ld version-script style export map defining public symbols and symbol-version history for `libattr` ABI.

## Important Symbols / Config
- Version namespaces and inheritance chain:
  - `ATTR_1.0` base exports for xattr syscalls and SGI IRIX compatibility APIs.
  - `ATTR_1.1` adds `attr_copy_fd`, `attr_copy_file`, `attr_copy_check_permissions` and inherits `ATTR_1.0`.
  - `ATTR_1.2` adds `attr_list`, `attr_listf` and inherits `ATTR_1.1`.
  - `ATTR_1.3` adds `attr_copy_action` and inherits `ATTR_1.2`.
- `local: *;` hides all other non-listed symbols from public ABI.

## Dependencies
- Consumed by linker/build logic in libattr build modules (not in this file but referenced via distribution and build setup).
- Works with toolchain support for version scripts/symbol versioning.

## Integration Role
Provides ABI stability and controlled symbol visibility for shared library releases across multiple historical API generations.

## Risks
- Accidental symbol removals or namespace edits can introduce ABI breaks.
- Toolchains without full symbol versioning support may require fallback handling.
- Historical compatibility APIs (SGI IRIX layer) increase maintenance surface.

## Study Notes
- Export map reveals dual API intent: Linux xattr syscalls plus legacy SGI compatibility wrappers.
- `ATTR_1.3` being additive preserves backward runtime linking for older consumers.
