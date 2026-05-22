# Research: sources/arch-packaging/mkinitcpio/install/sd-encrypt

- Purpose: Enables systemd-based unlocking for LUKS volumes, including token-based methods (FIDO2/TPM2).
- Important symbols/config: Adds DM + crypto modules (`CRYPTO_MODULES` override supported) and TPM char drivers; installs DM/FIDO udev rules; adds cryptsetup-related systemd units and binaries (generator, `systemd-cryptsetup`, token plugins), `libgcc_s.so.1`, OpenSSL `legacy.so`; discovers `libfido2.so*`; adds `mkswap`; includes `/usr/lib/nvpcr/*.nvpcr`; maps `/etc/crypttab.initramfs` to `/etc/crypttab` when present.
- Dependencies: systemd cryptsetup stack, cryptsetup token modules, udev, optional crypttab initramfs file.
- Integration role: Primary encryption hook for systemd initramfs mode.
- Risks: Broad crypto inclusion when `CRYPTO_MODULES` unset increases size; token/plugin ABI mismatches can break unlock paths; security depends on crypttab and token provisioning correctness.
- Study notes: Extensive dependency staging beyond classic `encrypt` hook.
