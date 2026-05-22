# Group Research: group-000102-bc1550dfd336

## Group Summary
This group covers two baseline Archiso GRUB configuration scripts under `configs/baseline/grub/`. Together they define a near-identical boot menu surface across direct ISO boot and loopback ISO boot modes, with the principal difference in kernel media-discovery parameters.

- `grub.cfg`: direct Archiso boot path using `archisosearchuuid=%ARCHISO_UUID%`.
- `loopback.cfg`: loopback path that discovers `${iso_path}` at GRUB time and passes `img_dev=UUID=... img_loop=...` to the kernel.

Common behavior includes platform labeling (UEFI/BIOS), conditional memtest and UEFI shell entries, firmware setup entry on UEFI, and shutdown/reboot controls.

## Per-File Docs Written
- `Docs/researches/sources/arch-packaging/archiso/configs/baseline/grub/grub.cfg_research.md`
- `Docs/researches/sources/arch-packaging/archiso/configs/baseline/grub/loopback.cfg_research.md`
