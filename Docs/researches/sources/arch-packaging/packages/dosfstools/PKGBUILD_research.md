# Research: sources/arch-packaging/packages/dosfstools/PKGBUILD

## Purpose
Primary Arch build recipe defining how to fetch, verify, patch, build, and install `dosfstools`.

## Important Symbols / Config
- Core identifiers: `pkgname=dosfstools`, `pkgver=4.2`, `pkgrel=5`.
- Build target: `arch=(x86_64)`.
- Runtime dependency: `depends=('glibc')`.
- Source set:
  - Release tarball and detached signature from GitHub releases.
  - `dosfstools-reproducible-mkfs.patch` pinned to upstream commit `8da7bc...`.
- Verification:
  - `validpgpkeys=('25714AECDBFDACEE1CE95FE77F6022516E869F64')` (Andreas Bombe).
  - SHA-256 checksums for tarball and patch; signature checksum is `SKIP`.
- Build flow functions:
  - `prepare()`: applies reproducibility patch with `patch -Np1`.
  - `build()`: runs `./configure` with Arch filesystem layout and `--enable-compat-symlinks`, then `make`.
  - `package()`: `make DESTDIR="$pkgdir" install`.

## Dependencies
- Toolchain expectations: POSIX shell, `patch`, autotools-generated `configure`, `make`, compiler stack.
- Release signing trust depends on the configured PGP key.
- Mirrors metadata in `.SRCINFO` for tool compatibility.

## Integration Role
Defines deterministic packaging behavior for Arch repositories, including reproducibility-oriented patching before compilation.

## Risks
- Patch URL tied to a specific upstream commit; if unavailable, build preparation fails.
- Key management risk: key expiration/rotation can block source verification.
- `x86_64`-only declaration limits binary coverage.
- Configure flags hardcode layout choices; upstream install behavior changes could break assumptions.

## Study Notes
- Presence of a reproducibility patch indicates maintenance concern for stable mkfs output.
- Maintainer and committer headers provide historical ownership context.
