# Folder Research: sources/arch-packaging/archiso/configs/releng/airootfs/root

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 3
- Direct child folders: 1

## Direct Child Folders

- `sources/arch-packaging/archiso/configs/releng/airootfs/root/.gnupg`

## Direct File Signals

### `sources/arch-packaging/archiso/configs/releng/airootfs/root/.automated_script.sh`

- Status: `OK`
- Boot-time helper for Archiso releng live environment that conditionally runs a user-specified automation script from kernel cmdline (`script=`), either by downloading it or copying it locally, then executing it on TTY1.
- - `script_cmdline()`: parses `/proc/cmdline`, returns value of first `script=*` parameter.

### `sources/arch-packaging/archiso/configs/releng/airootfs/root/.zlogin`

- Status: `OK`
- Root Zsh login hook for Archiso releng airootfs. It applies an accessibility shell option when requested via kernel cmdline and then invokes the automated startup script wrapper.
- - Accessibility gate:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
