# Research: sources/arch-packaging/devtools/config/pacman/extra-testing.conf

## Purpose
Generic-architecture testing profile for `core`/`extra` repositories in pre-stable validation.

## Important symbols/config
- `Architecture = auto`.
- Enabled repos: `core-testing`, `core`, `extra-testing`, `extra`.
- Defaults include `ParallelDownloads = 5`, `DownloadUser = alpm`, required package signatures.

## Dependencies
- `/etc/pacman.d/mirrorlist` with testing endpoints.
- Initialized and populated pacman keyring.

## Integration role
Acts as a standard testing-tier pacman config for devtools chroots.

## Risks
- Testing repo precedence can change package behavior versus stable environments.
- Architecture auto-detection may vary outcomes across runner types.

## Study notes
This is the non-v3 counterpart to `extra-testing-x86_64_v3.conf`.
