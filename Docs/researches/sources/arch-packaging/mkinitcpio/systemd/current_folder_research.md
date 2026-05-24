# Folder Research: sources/arch-packaging/mkinitcpio/systemd

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/mkinitcpio/systemd/meson.build`

- Status: `OK`
- This Meson fragment conditionally installs a systemd service used by mkinitcpio for shutdown ramfs generation, and wires it into multiple shutdown-related targets.
- - `want_systemd.enabled()`: gate; if false, `subdir_done()` exits this subdir early.

### `sources/arch-packaging/mkinitcpio/systemd/mkinitcpio-generate-shutdown-ramfs.service`

- Status: `OK`
- Defines a systemd oneshot service that generates a shutdown ramfs using mkinitcpio immediately before shutdown, when a runtime shutdown config exists.
- - Unit ordering and activation:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
