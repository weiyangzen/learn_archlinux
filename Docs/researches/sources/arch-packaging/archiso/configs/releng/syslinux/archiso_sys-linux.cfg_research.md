# Research: sources/arch-packaging/archiso/configs/releng/syslinux/archiso_sys-linux.cfg

## Purpose
Defines BIOS-local boot entries for the Arch install medium, including a standard entry and an accessibility variant with speech support.

## Important Symbols / Config
- Standard label: `arch`.
- Accessibility label: `archspeech` with menu accelerator `^speech`.
- Shared boot artifacts:
  - `LINUX /%INSTALL_DIR%/boot/%ARCH%/vmlinuz-linux`
  - `INITRD /%INSTALL_DIR%/boot/%ARCH%/initramfs-linux.img`
- Common args: `archisobasedir=%INSTALL_DIR% archisosearchuuid=%ARCHISO_UUID%`.
- Accessibility-only arg: `accessibility=on`.

## Dependencies
- Template expansion for `%INSTALL_DIR%`, `%ARCH%`, `%ARCHISO_UUID%`.
- Kernel/initramfs availability on local boot media.
- Included from `archiso_sys.cfg`.

## Integration Role
Supplies primary BIOS boot actions in the non-PXE path selected by top-level `syslinux.cfg` (`LABEL sys` -> `CONFIG archiso_sys.cfg`).

## Risks
- If accessibility kernel parameter contract changes upstream, `archspeech` may silently degrade.
- UUID search coupling (`archisosearchuuid`) can fail if media remastering does not update `%ARCHISO_UUID%`.

## Study Notes
- Both entries target the install/live medium, not chainloading an installed OS.
- Difference between entries is intentionally minimal to isolate accessibility behavior.
