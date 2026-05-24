# Folder Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/pacman.d/hooks

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archiso/configs/releng/airootfs/etc/pacman.d/hooks/uncomment-mirrors.hook`

- Status: `OK`
- This pacman hook enables HTTPS mirror lines in `/etc/pacman.d/mirrorlist` after `pacman-mirrorlist` is installed or upgraded. The top comment (`remove from airootfs!`) marks it as build-time customization intended to...
- - `[Trigger]`

### `sources/arch-packaging/archiso/configs/releng/airootfs/etc/pacman.d/hooks/zzzz99-remove-custom-hooks-from-airootfs.hook`

- Status: `OK`
- This pacman hook removes custom hook files used only during ISO construction (workaround for FS#49347) so they are not active when `pacstrap` is run in the live system.
- - `[Trigger]`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
