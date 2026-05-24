# Folder Research: sources/arch-packaging/mkinitcpio/udev

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/mkinitcpio/udev/01-memdisk.rules`

- Status: `OK`
- This udev rule handles RAM-backed memdisk MTD block devices during early boot. It detects `mtdblock*` devices with `ATTRS{name}=="memdisk"` and `ATTRS{type}=="ram"`, then creates stable symlinks so mkinitcpio environm...
- - Match gate: `ACTION=="add|change"`, `SUBSYSTEM=="block"`, `KERNEL=="mtdblock*"`.

### `sources/arch-packaging/mkinitcpio/udev/69-dm-lvm.rules`

- Status: `OK`
- This rule orchestrates LVM physical volume auto-discovery and activation in udev events. It limits scanning to validated LVM PV devices and conditionally triggers `lvm pvscan` in background for supported event/device...
- - Global exits:

### `sources/arch-packaging/mkinitcpio/udev/meson.build`

- Status: `OK`
- Defines the mkinitcpio `udev` subdirectory install step for bundled udev rules. It enumerates rule files and installs them into mkinitcpio’s udev library location through Meson `configure_file`.
- - `udev_rules` array:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
