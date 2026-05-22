# Group Research: group-000094-2a6de329fb39

## Scope Summary
Group contains one text configuration file under Arch ISO baseline `airootfs`, focused on `mkinitcpio` preset definition for the `linux` kernel image in live environment builds.

## Files Reviewed
- `sources/arch-packaging/archiso/configs/baseline/airootfs/etc/mkinitcpio.d/linux.preset` (209 bytes, text)

## Cross-File Observations
- The preset references `archiso.conf` in sibling `etc/mkinitcpio.conf.d`, indicating split responsibility: preset selects targets, conf controls modules/hooks/compression.
- Output path is fixed to `/boot/initramfs-linux.img`, aligning with expected Arch kernel artifact naming in ISO contexts.

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/archiso/configs/baseline/airootfs/etc/mkinitcpio.d/linux.preset_research.md`
