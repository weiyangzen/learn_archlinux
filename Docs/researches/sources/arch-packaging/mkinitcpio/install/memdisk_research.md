# Research: sources/arch-packaging/mkinitcpio/install/memdisk

- Purpose: Detects and supports virtual disks created by Syslinux MEMDISK.
- Important symbols/config: Adds `phram` and `mtdblock` modules, custom rule `/usr/lib/initcpio/udev/01-memdisk.rules`, binary `memdiskfind`, and a runscript.
- Dependencies: MEMDISK environment, `memdiskfind` utility (syslinux >= 4.00), udev runtime.
- Integration role: Niche compatibility hook for boot environments using RAM-backed virtual disk presentation.
- Risks: Mostly inert on systems without MEMDISK; dependency on external tooling version can silently reduce utility.
- Study notes: Legacy-boot compatibility specialization.
