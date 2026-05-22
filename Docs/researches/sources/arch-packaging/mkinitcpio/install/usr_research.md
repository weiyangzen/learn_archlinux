# Research: sources/arch-packaging/mkinitcpio/install/usr

- Purpose: Supports mounting a separate `/usr` partition in a late initramfs stage.
- Important symbols/config: Adds `findmnt` and runscript; runtime reads mount options from real-root `fstab`.
- Dependencies: `findmnt` utility and the corresponding runtime script.
- Integration role: Classic hook for split-root layouts where `/usr` is not in the initial root mount.
- Risks: Requires accurate fstab on root device; if omitted in split `/usr` setups, boot can fail after root handoff.
- Study notes: Lightweight compatibility hook mostly superseded by systemd-mode flows.
