# Research: sources/arch-packaging/mkinitcpio/install/shutdown

- Purpose: Copies initramfs contents to `/run/initramfs` for later shutdown-time reuse (non-systemd hook path).
- Important symbols/config: Adds `cp`, `lsblk`, `findmnt`, `umount`, and `/usr/lib/initcpio/shutdown` installed as `/shutdown`; installs runscript.
- Dependencies: initcpio shutdown helper script and listed core utilities.
- Integration role: Supports clean teardown when late mounts like separate `/usr` are involved.
- Risks: Missing copy stage can break shutdown unmount logic in complex mount topologies.
- Study notes: Functional peer to `sd-shutdown` for classic runtime.
