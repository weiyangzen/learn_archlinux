# Research: sources/arch-packaging/devtools/config/pacman/extra.conf

## Purpose
Default stable `core` + `extra` pacman profile for generic architecture environments.

## Important symbols/config
- `Architecture = auto`.
- Active repos: `core`, `extra`.
- Optional (commented) repos: `core-testing`, `extra-testing`.
- Shared defaults: `HoldPkg = pacman glibc`, required signatures, `ParallelDownloads = 5`.

## Dependencies
- `/etc/pacman.d/mirrorlist`.
- Valid local pacman keyring.

## Integration role
Foundation config for stable devtools chroots and packaging tasks not requiring testing/staging feeds.

## Risks
- If mirrors are stale, stable resolution can still diverge from expected package sets.
- Manual uncommenting of testing blocks changes precedence materially.

## Study notes
Equivalent to `extra-x86_64_v3.conf` except architecture policy.
