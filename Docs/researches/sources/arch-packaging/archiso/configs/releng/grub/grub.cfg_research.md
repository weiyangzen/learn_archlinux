# Research: sources/arch-packaging/archiso/configs/releng/grub/grub.cfg

## Purpose
Primary GRUB menu configuration for Archiso `releng` media booted directly from installation media. It initializes filesystem/platform modules, configures console/video/serial I/O, and defines user-facing boot/menu actions.

## Important symbols and config
- `insmod ...` block: enables GPT/MSDOS partition parsing and common filesystem readers (`fat`, `iso9660`, `ntfs`, `exfat`, `udf`) so GRUB can access kernels/initrds across varied media.
- Font/video setup:
  - `loadfont "${prefix}/fonts/unicode.pf2"`
  - `insmod all_video`, `set gfxmode="auto"`
  - Keeps console I/O active (`terminal_input console`, `terminal_output console`).
- Serial support:
  - Loads `serial` and USB serial drivers.
  - `serial --unit=0 --speed=115200` appends serial terminal I/O if present.
- Platform label logic:
  - `archiso_platform` derives from `grub_platform`/`grub_cpu` for menu text (`UEFI`, `BIOS`, or CPU-platform fallback).
- Boot defaults:
  - `default=archlinux`, `timeout=15`, `timeout_style=menu`.
- Core boot entries:
  - Standard install: boots `/.../vmlinuz-linux` with `archisobasedir` and `archisosearchuuid=%ARCHISO_UUID%`.
  - Accessibility variant: adds `accessibility=on` (Speakup flow).
- Optional utility entries:
  - Memtest86+ on UEFI (`memtest.efi`) or BIOS (`memtest`), gated by platform and file existence checks.
  - UEFI shell chainloaders for multiple CPU targets (`shellx64.efi`, `shellia32.efi`, `shellaa64.efi`, `shellriscv64.efi`, `shellloongarch64.efi`).
  - `fwsetup` entry for firmware settings.
  - Power controls: `halt`, `reboot`.
- Accessibility cue:
  - `play 600 988 1 1319 4` emits init tones.

## Dependencies
- GRUB runtime modules and commands: `insmod`, `loadfont`, `serial`, `linux`, `initrd`, `chainloader`, `fwsetup`, `play`.
- Build-time substitutions expected from Archiso pipeline:
  - `%ARCH%`, `%INSTALL_DIR%`, `%ARCHISO_UUID%`.
- On-image payload dependencies:
  - Kernel/initramfs at `/%INSTALL_DIR%/boot/%ARCH%/`.
  - Optional memtest and UEFI shell binaries at declared absolute paths.

## Integration role
- Acts as the direct-boot counterpart to loopback boot configs.
- Supplies a consistent menu surface and recovery utilities for official releng ISOs.
- Bridges early boot hardware variance (BIOS/UEFI, serial devices, filesystems) before Linux initramfs takes over.

## Risks and caveats
- Placeholder substitution failures (`%...%`) will produce non-bootable entries.
- Hard-coded artifact paths (memtest/shell files) silently hide entries if packaging layout changes.
- Serial auto-append may alter terminal behavior on systems exposing unexpected COM0 devices.
- `archisosearchuuid` requires correct ISO UUID metadata; mismatch can block root image discovery.

## Study notes
- This file is template-like despite `.cfg` extension; placeholders imply generation-time rendering.
- Compared with `loopback.cfg`, kernel args differ mainly in media discovery strategy (`archisosearchuuid` here vs `img_dev`/`img_loop` there).
- Menu structure is intentionally parallel across boot methods to keep operational behavior familiar.
