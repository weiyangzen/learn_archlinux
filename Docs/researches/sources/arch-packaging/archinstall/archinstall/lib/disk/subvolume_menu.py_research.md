# Research: sources/arch-packaging/archinstall/archinstall/lib/disk/subvolume_menu.py

## Purpose
Small list-management menu for CRUD operations on Btrfs subvolume definitions (`name` + `mountpoint`).

## Important Symbols / Config
- `SubvolumeMenu(ListManager[SubvolumeModification])`.
- Actions: add, edit, delete.
- `_add_subvolume()` prompts for subvolume name and mountpoint (`prompt_dir`).
- `handle_action()` performs replace-by-name semantics to keep names unique.

## Dependencies
- TUI input/list framework (`Input`, `ListManager`, `ResultType`).
- Model class `SubvolumeModification`.
- Path validation via `prompt_dir`.

## Integration Role
- Invoked from `partitioning_menu` and indirectly by default-layout workflows to manage Btrfs subvolume plan details.
- Produces data consumed later by `device_handler.create_btrfs_volumes()` / `create_lvm_btrfs_subvolumes()`.

## Risks
- On `ResultType.Reset` in `_add_subvolume()`, it raises `ValueError('Unhandled result type')`; this is explicit but not user-friendly.
- Duplicate detection is name-based only; different mountpoints with same subvolume name are overwritten.

## Study Notes
- Uses straightforward immutable-style replacement (filter then append) instead of in-place mutation.
- Prompt flow intentionally allows skip to keep preset unchanged.
