# Research: sources/arch-packaging/packages/e2fsprogs/PKGBUILD

## Purpose
Arch build recipe for split packages `e2fsprogs` and `fuse2fs`, fetching upstream from signed git tag and producing filesystem utilities plus optional FUSE driver binary.

## Important Symbols/Config
- Core package identity:
  - `pkgbase=e2fsprogs`, `pkgver=1.47.4`, `pkgrel=1`, `arch=('x86_64')`.
  - `license=('GPL' 'LGPL' 'MIT')`, URL set to e2fsprogs project site.
- Source integrity:
  - Signed source URL: `git+https://git.kernel.org/...#tag=v${pkgver}?signed`.
  - PGP trust anchor: Theodore Ts'o key fingerprint.
  - Fixed `sha256sums` for source reference.
- Build behavior:
  - `prepare()` comments out `init.d` install path in `misc/Makefile.in`.
  - `build()` configures shared libs, disables `fsck`, `uuidd`, bundled `libuuid`/`libblkid`, then rebuilds locale `.gmo` files.
- Packaging behavior:
  - `package_e2fsprogs()` installs tools/libs, normalizes script paths (`AWK`, `DIR`), removes static archives with shared equivalents, and excludes `fuse2fs` artifacts for split packaging.
  - `package_fuse2fs()` installs `misc/fuse2fs` binary and manpage; license symlink points to `e2fsprogs` license directory.

## Dependencies
- Build deps: `git`, `systemd`, `util-linux`, `fuse3`.
- Runtime deps:
  - `e2fsprogs`: `sh`, `util-linux-libs`; optional `lvm2`, `util-linux`, `smtp-forwarder` for scrub workflows.
  - `fuse2fs`: `fuse3`, `e2fsprogs`.

## Integration Role
Primary control point for Arch packaging policy decisions: split outputs, ABI exposure via `provides`, backup file tracking, and interaction with system libraries (`util-linux` stack) rather than duplicated upstream components.

## Risks
- Disabling `fsck`/`uuidd`/libuuid/libblkid can cause functional differences from upstream defaults; regression checks are important when upstream build system changes.
- Manual `sed` patching of generated scripts may become brittle if upstream script templates change.
- Static library removal is policy-aligned but can break consumers expecting `.a` artifacts from package repos.

## Study Notes
- Packaging intentionally prefers system-provided UUID/blkid stack.
- Split packaging is clean: `fuse2fs` is explicitly removed from main package then reinstalled from built tree into dedicated package.
