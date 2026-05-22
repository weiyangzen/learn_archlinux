# Research: sources/arch-packaging/packages/filesystem/tmpfiles

## Purpose
Systemd-tmpfiles policy for restoring core `/etc` files from factory templates and creating runtime lock dir.

## Important symbols/config
- `C /etc/...` copy-if-missing rules for foundational configs (passwd/group/hosts/etc).
- Creates `/run/lock` via `d /run/lock 0755 root root -` because `/var/lock` is symlinked to tmpfs-backed path.

## Dependencies
- Consumed by `systemd-tmpfiles`.
- Relies on `/usr/share/factory/etc/*` files installed by `PKGBUILD`.

## Integration role
Self-healing baseline config presence and runtime directory consistency after boot.

## Risks
- Over-broad copy rules could overwrite intended local state if mode/action is misused (here `C` is missing-only, reducing risk).

## Study notes
- Explicitly excludes some files (e.g., `resolv.conf`) from copy rules, likely due dynamic management expectations.
