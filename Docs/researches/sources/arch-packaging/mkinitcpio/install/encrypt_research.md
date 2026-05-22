# Research: sources/arch-packaging/mkinitcpio/install/encrypt

- Purpose: Enables classic (non-systemd) initramfs unlocking of encrypted root devices with `cryptsetup`.
- Important symbols/config: Adds `dm-crypt`/`dm-integrity` and either `CRYPTO_MODULES` or full `/crypto/`; includes DM udev rules; adds `cryptsetup`, `libgcc_s.so.1`, and OpenSSL legacy provider `legacy.so`; installs runtime script.
- Dependencies: `cryptsetup`, device-mapper udev rules, kernel crypto modules, keyboard/keymap hooks for passphrase entry.
- Integration role: Runtime hook consuming `cryptdevice=` and optional `cryptkey=` kernel parameters.
- Risks: Full crypto-module fallback can bloat image; missing keyboard/keymap causes passphrase input failures; security posture depends on keyfile handling.
- Study notes: Minimal but practical packaging of implicit `dlopen` dependencies for cryptsetup.
