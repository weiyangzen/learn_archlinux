# Research: sources/arch-packaging/devtools/config/pacman/core-testing.conf

## Purpose
Generic-arch testing profile for core/extra package verification.

## Important symbols/config
- `Architecture = auto`.
- Repo chain: `core-testing`, `core`, `extra-testing`, `extra`.
- Common operational/security defaults: `ParallelDownloads = 5`, `DownloadUser = alpm`, required signatures.

## Dependencies
- `/etc/pacman.d/mirrorlist` and reachable testing mirrors.
- Initialized keyring with Arch packager keys.

## Integration role
Used in packaging pipelines where testing repos must be consumed but staging repos should be excluded.

## Risks
- Testing precedence over stable can introduce non-final artifacts.
- Host architecture auto-detection can make reproducibility slightly environment-sensitive.

## Study notes
This is the `auto` architecture counterpart of `core-testing-x86_64_v3.conf`.
