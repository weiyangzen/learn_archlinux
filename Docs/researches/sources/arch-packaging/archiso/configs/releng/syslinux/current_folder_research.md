# Folder Research: sources/arch-packaging/archiso/configs/releng/syslinux

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 8
- Recursive files: 8
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archiso/configs/releng/syslinux/archiso_head.cfg`

- Status: `OK`
- Defines the shared Syslinux/vesamenu header used by Arch ISO menus (both PXE and local BIOS variants): serial console, UI module, title/background, menu geometry, color scheme, and immediate menu behavior.
- - `SERIAL 0 115200`: enables serial console output on COM1 at 115200 baud.

### `sources/arch-packaging/archiso/configs/releng/syslinux/archiso_pxe-linux.cfg`

- Status: `OK`
- Defines PXE boot menu entries that load the Arch kernel/initramfs and fetch the live medium over three network transport modes: NBD, NFS, and HTTP.
- - Labels: `arch_nbd`, `arch_nfs`, `arch_http`.

### `sources/arch-packaging/archiso/configs/releng/syslinux/archiso_pxe.cfg`

- Status: `OK`
- Composes the full PXE Syslinux menu by including a common header, PXE Linux entries, and a shared tail utility section.
- - `INCLUDE archiso_head.cfg`

### `sources/arch-packaging/archiso/configs/releng/syslinux/archiso_sys-linux.cfg`

- Status: `OK`
- Defines BIOS-local boot entries for the Arch install medium, including a standard entry and an accessibility variant with speech support.
- - Standard label: `arch`.

### `sources/arch-packaging/archiso/configs/releng/syslinux/archiso_sys.cfg`

- Status: `OK`
- Composes the local BIOS Syslinux menu by combining common header/tail with BIOS-specific Linux entries and setting default/timeout behavior.
- - `INCLUDE archiso_head.cfg`

### `sources/arch-packaging/archiso/configs/releng/syslinux/archiso_tail.cfg`

- Status: `OK`
- Provides shared utility and exit actions appended to both PXE and BIOS menus: boot existing OS, memory test, hardware info, reboot, and power off.
- - `LABEL existing`: chainloads existing OS using `COM32 chain.c32` and `APPEND hd0 0`.

### `sources/arch-packaging/archiso/configs/releng/syslinux/splash.png`

- Status: `OK`
- Binary background image used by Syslinux VESA menu screens for Arch ISO boot UX branding.
- - Path: `sources/arch-packaging/archiso/configs/releng/syslinux/splash.png`

### `sources/arch-packaging/archiso/configs/releng/syslinux/syslinux.cfg`

- Status: `OK`
- Top-level Syslinux dispatcher that selects between PXE-mode and local-system menu configurations using `whichsys.c32`.
- - `DEFAULT select`: boots into selector logic label.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
