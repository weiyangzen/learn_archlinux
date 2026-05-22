# Research: sources/arch-packaging/archiso/configs/baseline/grub/loopback.cfg

## Purpose
This GRUB config targets loopback ISO booting (for example, booting an Arch ISO file from an existing disk via GRUB). It locates the ISO file, extracts filesystem UUID context, and boots the same Archiso kernel/initramfs with loopback-specific parameters.

## Important Symbols and Config
- ISO discovery flow:
  - `search --no-floppy --set=archiso_img_dev --file "${iso_path}"`
  - `probe --set archiso_img_dev_uuid --fs-uuid "${archiso_img_dev}"`
- Platform label logic mirrors `grub.cfg` (`UEFI`/`BIOS`/fallback `${grub_cpu}-${grub_platform}`).
- Menu defaults: `default=archlinux`, `timeout=15`, `timeout_style=menu`.
- Primary loopback boot entry kernel args:
  - `linux /%INSTALL_DIR%/boot/%ARCH%/vmlinuz-linux archisobasedir=%INSTALL_DIR% img_dev=UUID=${archiso_img_dev_uuid} img_loop="${iso_path}"`
  - `initrd /%INSTALL_DIR%/boot/%ARCH%/initramfs-linux.img`
- Optional utility entries are effectively identical to `grub.cfg`:
  - Memtest86+ (EFI x86_64 and BIOS variants)
  - UEFI shell chainloading by CPU architecture
  - `fwsetup` firmware menu
  - Shutdown/reboot entries

## Dependencies
- Requires `${iso_path}` to be set by the invoking GRUB context/menu.
- Needs GRUB commands `search` and `probe` to resolve the ISO-hosting device and UUID.
- Archiso placeholders `%ARCH%` and `%INSTALL_DIR%` must be templated at image build time.
- Optional external files for memtest and UEFI shell entries (same paths as `grub.cfg`).

## Integration Role
- Provides the loopback-boot variant of baseline Archiso GRUB setup.
- Bridges GRUB-side ISO location to kernel-side Archiso mount parameters (`img_dev` + `img_loop`).
- Works as a sibling config to `grub.cfg`, keeping UI/utility entries consistent while changing only discovery semantics.

## Risks
- If `${iso_path}` is unset/wrong, `search` fails and the boot entry cannot mount the intended ISO.
- UUID probe failure leads to invalid `img_dev`, which breaks initramfs media discovery.
- Assumes stable device visibility from GRUB; unusual storage stacks can interfere with `search --file` behavior.
- Like main config, optional diagnostics entries disappear if payload files are absent.

## Study Notes
- Core distinction from `grub.cfg`: uses `img_dev`/`img_loop` instead of `archisosearchuuid=%ARCHISO_UUID%`.
- Menu structure parity across both files is useful for minimizing user-facing differences between direct and loopback boot modes.
- File is ASCII text (2606 bytes in manifest) and contains no binary sections.
