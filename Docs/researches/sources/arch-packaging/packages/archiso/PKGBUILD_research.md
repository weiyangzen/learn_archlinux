# Research: sources/arch-packaging/packages/archiso/PKGBUILD

## Purpose
Primary Arch package build recipe for `archiso`; declares metadata, dependencies, source verification, and install/check actions.

## Important Symbols / Config
- Identity/version: `pkgname=archiso`, `pkgver=88`, `pkgrel=1`
- Source: signed git tag `v$pkgver` from `https://gitlab.archlinux.org/archlinux/archiso.git`
- Verification: strict `sha512sums`, `b2sums`, and two trusted maintainer `validpgpkeys`
- Runtime dependency set includes filesystem/image tooling (`dosfstools`, `e2fsprogs`, `erofs-utils`, `libisoburn`, `squashfs-tools`)
- Optional dependency set enables testing/emulation and signature workflows (`qemu-desktop`, `edk2-ovmf`, `gnupg`, `openssl`, `grub`)
- `check()` runs `make -k check -C $pkgbase`
- `package()` installs via `make DESTDIR="$pkgdir" PREFIX=/usr install -C $pkgbase`

## Dependencies
Depends on `makepkg`, build toolchain, and upstream Makefile targets `check` and `install`.

## Integration Role
Core integration point between Arch packaging infrastructure and upstream `archiso` source tree.

## Risks
- Build/test breakage if upstream Makefile targets or install layout change.
- Signature/key maintenance burden (key revocation/rotation can block source verification).
- Hash mismatch on source changes requires intentional maintainer update.

## Study Notes
`PKGBUILD` is the authoritative source; `.SRCINFO` and update-automation files should be validated against it after any change.
