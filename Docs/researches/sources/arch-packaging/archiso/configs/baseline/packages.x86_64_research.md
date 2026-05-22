# Research: sources/arch-packaging/archiso/configs/baseline/packages.x86_64

## Purpose
Declares the x86_64 package set included in the baseline Arch ISO environment.

## Important Symbols / Config
- Core/runtime base: `base`, `linux`, `mkinitcpio`, `mkinitcpio-archiso`.
- Remote/bootstrap access: `openssh`, `cloud-init`.
- VM platform integration: `hyperv`, `open-vm-tools`, `qemu-guest-agent`, `virtualbox-guest-utils-nox`.
- Boot/install utilities: `syslinux`, `pv`.

## Dependencies
- Repository availability via `pacman.conf` (`[core]`, `[extra]`).
- Kernel/initramfs flow depends on matching `linux` + mkinitcpio tooling.
- Virtualization support depends on guest agents and hypervisor detection at runtime.

## Integration Role
Primary runtime package manifest for the baseline image; balances small footprint with broad virtualization compatibility.

## Risks
- Hypervisor-specific package drift can leave stale or redundant agents.
- Missing package updates can impact boot or remote provisioning reliability.
- Inclusion of multiple guest tools increases maintenance/testing surface.

## Study Notes
- List is intentionally short but includes multi-hypervisor readiness.
- Presence of `cloud-init` suggests image reuse for automated provisioning contexts.
