# Research: sources/arch-packaging/mkinitcpio/install/systemd

- Purpose: Builds a full systemd-based initramfs runtime environment, intended to replace several classic hooks.
- Important symbols/config: Defines helper `add_systemd_unit()` to recursively include hard unit dependencies and Exec binaries; `build()` installs systemd PID1 as `/init`, core mount/swap utilities, generators, udev rules, many initrd units/targets, dlopen-prone libraries, NSS/passwd/group/shadow stubs, modules-load config from `MODULES[]`, optional `/etc/fstab.initramfs` mapping, tmpfiles configs, hwdb binaries, and `/usr/lib/nvpcr/*.nvpcr`; adds symlinked `default.target -> initrd.target` and `ctrl-alt-del.target -> reboot.target`.
- Dependencies: systemd userspace stack, udev rules, mkinitcpio config (`_f_config`, `MODULES`), group database via `getent`, many shared libraries and generators.
- Integration role: Central orchestration hook for systemd initrd boot; supersedes `base`/`udev`/`usr`/`resume` semantics and acts as platform for sd-* hooks.
- Risks: Large dependency surface and unit graph complexity; missing binaries/libraries/unit files can cascade failures; generated account/group data is minimal and may omit niche service expectations.
- Study notes: Most complex hook in the set; key for understanding systemd initrd architecture and dependency recursion behavior.
