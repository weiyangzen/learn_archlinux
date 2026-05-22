# Research: sources/arch-packaging/mkinitcpio/install/sd-volatile

- Purpose: Enables volatile-root behavior via systemd in initramfs.
- Important symbols/config: Adds `overlay` module, `systemd-volatile-root.service`, and `/usr/lib/systemd/systemd-volatile-root` binary.
- Dependencies: OverlayFS kernel support and systemd volatile-root components.
- Integration role: Optional boot-mode hook for ephemeral root operation.
- Risks: Incorrect kernel parameters can produce confusing root behavior; ephemeral semantics may surprise persistence expectations.
- Study notes: Small hook with high behavioral impact when enabled.
