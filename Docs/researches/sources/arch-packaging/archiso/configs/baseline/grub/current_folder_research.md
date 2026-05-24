# Folder Research: sources/arch-packaging/archiso/configs/baseline/grub

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archiso/configs/baseline/grub/grub.cfg`

- Status: `OK`
- This is the baseline Archiso GRUB main configuration used when booting the ISO directly. It initializes GRUB modules, configures console/serial I/O, builds platform-aware menu entries, and launches the Arch Linux kern...
- - Module loading: `insmod part_gpt`, `part_msdos`, `fat`, `iso9660`, `ntfs`, `ntfscomp`, `exfat`, `udf`.

### `sources/arch-packaging/archiso/configs/baseline/grub/loopback.cfg`

- Status: `OK`
- This GRUB config targets loopback ISO booting (for example, booting an Arch ISO file from an existing disk via GRUB). It locates the ISO file, extracts filesystem UUID context, and boots the same Archiso kernel/initra...
- - ISO discovery flow:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
