# Research: sources/arch-packaging/packages/systemd/arch.conf

## Purpose
Sample systemd-boot entry configuration shipped as reference (`bootctl` example asset).

## Important symbols/config
- Defines `title`, `linux`, `initrd`, and kernel `options` template with placeholder `PARTUUID` and filesystem type.
- Commented as example requiring user edits.

## Dependencies
- Installed by `PKGBUILD` into `/usr/share/systemd/bootctl/arch.conf`.

## Integration role
- Documentation/config sample for users setting up systemd-boot on Arch.

## Risks
- If copied verbatim without edits, boot entry will not match real root configuration.

## Study notes
- Not active runtime config by default; educational artifact.
