# Research: pacman-init.service

## Source
- File: `sources/arch-packaging/archiso/configs/releng/airootfs/etc/systemd/system/pacman-init.service`
- Type: systemd unit (`.service`), 363 bytes, text

## Purpose
Initializes and populates pacman keyring in live environment, using a volatile GnuPG directory mounted by companion mount unit.

## Important Symbols / Config
- `Requires=etc-pacman.d-gnupg.mount`: hard requirement on keyring mount.
- `After=etc-pacman.d-gnupg.mount time-sync.target`: waits for mount and system time sync target.
- `BindsTo=etc-pacman.d-gnupg.mount`: lifecycle tied to mount existence.
- `Before=archlinux-keyring-wkd-sync.service`: enforces ordering before WKD sync.
- `Type=oneshot`, `RemainAfterExit=yes`
- `ExecStart=/usr/bin/pacman-key --init`
- `ExecStart=/usr/bin/pacman-key --populate`
- `WantedBy=multi-user.target`

## Dependencies
- `etc-pacman.d-gnupg.mount` unit.
- `pacman-key` toolchain and base keyring package content.
- Time synchronization progress (`time-sync.target`) for cryptographic validity windows.

## Integration Role
Core trust bootstrap step for package management in ArchISO releng. It prepares key infrastructure before subsequent keyring sync/update services and package operations.

## Risks
- Time not actually synchronized despite target ordering can still cause key validity issues.
- Any failure in init/populate leaves package signature verification unusable.
- Volatile keyring means reinitialization is needed on each boot by design.

## Study Notes
This unit is the trust anchor initializer for live media. Investigate downstream `archlinux-keyring-wkd-sync.service` and pacman workflows to map full key lifecycle.
