# Research: sources/arch-packaging/archiso/configs/baseline/grub/grub.cfg

## Purpose
This is the baseline Archiso GRUB main configuration used when booting the ISO directly. It initializes GRUB modules, configures console/serial I/O, builds platform-aware menu entries, and launches the Arch Linux kernel/initramfs with Archiso parameters.

## Important Symbols and Config
- Module loading: `insmod part_gpt`, `part_msdos`, `fat`, `iso9660`, `ntfs`, `ntfscomp`, `exfat`, `udf`.
- Font/graphics path: `loadfont "${prefix}/fonts/unicode.pf2"`, then `insmod all_video`, `set gfxmode="auto"`.
- Serial support: `insmod serial` + USB serial drivers (`usbserial_ftdi`, `usbserial_pl2303`, etc.), `serial --unit=0 --speed=115200`, then append serial terminals.
- Platform label logic:
  - EFI -> `archiso_platform=UEFI`
  - PC BIOS -> `archiso_platform=BIOS`
  - fallback -> `${grub_cpu}-${grub_platform}`
- Menu defaults: `default=archlinux`, `timeout=15`, `timeout_style=menu`.
- Primary boot entry kernel args:
  - `linux /%INSTALL_DIR%/boot/%ARCH%/vmlinuz-linux archisobasedir=%INSTALL_DIR% archisosearchuuid=%ARCHISO_UUID%`
  - `initrd /%INSTALL_DIR%/boot/%ARCH%/initramfs-linux.img`
- Optional utilities:
  - Memtest86+ entry (`/boot/memtest86+/memtest.efi` on EFI x86_64, `/boot/memtest86+/memtest` on BIOS).
  - UEFI shell chainloaders by CPU arch (`shellx64.efi`, `shellia32.efi`, `shellaa64.efi`, `shellriscv64.efi`, `shellloongarch64.efi`).
  - UEFI firmware settings via `fwsetup`.
  - Power actions: `halt`, `reboot`.

## Dependencies
- GRUB runtime modules listed in `insmod` lines.
- Archiso build-time placeholders: `%ARCH%`, `%INSTALL_DIR%`, `%ARCHISO_UUID%` must be substituted correctly.
- Optional boot payload presence:
  - Memtest files under `/boot/memtest86+/`
  - UEFI shell binaries at root (`/shell*.efi`)

## Integration Role
- Serves as the canonical boot menu for baseline Archiso media.
- Couples GRUB platform detection with user-visible menu labels and conditional entries.
- Hands off to Arch Linux kernel using Archiso discovery by UUID (`archisosearchuuid`), which is the direct-boot path counterpart to loopback mode.

## Risks
- If `%ARCHISO_UUID%` substitution is wrong, kernel may fail to locate the live image.
- Serial is hardcoded to unit 0 / 115200; mismatched hardware expectations can reduce early console usability.
- Optional entries silently disappear when files are missing, which can hide expected diagnostics (memtest/shell).
- Broad filesystem module loading increases compatibility but also expands boot-time surface/complexity.

## Study Notes
- This file and `loopback.cfg` are intentionally parallel; main difference is kernel parameters for media discovery.
- `%...%` tokens indicate templated generation by Archiso tooling, not literal runtime values.
- The file is pure GRUB script (ASCII text, 2961 bytes in manifest), with no embedded binaries.
