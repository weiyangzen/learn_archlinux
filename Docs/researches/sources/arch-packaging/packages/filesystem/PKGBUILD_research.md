# Research: sources/arch-packaging/packages/filesystem/PKGBUILD

## Purpose
Primary build/install recipe for the `filesystem` package (base Arch directory skeleton + foundational config files).

## Important symbols/config
- Metadata: `pkgver=2025.10.12`, `pkgrel=1`, `arch=('any')`, `depends=('iana-etc')`, `license=('0BSD')`.
- `backup=()` marks mutable `/etc` files for pacman config-file handling.
- `source=()` includes base config files, logos, systemd generator/sysusers/tmpfiles configs.
- `package()` uses associative arrays:
- `directories`: creates root filesystem layout with explicit mode/uid/gid.
- `symlinks`: establishes merged-usr links (`/bin -> usr/bin`, `/sbin -> usr/bin`, etc.), plus `lib64` links on `x86_64`.
- `files`: installs config/assets into live paths and `/usr/share/factory/etc` fallback templates.

## Dependencies
- Build helpers: `install`, `ln`, bash associative arrays.
- Runtime interplay with `systemd-tmpfiles`, `systemd-sysusers`, system-environment-generator, dynamic linker, NSS.

## Integration role
Defines canonical ownership/modes for core directories and seeds baseline identity/network/login configs.

## Risks
- Permission/ownership mistakes here are high impact (boot/login/service failures).
- Symlink policy changes can break compatibility for legacy paths.
- Source list and checksums must remain strictly aligned.

## Study notes
- `srv/ftp` set to `0555` for vsftpd constraints.
- Package duplicates key `/etc` defaults into `/usr/share/factory/etc` for restoration via tmpfiles.
