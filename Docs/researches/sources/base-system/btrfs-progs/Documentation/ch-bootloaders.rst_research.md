# Research: sources/base-system/btrfs-progs/Documentation/ch-bootloaders.rst
- Purpose: Brief compatibility guidance for using Btrfs with bootloaders.
- Important symbols/config: Notes on bootloader feature support boundaries and recommended layout/feature choices for boot reliability.
- Dependencies: Specific bootloader version capabilities and kernel/initramfs configuration.
- Integration role: Constraints input when designing root/boot subvolume strategy.
- Risks: Enabling unsupported features in boot-critical paths can make systems unbootable after updates or migrations.
- Study notes: Keep boot paths conservative and validated across rescue environments.

