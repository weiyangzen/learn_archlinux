# Folder Research: sources/arch-packaging/archiso/configs/releng/efiboot/loader/entries

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archiso/configs/releng/efiboot/loader/entries/01-archiso-linux.conf`

- Status: `OK`
- Systemd-boot entry for the default Arch ISO UEFI boot path. It defines the standard installer kernel/initramfs and core Archiso discovery parameters.
- - `title`: Human-facing boot menu label for the regular install medium.

### `sources/arch-packaging/archiso/configs/releng/efiboot/loader/entries/02-archiso-speech-linux.conf`

- Status: `OK`
- Systemd-boot entry for Arch ISO UEFI boot with accessibility speech support enabled.
- - `title`: Marks this option as “with speech” for user selection.

### `sources/arch-packaging/archiso/configs/releng/efiboot/loader/entries/03-archiso-memtest86+x64.conf`

- Status: `OK`
- Systemd-boot UEFI menu entry to launch Memtest86+ as a standalone EFI application (x64), separate from the Linux installer boot path.
- - `title Memtest86+`: Menu label for memory diagnostics.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
