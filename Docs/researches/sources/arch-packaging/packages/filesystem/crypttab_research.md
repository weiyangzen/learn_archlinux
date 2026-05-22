# Research: sources/arch-packaging/packages/filesystem/crypttab

## Purpose
Template `/etc/crypttab` with guidance for encrypted block-device mappings.

## Important symbols/config
- Commented schema: `<name> <device> <password> <options>`.
- Explicit note to avoid listing root (`/`) because initramfs handles it.
- Examples include UUID and keyfile usage plus encrypted swap options.

## Dependencies
- Used by `systemd-cryptsetup` consumers if admin enables entries.
- Marked as pacman backup file.

## Integration role
Ships secure default (no active mappings) while documenting expected format.

## Risks
- Misconfigured entries can stall boot or expose keys if permissions are weakened.

## Study notes
- Installed with mode `600` in `PKGBUILD`, reflecting sensitivity.
