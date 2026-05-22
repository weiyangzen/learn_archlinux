# Research: sources/arch-packaging/archiso/configs/releng/airootfs/etc/mkinitcpio.conf.d/archiso.conf

## Purpose
This file defines the initramfs build profile for Archiso `releng` images. It configures which early-boot hooks are embedded and how the resulting initramfs is compressed.

## Important symbols and config
- `HOOKS=(...)`: Boot pipeline for live ISO and PXE contexts.
- Included core hooks: `base`, `udev`, `modconf`, `block`, `filesystems`, `keyboard`.
- Hardware/boot support hooks: `microcode`, `kms`, `memdisk`.
- Archiso-specific hooks: `archiso`, `archiso_loop_mnt`, `archiso_pxe_common`, `archiso_pxe_nbd`, `archiso_pxe_http`, `archiso_pxe_nfs`.
- `COMPRESSION="xz"`: Uses xz compression for initramfs artifact.
- `COMPRESSION_OPTIONS=(-9e)`: Maximum/expensive compression preset emphasizing size reduction.

## Dependencies
- Consumed by `mkinitcpio` when generating initramfs for the Archiso environment.
- Requires corresponding mkinitcpio hook scripts/modules for each listed hook (especially Archiso PXE hooks).
- Behavior couples to bootloader/kernel parameters expected by Archiso boot flows.

## Integration role
- Sits in `airootfs/etc/mkinitcpio.conf.d`, meaning it is part of the runtime filesystem payload for the releng profile.
- Ensures generated initramfs supports local ISO loop mount and multiple network boot transports (NBD/HTTP/NFS).
- Acts as a compatibility bridge between generic mkinitcpio boot stages and Archiso live media logic.

## Risks
- Hook order is sensitive; reordering can break device discovery or Archiso media mount timing.
- Including all PXE hooks broadens support but increases image complexity and potential boot-path regressions.
- `xz -9e` can significantly increase build time and CPU load during image creation.
- Missing hook packages/scripts at build time can produce non-bootable live media.

## Study notes
- This file is minimal but high-impact: only three lines determine early userspace capabilities.
- Good follow-up is to map each Archiso hook to its script implementation and required kernel args.
- For troubleshooting slow builds, this compression setting is a first candidate for experimentation.
