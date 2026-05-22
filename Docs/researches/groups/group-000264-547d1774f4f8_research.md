# Group Research Trace: group-000264-547d1774f4f8

## Scope Summary
Group covers two mkinitcpio-archiso documentation files focused on:
- Alternative boot paths for Arch live ISO media (loopback, memdisk, PXE multi-stage).
- Kernel/initramfs and releng boot parameter contract controlling medium discovery, rootfs transport, persistence, and boot-time customization.

## Cross-File Observations
- `README.altbootmethods` describes deployment/serving topology and boot chain sequencing.
- `README.bootparams` defines runtime toggles that make those topologies function reliably.
- Together they form an operations pair: infrastructure setup (PXE/HTTP/NFS/NBD) plus kernel parameterization.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/mkinitcpio-archiso/docs/README.altbootmethods_research.md`
- `Docs/researches/sources/arch-packaging/mkinitcpio-archiso/docs/README.bootparams_research.md`

## Manifest Compliance
- All files in manifest were read and documented.
- Output paths preserve source tree shape under `Docs/researches/sources/...`.
