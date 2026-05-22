# Research: sources/arch-packaging/devtools/config/pacman/extra-staging.conf

## Purpose
Generic-arch staged profile used when testing `extra-staging` against staged/testing/stable core+extra repos.

## Important symbols/config
- `Architecture = auto`.
- Enabled repos: `core-staging`, `core-testing`, `core`, `extra-staging`, `extra-testing`, `extra`.
- Shared baseline settings: required signatures, download sandbox user, concise output mode.

## Dependencies
- `/etc/pacman.d/mirrorlist`.
- Arch keyring initialization.
- Availability of staged repos in chosen mirrors.

## Integration role
Feeds devtools chroots that need complete staged dependency closure for extra package QA.

## Risks
- Pulling from staged repositories can create frequent dependency transitions.
- Auto architecture may lead to differences between heterogeneous build hosts.

## Study notes
Same repo scope as `core-staging.conf`; channel naming partitions intended operational context.
