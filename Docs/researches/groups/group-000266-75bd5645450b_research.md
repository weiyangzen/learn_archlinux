# Group Research: group-000266-75bd5645450b

## Scope Summary
This group covers six mkinitcpio `install/` hook scripts from `mkinitcpio-archiso` that define how Arch ISO initramfs images gain boot-time capabilities for local loop media and multiple PXE transport backends (common, HTTP, NBD, NFS).

## Cross-File Integration
- `archiso` is the base hook: core storage/overlay modules, key binaries, udev rules, and optional GPG/TLS trust-material import.
- `archiso_loop_mnt` is a minimal selector to include loop runtime script.
- `archiso_pxe_common` provides shared network prerequisites (drivers, `ipconfig`, NSS/DNS config).
- `archiso_pxe_http`, `archiso_pxe_nbd`, and `archiso_pxe_nfs` each add transport-specific tooling on top of `archiso_pxe_common`.

## Primary Risks Across The Group
- Strong reliance on host file layout and binary presence at build time (`/usr/lib/initcpio/*`, NSS libs, CA bundle, `nbd-client`, `curl`, etc.).
- Minimal install hooks assume correct composition order in mkinitcpio HOOKS; selecting transport hooks without common/base prerequisites can fail at boot.
- FD-based trust-material ingestion in `archiso` is security-sensitive and must be driven by trusted build orchestration.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/mkinitcpio-archiso/install/archiso_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio-archiso/install/archiso_loop_mnt_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio-archiso/install/archiso_pxe_common_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio-archiso/install/archiso_pxe_http_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio-archiso/install/archiso_pxe_nbd_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio-archiso/install/archiso_pxe_nfs_research.md`
