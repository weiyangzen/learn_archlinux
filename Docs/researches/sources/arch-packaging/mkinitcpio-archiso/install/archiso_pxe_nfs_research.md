# Research: sources/arch-packaging/mkinitcpio-archiso/install/archiso_pxe_nfs

## Purpose
mkinitcpio install hook for PXE with NFS backend. Adds NFS kernel support and initcpio-compatible mount helper for network filesystem root mounting in early boot.

## Important Symbols And Config
- `build()`:
- `add_module "nfs"` to include NFS client kernel module.
- `add_runscript` to include runtime flow.
- `add_binary /usr/lib/initcpio/nfsmount /usr/bin/nfsmount` to provide expected helper path.
- `help()`: documents PXE + NFS target mode.

## Dependencies
- mkinitcpio API.
- Kernel NFS module availability.
- initcpio `nfsmount` helper in `/usr/lib/initcpio/`.

## Integration Role
Alternative PXE backend that mounts remote root via NFS after network initialization from `archiso_pxe_common`.

## Risks
- Hardcoded source helper path may fail if packaging layout differs.
- Missing `nfs` module or `nfsmount` helper causes root mount failure in initramfs stage.

## Study Notes
- Similar pattern to NBD hook, but targets filesystem mount semantics instead of block-device attachment.
