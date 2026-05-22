# Research: sources/arch-packaging/mkinitcpio/install/sd-encrypt-opensc

- Purpose: Extends `sd-encrypt` with PKCS#11 smart-card support via OpenSC and pcscd in initramfs.
- Important symbols/config: Adds `libcryptsetup-token-systemd-pkcs11.so`; includes `libp11-kit`/`libpcsclite` variants with symlink preservation; writes p11-kit module file for `opensc-pkcs11.so`; adds OpenSC PKCS#11 module binary; synthesizes `pcscd.service` and `pcscd.socket`; wires `pcscd.socket` into `cryptsetup-pre.target` and chain into `cryptsetup.target`; adds CCID driver files.
- Dependencies: cryptsetup PKCS#11 token support, p11-kit, pcsc-lite, OpenSC, CCID driver assets, systemd unit graph.
- Integration role: Optional specialized systemd-encryption augmentation for hardware tokens.
- Risks: Hardware/driver compatibility varies widely; generated unit content must stay aligned with pcscd behavior; additional attack surface from smart-card stack in early boot.
- Study notes: Strong example of generating unit files inline instead of copying packaged originals.
