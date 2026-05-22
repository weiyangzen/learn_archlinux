# Research: sources/base-system/btrfs-progs/cmds/props.h

## Purpose
Defines the property subsystem contract used by `property.c`: object type flags, handler signature, and handler metadata table type.

## Important Symbols / Config
- `enum prop_object_type` bitmasks:
  - `prop_object_dev`, `prop_object_root`, `prop_object_subvol`, `prop_object_inode`.
- `prop_handler_t` callback signature:
  - `(type, object, name, value, force)`.
- `struct prop_handler`:
  - `name`, `desc`, `read_only`, `types`, `handler`.
- `extern const struct prop_handler prop_handlers[]`.

## Dependencies
- Minimal: only `<stdbool.h>`.

## Integration Role
Shared ABI between property command parser/dispatcher and concrete property implementations.

## Risks / Edge Cases
- Type bitmask overlaps are valid; callers must disambiguate at runtime.
- `read_only` policy depends on parser honoring it before handler invocation.

## Study Notes
- Keep handler definitions synchronized with docs/help text, since this table is the effective property registry.
