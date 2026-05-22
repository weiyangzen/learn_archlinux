# Research: sources/arch-packaging/devtools/config/pacman/core-staging-x86_64_v3.conf

## Purpose
Pacman profile for build/chroot environments that need `core-staging` plus related testing/stable repos, with architecture preference for x86_64_v3 packages.

## Important symbols/config
- `Architecture = x86_64_v3 x86_64` enables v3-first resolution with x86_64 fallback.
- Repo order: `core-staging`, `core-testing`, `core`, `extra-staging`, `extra-testing`, `extra`.
- Security/perf defaults: `SigLevel = Required DatabaseOptional`, `ParallelDownloads = 5`, `DownloadUser = alpm`.
- Chroot-oriented behavior: `NoProgressBar`, `VerbosePkgLists`, `CheckSpace` commented.

## Dependencies
- `/etc/pacman.d/mirrorlist` for all enabled repos.
- Initialized keyring (`pacman-key --init` / `--populate archlinux`) for signature trust.
- Mirror infrastructure must publish all staged/testing endpoints.

## Integration role
Used by Arch devtools-style packaging flows where staged core/extra artifacts must be installable in one transaction before promotion.

## Risks
- High instability surface from staging+testing precedence.
- v3-first architecture can fail on older CPUs/chroots not supporting the baseline.
- Repo precedence can mask stable packages with pre-release builds.

## Study notes
This is effectively the broadest non-multilib staging profile for v3-capable environments.
