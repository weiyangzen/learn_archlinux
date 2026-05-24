# Folder Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 29
- Direct child folders: 6

## Direct Child Folders

- `sources/arch-packaging/archiso/configs/releng/airootfs/etc/mkinitcpio.conf.d`
- `sources/arch-packaging/archiso/configs/releng/airootfs/etc/mkinitcpio.d`
- `sources/arch-packaging/archiso/configs/releng/airootfs/etc/modprobe.d`
- `sources/arch-packaging/archiso/configs/releng/airootfs/etc/pacman.d`
- `sources/arch-packaging/archiso/configs/releng/airootfs/etc/ssh`
- `sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd`

## Direct File Signals

### `sources/arch-packaging/archiso/configs/releng/airootfs/etc/hostname`

- Status: `OK`
- Defines the default system hostname inside the ArchISO releng `airootfs` image.
- - Content: `archiso`

### `sources/arch-packaging/archiso/configs/releng/airootfs/etc/locale.conf`

- Status: `OK`
- Sets the default locale environment for the ArchISO live system.
- - Content: `LANG=C.UTF-8`

### `sources/arch-packaging/archiso/configs/releng/airootfs/etc/localtime`

- Status: `OK`
- Pins timezone configuration for the live image to UTC via `/etc/localtime`.
- - Path is a symlink: `/etc/localtime -> /usr/share/zoneinfo/UTC`

### `sources/arch-packaging/archiso/configs/releng/airootfs/etc/motd`

- Status: `OK`
- Displays login-time guidance for installing Arch Linux in the live ISO environment.
- - Text includes:

### `sources/arch-packaging/archiso/configs/releng/airootfs/etc/passwd`

- Status: `OK`
- Defines the root account entry for the ArchISO live filesystem.
- - Entry: `root:x:0:0:root:/root:/usr/bin/zsh`

### `sources/arch-packaging/archiso/configs/releng/airootfs/etc/shadow`

- Status: `OK`
- Stores root authentication aging/password metadata for the live image.
- - Entry: `root::14871::::::`


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
