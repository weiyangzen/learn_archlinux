# Research: sources/arch-packaging/packages/filesystem/os-release

## Purpose
OS identity descriptor installed at `/usr/lib/os-release`.

## Important symbols/config
- `NAME`, `PRETTY_NAME`, `ID=arch`, `BUILD_ID=rolling`.
- Branding links: home/docs/support/bugs/privacy URLs.
- `ANSI_COLOR="38;2;23;147;209"`, `LOGO=archlinux-logo`.

## Dependencies
- Read by systemd tooling, desktop environments, scripts (`/etc/issue` expansion uses `PRETTY_NAME`).

## Integration role
Canonical machine-readable distro metadata for ecosystem tooling.

## Risks
- Incorrect IDs/URLs can misroute support tooling and distro detection logic.

## Study notes
- Shipped under `/usr/lib`; `/etc/os-release` is commonly symlinked/managed elsewhere in system layout.
