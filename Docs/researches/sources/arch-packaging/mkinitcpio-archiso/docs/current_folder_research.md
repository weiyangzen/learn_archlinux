# Folder Research: sources/arch-packaging/mkinitcpio-archiso/docs

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/mkinitcpio-archiso/docs/README.altbootmethods`

- Status: `OK`
- This document explains alternative boot paths for Arch ISO media in `configs/releng`: booting an ISO via GRUB loopback, via SYSLINUX memdisk, and via PXE/network multi-stage boot.
- - ISO naming convention: `archlinux-<YYYY>.<MM>.<DD>-x86_64.iso`.

### `sources/arch-packaging/mkinitcpio-archiso/docs/README.bootparams`

- Status: `OK`
- This document defines supported kernel/initramfs boot parameters for archiso hooks and releng runtime scripts, including local-media discovery, persistence/COW behavior, netboot transport settings, and post-boot mirro...
- - Core archiso discovery and layout (`hooks/archiso`):


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
