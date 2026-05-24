# Folder Research: sources/arch-packaging/mkinitcpio-archiso/install

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/mkinitcpio-archiso/install/archiso`

- Status: `OK`
- Defines the mkinitcpio install hook for core `archiso` boot support. Its `build()` function populates initramfs with block/loop/overlay capabilities, helper binaries, udev rules, and optional trust material for signat...
- - `build()`: main install-time entrypoint used by mkinitcpio.

### `sources/arch-packaging/mkinitcpio-archiso/install/archiso_loop_mnt`

- Status: `OK`
- Minimal mkinitcpio install hook for loop-device boot path support. It only ensures the associated runtime script is packed.
- - `build()`: calls `add_runscript` only.

### `sources/arch-packaging/mkinitcpio-archiso/install/archiso_pxe_common`

- Status: `OK`
- Common mkinitcpio install hook for PXE boot. It stages broad network-driver coverage, early userspace IP configuration, and DNS-capable name service files required for network root discovery.
- - `build()`: main assembly routine.

### `sources/arch-packaging/mkinitcpio-archiso/install/archiso_pxe_http`

- Status: `OK`
- Transport-specific mkinitcpio install hook for PXE-over-HTTP boot. Adds HTTP client and CA trust bundle for retrieving boot artifacts over TLS-enabled endpoints.
- - `build()`: calls `add_runscript`, `add_binary curl`, and `add_file /etc/ssl/certs/ca-certificates.crt`.

### `sources/arch-packaging/mkinitcpio-archiso/install/archiso_pxe_nbd`

- Status: `OK`
- mkinitcpio install hook for PXE with Network Block Device backend. Ensures kernel/client pieces needed to attach remote block storage during initramfs boot.
- - `build()`:

### `sources/arch-packaging/mkinitcpio-archiso/install/archiso_pxe_nfs`

- Status: `OK`
- mkinitcpio install hook for PXE with NFS backend. Adds NFS kernel support and initcpio-compatible mount helper for network filesystem root mounting in early boot.
- - `build()`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
