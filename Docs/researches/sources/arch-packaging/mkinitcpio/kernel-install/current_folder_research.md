# Folder Research: sources/arch-packaging/mkinitcpio/kernel-install

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/mkinitcpio/kernel-install/50-mkinitcpio.install`

- Status: `OK`
- `50-mkinitcpio.install` is a `kernel-install` plugin script that conditionally invokes `mkinitcpio` during kernel `add` operations to generate either an initramfs (`bls` layout) or a unified kernel image path (`uki` l...
- - `COMMAND="${1:?}"`: required first positional argument; only `add` is handled.

### `sources/arch-packaging/mkinitcpio/kernel-install/meson.build`

- Status: `OK`
- Defines Meson install-time logic for the `kernel-install` integration script, conditionally installing `50-mkinitcpio.install` when kernel-install support is desired.
- - `if want_kernel_install`: feature gate deciding whether this integration artifact is installed.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
