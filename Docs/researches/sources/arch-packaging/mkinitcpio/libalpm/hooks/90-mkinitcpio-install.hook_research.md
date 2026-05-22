# Research: sources/arch-packaging/mkinitcpio/libalpm/hooks/90-mkinitcpio-install.hook

## Purpose
This libalpm hook updates linux initcpios after package transactions. It captures kernel/module/initcpio toolchain and boot-critical binary changes, then invokes mkinitcpio rebuild logic.

## Important Symbols / Config
- Trigger block 1 (`Type = Path`, `Operation = Install/Upgrade/Remove`) watches:
  - `usr/lib/initcpio/*`
  - `usr/lib/firmware/*`
  - `usr/lib/modules/*/extramodules/`
  - `usr/src/*/dkms.conf`
  - `usr/lib/systemd/systemd`
  - `usr/bin/cryptsetup`
  - `usr/bin/lvm`
- Trigger block 2 (`Type = Path`, `Operation = Install/Upgrade`) watches `usr/lib/modules/*/vmlinuz`.
- Trigger block 3 (`Type = Package`, `Operation = Install/Upgrade`) targets `mkinitcpio`, `mkinitcpio-git`.
- Action:
  - `When = PostTransaction`
  - `Exec = /usr/share/libalpm/scripts/mkinitcpio install`
  - `NeedsTargets`

## Dependencies
- pacman/libalpm hook engine.
- External script: `/usr/share/libalpm/scripts/mkinitcpio` with `install` subcommand.
- Kernel/module/userspace components that influence initramfs contents.

## Integration Role
Provides post-transaction regeneration of initramfs images for changed kernels or relevant dependencies (firmware, DKMS, cryptsetup/LVM/systemd/initcpio internals). This is central to keeping boot artifacts aligned with installed system state.

## Risks
- Wide trigger scope can cause frequent initcpio rebuilds, increasing transaction time.
- Missing or relocated binaries (e.g., `lvm`, `cryptsetup`) in future packaging could reduce trigger coverage.
- If action script errors in post-transaction, system may retain outdated initramfs until manual regeneration.

## Study Notes
- Separation of install/upgrade vs remove semantics for `vmlinuz` avoids redundant post-remove kernel image handling.
- Paired with `60-mkinitcpio-remove.hook` to cover both pre-removal cleanup and post-change rebuild.
