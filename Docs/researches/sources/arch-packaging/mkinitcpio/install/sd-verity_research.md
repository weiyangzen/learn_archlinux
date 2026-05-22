# Research: sources/arch-packaging/mkinitcpio/install/sd-verity

- Purpose: Adds dm-verity setup support in systemd initramfs.
- Important symbols/config: Adds `dm-verity`, `sha256`, `sha512` modules; includes DM udev rules; adds `veritysetup-pre.target`, `veritysetup.target`, `systemd-veritysetup@.service`; adds generator and `systemd-veritysetup` binaries plus `/usr/bin/veritysetup`; maps `/etc/veritytab.initramfs` to `/etc/veritytab` if present.
- Dependencies: cryptsetup verity tooling, systemd verity units/generator, kernel DM/hash modules.
- Integration role: Integrity-enforcement hook for verified root or verified volumes in systemd flow.
- Risks: Incorrect kernel cmdline or veritytab data blocks boot; hash algorithm/module mismatch prevents activation.
- Study notes: Clean, direct analogue to `sd-encrypt` for integrity rather than confidentiality.
