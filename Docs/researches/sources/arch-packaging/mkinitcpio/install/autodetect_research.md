# Research: sources/arch-packaging/mkinitcpio/install/autodetect

- Purpose: Shrinks initramfs by detecting only currently needed kernel modules and key filesystem drivers from the running system.
- Important symbols/config: Sets global `mkinitcpio_autodetect=1`; populates `_autodetect_cache`; `auto_modules()` parses `/sys/devices/*/uevent`; `add_if_avail()` resolves fs aliases via `modprobe`; sets `fs_autodetect_failed` when root fs detection fails.
- Dependencies: Mounted `/sys`, `find`, `sort`, `sed`, `modprobe`, `findmnt`, md sysfs paths; global mkinitcpio arrays/vars (`KERNELVERSION`, `_autodetect_cache`).
- Integration role: Must run before module-heavy hooks (`block`, `filesystems`, `microcode`, etc.) to let them consult detection outcomes.
- Risks: Detection races with udev (mitigated by retry/sleep), overlay root cannot infer underlying fs, host-specific image may miss drivers for migrated hardware.
- Study notes: Central optimization hook; behavior gates downstream hooks through shared globals.
