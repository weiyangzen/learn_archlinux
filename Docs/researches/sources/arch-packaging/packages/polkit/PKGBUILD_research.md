# Research: sources/arch-packaging/packages/polkit/PKGBUILD

## Purpose
Primary Arch package recipe for building, testing, and installing `polkit` version `127-3` with Arch-specific patch set.

## Important symbols/config
- Core metadata: `pkgname=polkit`, `pkgver=127`, `pkgrel=3`, `arch=(x86_64)`.
- Runtime deps include `systemd` (explicitly required by `polkit.install`) and policy/auth stack libraries.
- `source` list combines upstream git tag and four local patches.
- `prepare()` applies patches in order using `git apply -3`.
- `build()` uses `arch-meson` with docs/examples/tests enabled.
- `check()` runs Meson tests (`-t 3` timeout multiplier).
- `package()` installs from build dir into `$pkgdir`.

## Dependencies
Depends on Arch packaging helpers (`arch-meson`, `makepkg` environment), Meson toolchain, and patch files matching current upstream tag.

## Integration role
Central orchestrator linking all local artifacts: `.SRCINFO`, patches, install script, dependency declarations, and reproducibility checksums.

## Risks
- Upstream changes can break patch application or tests.
- Enabling full docs/tests increases build-time fragility in constrained CI/chroot environments.
- Checksum/source drift invalidates deterministic builds.

## Study notes
If changing patch set or source tag, update `b2sums` and regenerate `.SRCINFO`; review `polkit.install` for version-transition logic alignment.
