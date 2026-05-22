# Research: sources/base-system/btrfs-progs/cmds/property.c

## Purpose
Implements `btrfs property` command group (`get`, `set`, `list`) and property handlers for `ro`, `label`, and `compression`.

## Important Symbols / Config
- Property handlers table: `prop_handlers[]` with object-type mask and callback.
- Implemented handlers:
  - `prop_read_only`: subvolume read-only get/set using libbtrfsutil; force path can clear `received_uuid`.
  - `prop_label`: filesystem label get/set wrappers.
  - `prop_compression`: inode xattr handler (`btrfs.<name>` via `fgetxattr/fsetxattr`).
- Object type inference:
  - `autodetect_object_types` based on fsid checks/stat and root/subvol heuristics.
- Parsing pipeline:
  - `parse_args` handles `-t` type and `-f` force;
  - `setget_prop` validates compatibility/ambiguity and dispatches handler.

## Dependencies
- libbtrfsutil for subvolume state
- xattr/ioctl/open/filesystem utility helpers and command framework.

## Integration Role
Provides user-facing metadata/property control for Btrfs objects across inode/subvolume/fs/device contexts.

## Risks / Edge Cases
- Type autodetection can be ambiguous; command requires explicit `-t` in that case.
- `ro` force path can disrupt incremental send assumptions by clearing `received_uuid`.
- Compression property relies on xattr support and can silently treat missing attribute as non-error.

## Study Notes
- Safety messaging around `received_uuid` is explicit and operationally important.
- Command supports both explicit type and inferred type workflows.
