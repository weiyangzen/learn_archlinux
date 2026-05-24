# Folder Research: sources/arch-packaging/mkinitcpio/install

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 31
- Recursive files: 31
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/mkinitcpio/install/acpi_override`

- Status: `OK`
- - Purpose: Adds ACPI override AML tables into the early (uncompressed) initramfs so firmware tables can be replaced very early in boot.
- - Important symbols/config: `build()` scans `/usr/lib/initcpio/acpi_override/*.aml` and `/etc/initcpio/acpi_override/*.aml`; `add_file_early` installs under `/kernel/firmware/acpi/`; writes mkinitcpio `builderrors` on...

### `sources/arch-packaging/mkinitcpio/install/autodetect`

- Status: `OK`
- - Purpose: Shrinks initramfs by detecting only currently needed kernel modules and key filesystem drivers from the running system.
- - Important symbols/config: Sets global `mkinitcpio_autodetect=1`; populates `_autodetect_cache`; `auto_modules()` parses `/sys/devices/*/uevent`; `add_if_avail()` resolves fs aliases via `modprobe`; sets `fs_autodete...

### `sources/arch-packaging/mkinitcpio/install/base`

- Status: `OK`
- - Purpose: Installs core userspace needed to boot at all (busybox applets, kmod tooling, mount/switch_root, init scripts).
- - Important symbols/config: `build()` symlinks busybox applets into `/usr/bin/*`; adds `/bin/busybox`; adds `kmod` plus mod* symlinks; installs mkinitcpio-provided `/init_functions` and `/init`.

### `sources/arch-packaging/mkinitcpio/install/block`

- Status: `OK`
- - Purpose: Adds broad block-device transport and controller modules so root storage can appear during initramfs boot.
- - Important symbols/config: Mixes explicit optional modules (`ahci?`, `nvme?`, `virtio_blk?`) and regex-based `add_checked_modules` for ATA/SCSI/USB/firewire/MMC/SPI/regulator/virtio/nvdimm/UFS trees.

### `sources/arch-packaging/mkinitcpio/install/consolefont`

- Status: `OK`
- - Purpose: Embeds configured console font and applies it in early userspace.
- - Important symbols/config: Sources templated `@VCONSOLE_CONF@`; reads `FONT`; supports `.gz`/`.zst` font files and normal files; normalizes output to `/consolefont.<ext>`; only adds runscript on successful font resol...

### `sources/arch-packaging/mkinitcpio/install/encrypt`

- Status: `OK`
- - Purpose: Enables classic (non-systemd) initramfs unlocking of encrypted root devices with `cryptsetup`.
- - Important symbols/config: Adds `dm-crypt`/`dm-integrity` and either `CRYPTO_MODULES` or full `/crypto/`; includes DM udev rules; adds `cryptsetup`, `libgcc_s.so.1`, and OpenSSL legacy provider `legacy.so`; installs...

### `sources/arch-packaging/mkinitcpio/install/filesystems`

- Status: `OK`
- - Purpose: Adds filesystem kernel modules and mount helper binaries needed to mount root and optional `/usr`.
- - Important symbols/config: Branches on `fs_autodetect_failed`; uses `add_checked_modules` vs `add_all_modules` for `/kernel/fs`; in targeted mode only adds `mount.<fstype>` helpers for detected `rootfstype`/`usrfstyp...

### `sources/arch-packaging/mkinitcpio/install/fsck`

- Status: `OK`
- - Purpose: Adds generic `fsck` plus filesystem-specific repair helpers so root can be checked before mount.
- - Important symbols/config: `add_fsck()` special-cases ext* (`e2fsck` + symlinks + `/etc/e2fsck.conf`) and xfs (`fsck.xfs`, `xfs_repair`); otherwise probes `fsck.<type>`; autodetect-aware selection via `rootfstype`/`u...

### `sources/arch-packaging/mkinitcpio/install/hostdata`

- Status: `OK`
- - Purpose: Copies host identity files into initramfs.
- - Important symbols/config: `build()` unconditionally adds `/etc/machine-id` and `/etc/hostname`.

### `sources/arch-packaging/mkinitcpio/install/keyboard`

- Status: `OK`
- - Purpose: Ensures kernel input modules required for keyboard availability in early userspace are present.
- - Important symbols/config: Adds USB host controller matches, mandatory `usbhid`, and checked modules under HID/input serio/keyboard paths.

### `sources/arch-packaging/mkinitcpio/install/keymap`

- Status: `OK`
- - Purpose: Compiles and embeds console keymap binary for non-systemd early userspace.
- - Important symbols/config: Sources templated `@VCONSOLE_CONF@` and `/etc/locale.conf`; derives UTF-8 mode from `LOCALE`; emits marker `/keymap.utf8`; runs `loadkeys -b` to generate `/keymap.bin`; skips when `KEYMAP=@...

### `sources/arch-packaging/mkinitcpio/install/kms`

- Status: `OK`
- - Purpose: Adds Kernel Mode Setting graphics modules early to improve display handoff and support privacy screen devices.
- - Important symbols/config: Includes AGP/DRM module trees; parses `KERNELVERSION` and conditionally adds modules exposing symbol `drm_privacy_screen_register` for kernel >= 5.17.

### `sources/arch-packaging/mkinitcpio/install/lvm2`

- Status: `OK`
- - Purpose: Enables activation of LVM2 logical volumes during initramfs boot.
- - Important symbols/config: Adds many DM/RAID modules; includes `pdata_tools` and all symlinks resolving to it; adds core DM udev rules plus systemd/non-systemd specific `69-dm-lvm.rules`; injects filtered `/etc/lvm/l...

### `sources/arch-packaging/mkinitcpio/install/mdadm_udev`

- Status: `OK`
- - Purpose: Adds mdraid modules/tools and udev rules for incremental RAID assembly in initramfs.
- - Important symbols/config: Adds checked `dm-` and `drivers/md/*` modules; conditionally includes `/etc/mdadm.conf` when `ARRAY` entries exist; ships RAID udev rules; includes `mdmon`; if systemd helper exists, also a...

### `sources/arch-packaging/mkinitcpio/install/memdisk`

- Status: `OK`
- - Purpose: Detects and supports virtual disks created by Syslinux MEMDISK.
- - Important symbols/config: Adds `phram` and `mtdblock` modules, custom rule `/usr/lib/initcpio/udev/01-memdisk.rules`, binary `memdiskfind`, and a runscript.

### `sources/arch-packaging/mkinitcpio/install/meson.build`

- Status: `OK`
- - Purpose: Build-system manifest describing which install-hook scripts are configured and installed.
- - Important symbols/config: Defines `hooks` list (classic hooks), `systemd_hooks` list (sd-* and `systemd`); conditionally appends `systemd_hooks` when `want_systemd.enabled()`; iterates with `configure_file(... insta...

### `sources/arch-packaging/mkinitcpio/install/microcode`

- Status: `OK`
- - Purpose: Adds early CPU microcode payloads (Intel/AMD) into prepended uncompressed initramfs data.
- - Important symbols/config: `get_host_vendor()` and `get_host_ucode()` derive vendor-specific file names from `/proc/cpuinfo`; x86-only gate (`i?86|x86_64`); autodetect mode adds only host microcode and returns; full...

### `sources/arch-packaging/mkinitcpio/install/modconf`

- Status: `OK`
- - Purpose: Copies modprobe configuration into initramfs.
- - Important symbols/config: `add_full_dir /etc/modprobe.d '*.conf'` and `/usr/lib/modprobe.d '*.conf'`.

### `sources/arch-packaging/mkinitcpio/install/resume`

- Status: `OK`
- - Purpose: Adds support for resuming from hibernation (swsusp) during initramfs stage.
- - Important symbols/config: Adds `crypto-lzo` and `crypto-lz4` modules; if `systemctl --version` reports systemd >= 255, includes `/usr/lib/systemd/systemd-hibernate-resume`; installs runscript.

### `sources/arch-packaging/mkinitcpio/install/sd-encrypt`

- Status: `OK`
- - Purpose: Enables systemd-based unlocking for LUKS volumes, including token-based methods (FIDO2/TPM2).
- - Important symbols/config: Adds DM + crypto modules (`CRYPTO_MODULES` override supported) and TPM char drivers; installs DM/FIDO udev rules; adds cryptsetup-related systemd units and binaries (generator, `systemd-cry...

### `sources/arch-packaging/mkinitcpio/install/sd-encrypt-opensc`

- Status: `OK`
- - Purpose: Extends `sd-encrypt` with PKCS#11 smart-card support via OpenSC and pcscd in initramfs.
- - Important symbols/config: Adds `libcryptsetup-token-systemd-pkcs11.so`; includes `libp11-kit`/`libpcsclite` variants with symlink preservation; writes p11-kit module file for `opensc-pkcs11.so`; adds OpenSC PKCS#11...

### `sources/arch-packaging/mkinitcpio/install/sd-shutdown`

- Status: `OK`
- - Purpose: Provides systemd shutdown binary for initramfs reuse at shutdown time.
- - Important symbols/config: Adds `/usr/lib/libmount.so`; installs `/usr/lib/systemd/systemd-shutdown` as `/shutdown`; conditionally adds `kexec` binary.

### `sources/arch-packaging/mkinitcpio/install/sd-vconsole`

- Status: `OK`
- - Purpose: Systemd-mode virtual console setup hook that bundles keymaps/fonts/unimaps and loads them early.
- - Important symbols/config: Adds `systemd-vconsole-setup.service` + binary, `loadkeys`, `setfont`, `90-vconsole.rules`, optional `/etc/vconsole.conf`; recursive `add_keymap_file()` resolves `include` directives and de...

### `sources/arch-packaging/mkinitcpio/install/sd-verity`

- Status: `OK`
- - Purpose: Adds dm-verity setup support in systemd initramfs.
- - Important symbols/config: Adds `dm-verity`, `sha256`, `sha512` modules; includes DM udev rules; adds `veritysetup-pre.target`, `veritysetup.target`, `systemd-veritysetup@.service`; adds generator and `systemd-verity...

### `sources/arch-packaging/mkinitcpio/install/sd-volatile`

- Status: `OK`
- - Purpose: Enables volatile-root behavior via systemd in initramfs.
- - Important symbols/config: Adds `overlay` module, `systemd-volatile-root.service`, and `/usr/lib/systemd/systemd-volatile-root` binary.

### `sources/arch-packaging/mkinitcpio/install/shutdown`

- Status: `OK`
- - Purpose: Copies initramfs contents to `/run/initramfs` for later shutdown-time reuse (non-systemd hook path).
- - Important symbols/config: Adds `cp`, `lsblk`, `findmnt`, `umount`, and `/usr/lib/initcpio/shutdown` installed as `/shutdown`; installs runscript.

### `sources/arch-packaging/mkinitcpio/install/sleep`

- Status: `OK`
- - Purpose: Adds a runtime delay/poll capability in early init process.
- - Important symbols/config: Only `add_runscript`; behavior controlled at boot by `sleeptime=` and optional `sleepdevice=` kernel parameters.

### `sources/arch-packaging/mkinitcpio/install/strip`

- Status: `OK`
- - Purpose: Reduces final image size by stripping symbols/debug data from files in `BUILDROOT` before archive/compression.
- - Important symbols/config: Walks writable files with `find`; classifies via `file -bi`; uses targeted strip modes: shared libs `--strip-unneeded`, archives/objects `--strip-debug`, executables/PIE `--strip-all`.

### `sources/arch-packaging/mkinitcpio/install/systemd`

- Status: `OK`
- - Purpose: Builds a full systemd-based initramfs runtime environment, intended to replace several classic hooks.
- - Important symbols/config: Defines helper `add_systemd_unit()` to recursively include hard unit dependencies and Exec binaries; `build()` installs systemd PID1 as `/init`, core mount/swap utilities, generators, udev...

### `sources/arch-packaging/mkinitcpio/install/udev`

- Status: `OK`
- - Purpose: Adds udev daemon/tooling for dynamic device discovery and module loading in classic initramfs mode.
- - Important symbols/config: Installs templated `@UDEVD_PATH@`, `udevadm`, `ata_id`, `scsi_id`, `libkmod.so.2`; optional templated `@TMPFILES_PATH@`; includes core storage rules (`50-udev-default`, `60-persistent-stora...

### `sources/arch-packaging/mkinitcpio/install/usr`

- Status: `OK`
- - Purpose: Supports mounting a separate `/usr` partition in a late initramfs stage.
- - Important symbols/config: Adds `findmnt` and runscript; runtime reads mount options from real-root `fstab`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
