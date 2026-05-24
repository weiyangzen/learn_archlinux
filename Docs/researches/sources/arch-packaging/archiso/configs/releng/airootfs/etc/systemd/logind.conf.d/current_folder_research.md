# Folder Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/logind.conf.d

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 1
- Recursive files: 1
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/logind.conf.d/do-not-suspend.conf`

- Status: `OK`
- This systemd-logind drop-in disables hardware-triggered suspend/hibernate actions in the ArchISO `releng` live environment. It ensures the live system stays active even if users press power-management keys or close a...
- - `[Login]`: Section for `systemd-logind` behavior.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
