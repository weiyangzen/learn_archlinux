# Research: sources/arch-packaging/mkinitcpio/install/block

- Purpose: Adds broad block-device transport and controller modules so root storage can appear during initramfs boot.
- Important symbols/config: Mixes explicit optional modules (`ahci?`, `nvme?`, `virtio_blk?`) and regex-based `add_checked_modules` for ATA/SCSI/USB/firewire/MMC/SPI/regulator/virtio/nvdimm/UFS trees.
- Dependencies: Kernel module tree layout and mkinitcpio module-selection helpers.
- Integration role: Baseline storage discovery hook; often paired with `udev` and `autodetect` for dynamic probing + size trimming.
- Risks: Broad inclusion increases image size; missing niche controller families can still require manual module additions.
- Study notes: Good map of storage bus coverage assumptions in default Arch initramfs.
