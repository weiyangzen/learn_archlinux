# Research: sources/arch-packaging/packages/filesystem/nsswitch.conf

## Purpose
Name Service Switch policy for account, host, and service database lookups.

## Important symbols/config
- `passwd/shadow/gshadow`: `files systemd`.
- `group`: `files [SUCCESS=merge] systemd` to merge static and dynamic groups.
- `hosts`: `mymachines resolve [!UNAVAIL=return] files myhostname dns`.
- Other DBs mostly `files`.

## Dependencies
- Requires glibc NSS modules and systemd nss integration modules.

## Integration role
Controls lookup ordering and fallback semantics across identity/network subsystems.

## Risks
- Misordered host/account sources can cause login delays, wrong identity resolution, or DNS failures.

## Study notes
- Uses modern systemd-aware host chain instead of legacy `files dns` only.
