# Research: sources/arch-packaging/mkinitcpio/install/modconf

- Purpose: Copies modprobe configuration into initramfs.
- Important symbols/config: `add_full_dir /etc/modprobe.d '*.conf'` and `/usr/lib/modprobe.d '*.conf'`.
- Dependencies: Modprobe config directories on host, mkinitcpio directory copy helper.
- Integration role: Ensures module blacklists/options/aliases apply consistently in early boot.
- Risks: Host-specific module policy becomes embedded; stale image may keep outdated blacklists/options.
- Study notes: Small but policy-critical hook.
