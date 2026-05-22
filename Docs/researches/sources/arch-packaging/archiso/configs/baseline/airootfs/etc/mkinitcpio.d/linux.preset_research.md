# Research: sources/arch-packaging/archiso/configs/baseline/airootfs/etc/mkinitcpio.d/linux.preset

## Purpose
Defines the `mkinitcpio` preset for the Arch ISO baseline image's `linux` kernel. It selects a single preset profile (`archiso`) and points `mkinitcpio` to the kernel image and an Arch ISO-specific config.

## Important Symbols / Config
- `PRESETS=('archiso')`: enables one preset target named `archiso`.
- `ALL_kver='/boot/vmlinuz-linux'`: kernel image used for preset generation.
- `archiso_config='/etc/mkinitcpio.conf.d/archiso.conf'`: preset-specific mkinitcpio config path.
- `archiso_image="/boot/initramfs-linux.img"`: output initramfs artifact path.

## Dependencies
- `mkinitcpio` preset parsing behavior and CLI tooling.
- Presence of `/boot/vmlinuz-linux` in the airootfs runtime/build context.
- Companion config file `sources/arch-packaging/archiso/configs/baseline/airootfs/etc/mkinitcpio.conf.d/archiso.conf`.

## Integration Role
This file lives inside `airootfs/etc/mkinitcpio.d`, so it is copied into the generated live filesystem. During image build or initramfs regeneration in that environment, it provides the canonical `linux` preset wiring for Arch ISO baseline.

## Risks
- Hardcoded paths (`/boot/vmlinuz-linux`, `/boot/initramfs-linux.img`) assume standard Arch kernel package layout; custom kernel naming can break generation.
- Single preset design omits fallback images; troubleshooting boot failures may be harder without an alternate initramfs.
- If `archiso.conf` drifts from kernel module/hook requirements, the generated image may boot with missing functionality.

## Study Notes
- This is intentionally minimal and distro-conventional.
- Naming is package-coupled (`linux`) rather than kernel-agnostic.
- Any extension for additional kernels or fallback images would require adding more preset entries and output targets.
