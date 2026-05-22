# Research: sources/arch-packaging/packages/lvm2/PKGBUILD

## Purpose
Arch Linux build recipe for split packaging of upstream `lvm2` into `lvm2` tools and `device-mapper` libraries/tools.

## Important Symbols / Config
- Core package identity: `pkgbase=lvm2`, `pkgver=2.03.41`, `pkgrel=1`, `arch=('x86_64')`.
- Split outputs: `pkgname=('lvm2' 'device-mapper')`.
- Source acquisition uses signed upstream git tag: `git+https://gitlab.com/lvmteam/lvm2.git#tag=v${pkgver//./_}?signed`.
- Local patch integrated in `prepare()`.
- `prepare()` actions:
- optional `_backports` array workflow via `git show ... | git apply`.
- strips `[Install]` sections from selected systemd unit templates to avoid undesired default enables.
- applies `install_lvm2` target patch.
- `build()` sets `CONFIG_SHELL=/bin/bash` and enables cmdlib, dmeventd, lvmpolld, udev integration, internal thin/cache backends, and systemd unit locations.
- `package_device-mapper()` installs only device-mapper artifacts plus selected socket activation symlink.
- `package_lvm2()` installs LVM utilities (`make -j1 ... install_lvm2`), `/etc/lvm` state dirs, and selected systemd enablement symlinks plus generators.

## Dependencies
- Build deps: `git`, `systemd`, `libaio`, `thin-provisioning-tools`.
- Runtime deps are intentionally split and explicit with `.so` constraints.
- Tight coupling to patch file and source-tree paths in upstream checkout.

## Integration Role
Primary integration point between Arch packaging policy and upstream lvm2 build system, especially for systemd behavior and split-package install targets.

## Risks
- Upstream build-system changes can break custom install targets or patch context.
- Systemd template edits via `sed` are brittle to filename/template layout changes.
- `-j1` in `install_lvm2` avoids race conditions but may hide underlying install parallelism issues.

## Study Notes
- Recipe is optimized for deterministic split packaging and controlled unit activation semantics in Arch.
- Signed tag verification plus pinned checksums increase supply-chain assurance.
