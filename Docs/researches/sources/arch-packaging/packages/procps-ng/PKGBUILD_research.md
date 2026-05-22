# Research: sources/arch-packaging/packages/procps-ng/PKGBUILD

## Purpose
Primary Arch build recipe for `procps-ng`, defining source retrieval, trust validation, configure/build/install steps, and package relationship metadata.

## Important Symbols / Config
- Core identity: `pkgname=procps-ng`, `pkgver=4.0.6`, `pkgrel=1`, `arch=(x86_64)`.
- Licensing metadata: `license=(GPL LGPL)` for distributed software.
- Source provenance: signed git tag `v${pkgver}` from upstream GitLab.
- Trust controls: pinned `validpgpkeys` fingerprint and fixed `sha256sums` + `b2sums`.
- Runtime deps: `glibc`, `ncurses`, `libncursesw.so`, `systemd-libs`.
- Build deps: `gettext`, `git`, `po4a`, `systemd`.
- Package transitions: `conflicts/provides/replaces` for legacy `procps` and `sysvinit-tools` names.
- Configure flags emphasize Arch layout and feature policy:
  - explicit prefix/bindir/sbindir/libdir/sysconfdir paths
  - `--with-systemd`
  - `--enable-watch8bit`
  - `--disable-modern-top`
  - `--disable-kill`

## Dependencies
- Upstream autotools bootstrap (`./autogen.sh`) and standard `./configure && make && make install` flow.
- System toolchain and makedepends listed in recipe.
- `makepkg`/Arch packaging environment semantics.

## Integration Role
Authoritative source file from which `.SRCINFO` is derived; consumed by Arch build tooling for reproducible package generation and migration compatibility.

## Risks
- Package behavior depends on non-default configure toggles (`disable-modern-top`, `disable-kill`) that may diverge from upstream expectations.
- VCS-tag source packaging can break if tag signatures or upstream history/tags change.
- `provides` for `libproc2.so` must be kept synchronized with actual library ABI shipped.

## Study Notes
- Script is straightforward and does not patch sources; it packages near-upstream behavior with targeted feature toggles.
- Compatibility fields indicate this package is the canonical replacement for older process utility package names.
