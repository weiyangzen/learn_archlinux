# Research: sources/arch-packaging/archiso/configs/baseline/airootfs/etc/localtime

## Purpose
Provides system timezone configuration for the baseline ArchISO `airootfs`.

## Important Symbols / Config
- Path is a symlink: `/etc/localtime -> /usr/share/zoneinfo/UTC`.
- Target content is TZif v2 timezone data for `UTC` (114-byte zoneinfo file).

## Dependencies
- Depends on `tzdata` zoneinfo database at `/usr/share/zoneinfo/UTC` in build/runtime environment.
- Read by libc/system time APIs to determine local timezone behavior.

## Integration Role
Forces baseline image timekeeping to UTC, giving reproducible logs/timestamps during live ISO operation and build/test workflows.

## Risks
- If `tzdata` layout changes or target file is absent, symlink can become dangling.
- Users expecting local timezone defaults may see UTC times until reconfigured.

## Study Notes
- Directory context includes core init/system config files (`locale.conf`, `shadow`, `mkinitcpio*`, `systemd`, `ssh`), indicating this is intentional base image policy.
- Symlink inode size is 23 bytes (link text), while resolved target data is 114 bytes; both are relevant provenance.
