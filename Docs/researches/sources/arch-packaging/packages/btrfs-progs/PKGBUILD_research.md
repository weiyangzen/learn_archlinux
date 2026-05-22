# Research: sources/arch-packaging/packages/btrfs-progs/PKGBUILD

## Purpose
Primary Arch package build script for `btrfs-progs`; defines metadata, source retrieval, build/test/package steps, and installed auxiliary files.

## Important symbols/config
- Core package identity: `pkgname=btrfs-progs`, `pkgver=7.0`, `pkgrel=1`, `arch=('x86_64')`.
- Upstream source: signed git tag `v${pkgver}` from kernel.org plus local initcpio/systemd units.
- `validpgpkeys` pins upstream maintainer signing key.
- `build()`: `./autogen.sh`, `./configure --prefix=/usr --with-crypto=libgcrypt`, `make`.
- `check()`: removes root-requiring tests, then runs `make -j1 -C tests test`.
- `package()`: installs binaries, Python bindings, bash completion, mkinitcpio hook/install scripts, and scrub unit/timer.

## Dependencies
- Build: asciidoc, xmlto, sphinx stack, git, e2fsprogs, systemd.
- Runtime: glibc, libgcrypt, lzo, systemd-libs, util-linux-libs, zlib, zstd.
- Test: libaio, liburing, ripgrep.
- Optional runtime features: python bindings and `btrfs-convert` via e2fsprogs.

## Integration role
Orchestrates end-to-end package creation and embeds operational integration points for initramfs (`initcpio-*`) and recurring maintenance (`btrfs-scrub@.timer`).

## Risks
- Test pruning via pattern-based deletion can hide regressions if test layout changes.
- Git-tag source builds may vary with autotools/bootstrap environment over time.
- Packaging must keep `.SRCINFO` synchronized to prevent CI/repo metadata drift.

## Study notes
- `prepare()` supports patch application from `source` entries ending in `.patch`, though none are currently listed.
- Replaces/conflicts/provides `btrfs-progs-unstable` for upgrade path continuity.
