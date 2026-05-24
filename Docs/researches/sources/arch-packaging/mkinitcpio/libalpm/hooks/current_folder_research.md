# Folder Research: sources/arch-packaging/mkinitcpio/libalpm/hooks

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/mkinitcpio/libalpm/hooks/60-mkinitcpio-remove.hook`

- Status: `OK`
- This libalpm hook triggers initramfs cleanup before a transaction when kernel images or mkinitcpio packages are being removed. It ensures stale initcpio artifacts are removed in sync with kernel/package removal operat...
- - `[Trigger]` `Type = Path`, `Operation = Remove`, `Target = usr/lib/modules/*/vmlinuz`

### `sources/arch-packaging/mkinitcpio/libalpm/hooks/90-mkinitcpio-install.hook`

- Status: `OK`
- This libalpm hook updates linux initcpios after package transactions. It captures kernel/module/initcpio toolchain and boot-critical binary changes, then invokes mkinitcpio rebuild logic.
- - Trigger block 1 (`Type = Path`, `Operation = Install/Upgrade/Remove`) watches:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
