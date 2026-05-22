# Research: sources/arch-packaging/archiso/configs/baseline/pacman.conf

## Purpose
Provides pacman configuration used by the baseline archiso profile during package resolution and image construction.

## Important Symbols / Config
- `[options]`:
- `HoldPkg = pacman glibc`: protects critical package updates.
- `Architecture = auto`: architecture autodetection.
- `ParallelDownloads = 5`: enables concurrent downloads.
- `SigLevel = Required DatabaseOptional`: requires package signatures; allows optional DB signatures.
- `LocalFileSigLevel = Optional`: looser policy for local files.
- Repositories enabled:
- `[core]` and `[extra]` with `Include = /etc/pacman.d/mirrorlist`.
- Repositories disabled/commented:
- testing and multilib repositories are present but not active.

## Dependencies
- Depends on valid mirrorlist path and reachable mirrors.
- Consumed by pacman inside archiso build environment and referenced from `profiledef.sh` (`pacman_conf="pacman.conf"`).
- Signature verification depends on initialized/populated keyring.

## Integration Role
Defines trust policy, download behavior, and repository scope for all package manifests (`bootstrap_packages`, `packages.x86_64`) in this profile.

## Risks
- If keyring initialization is missing, package installation can fail due to signature checks.
- Mirrorlist or repo outages can block builds.
- Only `core`/`extra` active: adding packages from disabled repos will fail unless config changes.

## Study Notes
- File is close to Arch default with minimal targeted tuning (`ParallelDownloads`, active repos).
- Comment about chroot disk space check indicates expected archiso/chroot execution context.
