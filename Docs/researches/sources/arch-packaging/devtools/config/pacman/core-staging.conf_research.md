# Research: sources/arch-packaging/devtools/config/pacman/core-staging.conf

## Purpose
Pacman profile for staged core/extra package validation in generic architecture environments.

## Important symbols/config
- `Architecture = auto` follows host/chroot architecture.
- Repo order: `core-staging`, `core-testing`, `core`, `extra-staging`, `extra-testing`, `extra`.
- Core defaults: `HoldPkg = pacman glibc`, `SigLevel = Required DatabaseOptional`.
- Operational defaults: `ParallelDownloads = 5`, `DownloadUser = alpm`, `NoProgressBar`.

## Dependencies
- `/etc/pacman.d/mirrorlist`.
- Pacman keyring bootstrap and trusted Arch packager keys.
- Availability of both staging and testing repositories on selected mirrors.

## Integration role
Reference staged profile for CI/chroot package builds that must consume pre-release core+extra repositories.

## Risks
- Staging precedence can pull packages not intended for production.
- `Architecture = auto` may produce host-dependent resolution differences across builders.

## Study notes
Functionally identical to `core-staging-x86_64_v3.conf` except architecture policy.
