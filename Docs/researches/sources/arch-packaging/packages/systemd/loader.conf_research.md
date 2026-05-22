# Research: sources/arch-packaging/packages/systemd/loader.conf

## Purpose
Minimal sample `loader.conf` for systemd-boot examples.

## Important symbols/config
- Single directive: `default arch.conf`.

## Dependencies
- Installed as example via `PKGBUILD` to `/usr/share/systemd/bootctl/loader.conf`.

## Integration role
- Demonstrates selecting default boot entry in systemd-boot.

## Risks
- Only meaningful when paired with corresponding entry file names.

## Study notes
- Intent is instructional; not consumed unless user copies into ESP loader configuration.
