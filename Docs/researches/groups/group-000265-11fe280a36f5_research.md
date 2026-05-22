# Group Research Trace: group-000265-11fe280a36f5 (worker slot 34)

## Scope summary
This group covers six `mkinitcpio-archiso` hook scripts implementing the core archiso mount flow plus loop and PXE transport adapters (HTTP, NBD, NFS) and shared PXE network setup.

## Cross-file integration highlights
- `archiso` is the central orchestrator: parameter parsing, device/image resolution, checksum/signature validation, COW setup, root mount, and copy-to-ram lifecycle.
- `archiso_loop_mnt`, `archiso_pxe_http`, `archiso_pxe_nbd`, and `archiso_pxe_nfs` are transport adapters that set `mount_handler`, prepare `archisodevice`/`bootmnt`, then invoke `archiso_mount_handler`.
- `archiso_pxe_common` provides early network configuration and late-stage resolver/network interface handling used by PXE paths.

## Common risk themes
- Interactive-shell fallback is the dominant failure mode; robust for manual recovery but brittle for unattended boot.
- Several hooks use `eval echo` on kernel arguments (`*_srv`), which increases argument-expansion risk.
- `copytoram` policy is auto/forced in transport hooks and can materially affect memory footprint and network device teardown.

## Per-file research docs written
- `Docs/researches/sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_loop_mnt_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_pxe_common_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_pxe_http_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_pxe_nbd_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio-archiso/hooks/archiso_pxe_nfs_research.md`
