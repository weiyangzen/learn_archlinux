# Folder Research: sources/arch-packaging/mkinitcpio/mkinitcpio.d

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 3
- Recursive files: 3
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/mkinitcpio/mkinitcpio.d/example.preset`

- Status: `OK`
- Template-style example preset for `mkinitcpio` showing how to define one or more build presets (`default`, `fallback`) and shared/global keys (`ALL_*`) for initramfs and UKI generation.
- - `PRESETS=('default' 'fallback')`: declares active preset names.

### `sources/arch-packaging/mkinitcpio/mkinitcpio.d/hook.preset`

- Status: `OK`
- Package preset template used for kernel packages, parameterized with `%PKGBASE%`, intended to be configured during build/install so each kernel package gets matching mkinitcpio preset defaults.
- - `%PKGBASE%` placeholders in paths (e.g., kernel and image names) for package-specific substitution.

### `sources/arch-packaging/mkinitcpio/mkinitcpio.d/meson.build`

- Status: `OK`
- Meson build fragment that installs mkinitcpio preset templates (`example.preset`, `hook.preset`) conditionally when preset installation is enabled.
- - `presets = ['example.preset', 'hook.preset']`: authoritative local preset file list.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
