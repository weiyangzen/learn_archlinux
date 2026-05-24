# Folder Research: sources/arch-packaging/mkinitcpio-archiso/hooks

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/mkinitcpio-archiso/hooks/archiso`

- Status: `OK`
- Primary archiso initramfs hook that configures boot parameters, locates/mounts the ISO payload, verifies integrity/signatures, and mounts the live root using either dm-snapshot (`airootfs.img`) or overlayfs.
- - Entry points:

### `sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_loop_mnt`

- Status: `OK`
- Optional chain hook for booting archiso from an image file stored on another block device. It mounts the backing device, creates a loop device from `img_loop`, and then delegates to the core `archiso_mount_handler`.
- - `run_hook()`:

### `sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_pxe_common`

- Status: `OK`
- Shared PXE networking hook that configures early network access from kernel `ip=` args, supports `BOOTIF` NIC selection, exports PXE server metadata, and handles late-stage network teardown/resolver propagation.
- - `run_hook()`:

### `sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_pxe_http`

- Status: `OK`
- PXE HTTP transport hook that downloads archiso rootfs artifacts into tmpfs (`httpspace`), bind-mounts them as boot media, and hands control to the main `archiso_mount_handler`.
- - `run_hook()`:

### `sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_pxe_nbd`

- Status: `OK`
- PXE NBD transport hook that connects `/dev/nbd0` to remote NBD export and then boots via standard archiso mount path.
- - `run_earlyhook()`:

### `sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_pxe_nfs`

- Status: `OK`
- PXE NFS transport hook that mounts an NFS export as `/run/archiso/bootmnt` and then delegates rootfs handling to `archiso_mount_handler`.
- - `run_hook()`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
