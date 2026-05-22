# Research: sources/arch-packaging/mkinitcpio/install/base

- Purpose: Installs core userspace needed to boot at all (busybox applets, kmod tooling, mount/switch_root, init scripts).
- Important symbols/config: `build()` symlinks busybox applets into `/usr/bin/*`; adds `/bin/busybox`; adds `kmod` plus mod* symlinks; installs mkinitcpio-provided `/init_functions` and `/init`.
- Dependencies: `/usr/lib/initcpio/busybox`, `kmod`, `blkid`, `mount`, `umount`, `switch_root`, mkinitcpio internal init binaries.
- Integration role: Foundational non-systemd runtime baseline; many other hooks assume these utilities exist.
- Risks: Removing/reordering can break early boot shell and root switch; applet list depends on busybox build.
- Study notes: Classified as critical in help text; effectively mandatory for non-systemd images.
