# Research: sources/arch-packaging/archinstall/PKGBUILD

## Purpose
Arch Linux package recipe for building, checking, and installing the `archinstall` release artifact and man page.

## Important symbols/config
- Package identity: `pkgname=archinstall`, `pkgver=4.3`, `pkgrel=1`, `license=(GPL-3.0-only)`.
- Runtime deps include installer essentials (`arch-install-scripts`, FS tools, `cryptsetup`, `python-*`, `systemd`, etc.).
- `check()` runs `ruff check`.
- `pkgver()` derives version from `archinstall/__init__.py`.
- `build()` creates wheel and builds docs man page.
- `package()` installs wheel to `$pkgdir` and installs `archinstall.1`.

## Dependencies
- Build tools: `python-build`, `python-installer`, `python-setuptools`, Sphinx/man tooling, lint tools.
- Source integrity: tarball + detached signature verified with maintainer PGP key.

## Integration role
Primary distribution contract for Arch package repositories and install-time dependency resolution.

## Risks
- Version duplication across `PKGBUILD` and `pyproject.toml` can drift.
- `sha512sums=()` and `b2sums=()` imply reliance on signature flow rather than hash pinning.
- `pkgver()` behavior can conflict with tag source naming if version extraction diverges.

## Study notes
Recipe is oriented around wheel-based install while still generating/managing distro-native manpage assets.
