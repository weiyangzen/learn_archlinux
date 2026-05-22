# Research: sources/arch-packaging/mkinitcpio/mkinitcpio.d/example.preset

## Purpose
Template-style example preset for `mkinitcpio` showing how to define one or more build presets (`default`, `fallback`) and shared/global keys (`ALL_*`) for initramfs and UKI generation.

## Important Symbols / Config
- `PRESETS=('default' 'fallback')`: declares active preset names.
- `ALL_kver='/boot/vmlinuz-linux'`: global kernel image path used unless per-preset override exists.
- Commented global knobs: `ALL_config`, `ALL_cmdline`, `ALL_splash`, `ALL_kerneldest`.
- Per-preset output paths:
- `default_image="/tmp/initramfs-linux.img"`
- `default_uki="/efi/EFI/Linux/arch-linux.efi"`
- `fallback_image="/tmp/initramfs-linux-fallback.img"`
- `fallback_uki="/efi/EFI/Linux/arch-linux-fallback.efi"`
- `fallback_options="-S autodetect"`: disables autodetect suppression, producing broader fallback image.

## Dependencies
- Consumed by `mkinitcpio` preset parser.
- Path assumptions depend on boot layout (`/boot`, `/efi`) and kernel artifact naming.
- Options semantics depend on installed `mkinitcpio` hooks and configuration file referenced (default or custom).

## Integration Role
Acts as a canonical example shipped with packaging/build system, documenting supported preset keys and demonstrating both normal and fallback image workflows, including optional unified kernel image output.

## Risks
- Example paths point to `/tmp` for initramfs outputs; unsafe for production persistence if copied blindly.
- EFI output paths assume mounted ESP and expected directory structure.
- Keeping `fallback_options="-S autodetect"` without understanding image size/driver inclusion tradeoffs can impact boot media size.

## Study Notes
- This file is primarily instructional; most lines are comments defining the preset schema.
- The key design pattern is inheritance via `ALL_*` with per-preset overrides.
- Presence of both `*_image` and `*_uki` demonstrates dual-output support in modern mkinitcpio workflows.
