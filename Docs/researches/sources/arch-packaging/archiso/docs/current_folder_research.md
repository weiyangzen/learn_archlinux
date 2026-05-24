# Folder Research: sources/arch-packaging/archiso/docs

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archiso/docs/README.profile.rst`

- Status: `OK`
- Defines the Archiso profile contract for image building. It explains required/optional profile files, build and boot mode knobs in `profiledef.sh`, package list files, pacman config behavior overrides, rootfs overlay...
- - `profiledef.sh` core identity fields: `iso_name`, `iso_label`, `iso_publisher`, `iso_application`, `iso_version`, `install_dir`.

### `sources/arch-packaging/archiso/docs/README.transfer.rst`

- Status: `OK`
- Documents practical methods to transfer generated Arch Linux ISO images to boot media, covering optical burn, direct isohybrid write, UEFI file-system transposition, and BIOS-manual formatting workflows.
- - ISO naming convention: `archlinux-YYYY.MM.DD-x86_64.iso`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
