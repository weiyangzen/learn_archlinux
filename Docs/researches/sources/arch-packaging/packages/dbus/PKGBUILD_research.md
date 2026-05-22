# Research: sources/arch-packaging/packages/dbus/PKGBUILD

## Purpose
Primary Arch packaging recipe for dbus, defining build/test/install flow and split package outputs: `dbus`, `dbus-daemon-units`, and `dbus-docs`.

## Important symbols/config
- Core metadata: `pkgver=1.16.2`, `pkgrel=1`, `arch=(x86_64)`, dual-license expression.
- Sources:
- Signed upstream git tag: `git+https://gitlab.freedesktop.org/dbus/dbus.git?signed#tag=dbus-$pkgver`.
- Downstream patch `0001-Arch-Linux-tweaks.patch`.
- Pacman hook `dbus-reload.hook`.
- Integrity and trust: `b2sums` for all sources + `validpgpkeys` (Simon McVittie).
- `build()` meson options disable AppArmor/SELinux/launchd/kqueue/X11 autolaunch and set `dbus_user=dbus`.
- `check()` runs `meson test --print-errorlogs`.
- `_pick()` helper relocates files into staging dirs for split packaging.
- `package_dbus()` installs runtime package + libalpm hook + upstream license files.
- `package_dbus-daemon-units()` installs only system/user unit files; conflicts `dbus-broker-units`.
- `package_dbus-docs()` installs extracted docs subset.

## Dependencies
- Build-time: meson/toolchain/doc generators/systemd tooling (`docbook-xsl`, `doxygen`, `glib2`, `xmlto`, etc.).
- Runtime: `audit`, `expat`, `glibc`, `libcap-ng`, `systemd-libs` plus explicit SONAME deps in `package_dbus()`.
- Depends on patch/hook side files in same directory.

## Integration role
Central integration node connecting upstream code, Arch policy patches, package splitting, ALPM hooks, and license installation behavior.

## Risks
- Split-package choreography (`_pick`, `mv`, staged dirs) is sensitive to upstream install path changes.
- Meson option changes upstream could alter semantics or break disabled-feature assumptions.
- Hook placement means post-transaction behavior impacts system bus reload timing.

## Study notes
- `provides/conflicts/replaces` on `libdbus` preserve transition compatibility.
- Using signed git tags rather than release tarballs emphasizes source authenticity checks in build pipeline.
