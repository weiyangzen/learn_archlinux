# Research: sources/arch-packaging/mkinitcpio/mkinitcpio.d/hook.preset

## Purpose
Package preset template used for kernel packages, parameterized with `%PKGBASE%`, intended to be configured during build/install so each kernel package gets matching mkinitcpio preset defaults.

## Important Symbols / Config
- `%PKGBASE%` placeholders in paths (e.g., kernel and image names) for package-specific substitution.
- `ALL_kver="/boot/vmlinuz-%PKGBASE%"`: shared kernel image path.
- `PRESETS=('default')`: only default preset enabled by default; fallback lines provided but commented.
- `default_image="/boot/initramfs-%PKGBASE%.img"`: main initramfs artifact path.
- Optional/commented fields for UKI and splash options indicate supported but not forced behaviors.

## Dependencies
- Requires build-time substitution engine (from Meson `configure_file`) to replace `%PKGBASE%`.
- Runtime consumer is `mkinitcpio` invoking preset entries.
- Depends on kernel package naming convention and `/boot` layout consistency.

## Integration Role
Serves as the installable preset skeleton for packaged kernels. It bridges package metadata (`PKGBASE`) into boot artifact naming so hooks and post-install regeneration can target correct kernel/initramfs files.

## Risks
- If `%PKGBASE%` is not substituted, generated preset is invalid for real systems.
- Default excludes fallback image creation; recovery scenarios may be weaker unless packager enables fallback preset.
- Assumes `/boot` is writable and correctly mounted during initramfs generation hooks.

## Study Notes
- The file is intentionally conservative: default-only generation minimizes build/install overhead.
- Commented fallback/UKI entries act as policy toggles for downstream packagers.
- `%PKGBASE%` coupling makes this file package-centric rather than host-centric.
