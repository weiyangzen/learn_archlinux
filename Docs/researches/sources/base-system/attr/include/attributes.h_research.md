# Research: sources/base-system/attr/include/attributes.h

## Purpose
Primary C API header for legacy libattr extended attribute operations, modeled for IRIX compatibility. It defines attribute data structures, operation flags, and function prototypes for path- and fd-based xattr access.

## Important Symbols / Config
- Compatibility:
  - `ENOATTR` fallback to `ENODATA`.
- Limits:
  - `ATTR_MAX_VALUELEN` = `64*1024`.
  - `ATTR_MAX_MULTIOPS` = `128`.
- Operation flags:
  - Common: `ATTR_DONTFOLLOW`, `ATTR_ROOT`, `ATTR_TRUST`, `ATTR_SECURE`.
  - Set-specific: `ATTR_CREATE`, `ATTR_REPLACE`.
- Listing structures/macros:
  - `attrlist_t`, `attrlist_ent_t`, `attrlist_cursor_t`.
  - `ATTR_ENTRY(buffer, index)` for offset-based traversal.
- Multi-op API:
  - `attr_multiop_t` with `am_opcode`, `am_error`, name/value pointers, length/flags.
  - opcodes: `ATTR_OP_GET`, `ATTR_OP_SET`, `ATTR_OP_REMOVE`.
- Prototypes (`EXPORT`):
  - Single ops: `attr_get/attr_getf`, `attr_set/attr_setf`, `attr_remove/attr_removef`, `attr_list/attr_listf`.
  - Batched ops: `attr_multi/attr_multif`.
- All API entry points are marked deprecated with direction to Linux xattr syscalls/wrappers (`getxattr`, `setxattr`, etc.).

## Dependencies
- `<stdint.h>`.
- Error code namespace for `ENODATA`/`ENOATTR`.
- `EXPORT` macro expected from build environment and rewritten during installed-header generation.

## Integration Role
Defines the external ABI surface used by applications and by other project headers (`libattr.h` users may combine these calls with copy helpers). It is the canonical contract for legacy attr tooling and compatibility layers.

## Risks
- Deprecated interface can encourage migration debt if still used by consumers.
- Fixed max value size may diverge from kernel/filesystem realities; callers must handle `E2BIG`.
- Manual buffer and cursor handling in list/multi APIs increases misuse risk (alignment, length bookkeeping, pointer validity).

## Study Notes
- Header encodes both historical API compatibility and modern migration guidance.
- `ATTR_ENTRY` plus packed variable-length layout is performance-oriented but brittle without strict bounds checks.
