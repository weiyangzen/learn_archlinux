# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/mkinitcpio.d/linux.preset

## Purpose
Defines the `mkinitcpio` preset used inside Archiso releng `airootfs` for the `linux` kernel package. It scopes initramfs generation to a single `archiso` preset intended for live ISO boot artifacts.

## Important Symbols / Config
- `PRESETS=('archiso')`: only one preset profile is active.
- `ALL_kver='/boot/vmlinuz-linux'`: kernel image path that `mkinitcpio` targets.
- `archiso_config='/etc/mkinitcpio.conf.d/archiso.conf'`: per-preset mkinitcpio config source.
- `archiso_image="/boot/initramfs-linux.img"`: output initramfs path.

## Dependencies
- Runtime dependency on `mkinitcpio` preset parsing conventions (`<preset>_config`, `<preset>_image`, `ALL_kver`).
- Depends on kernel artifact presence at `/boot/vmlinuz-linux` in the image build environment.
- Depends on `archiso.conf` existing in `/etc/mkinitcpio.conf.d/` within `airootfs`.

## Integration Role
This preset is part of `archiso/configs/releng` and contributes to how the live environment builds/ships initramfs. It bridges Arch kernel packaging defaults with Archiso-specific mkinitcpio configuration, ensuring the produced ISO boot files are aligned with releng expectations.

## Risks
- Path coupling risk: if kernel filename or boot layout changes, `ALL_kver` and `archiso_image` may become stale.
- Config drift risk: missing or incompatible `archiso.conf` can break initramfs generation.
- Single-preset assumption limits fallback behavior (no alternate/fallback image defined in this file).

## Study Notes
- File is minimal and declarative (209 bytes), with no shell logic beyond variable assignments.
- Naming (`archiso_*`) follows mkinitcpio preset key pattern for preset-specific settings.
- Located under `airootfs/etc`, meaning it is embedded into the live filesystem template used during ISO creation.
