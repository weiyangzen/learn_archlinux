# Research: sources/arch-packaging/packages/cryptsetup/PKGBUILD

## Purpose
Primary Arch build recipe for producing the `cryptsetup` binary package from upstream source.

## Important symbols/config
- Package identity: `pkgname=cryptsetup`, `pkgver=2.8.6`, `pkgrel=1`, `arch=('x86_64')`.
- Metadata: `license=('GPL-2.0-or-later')`, upstream URL points to GitLab project.
- Runtime dependencies include package-level and SONAME-level entries across device-mapper, OpenSSL, util-linux libs, and json-c.
- Build config:
  - `./configure --prefix=/usr --sbindir=/usr/bin --disable-ssh-token --disable-static`
  - `sed` patch injects linker flags (`-Wl,-O1,--as-needed`) into `libtool`.
- Verification and sources:
  - Tarball + `.sign` fetched from kernel.org path derived from `${pkgver%.*}`.
  - PGP key pinned via `validpgpkeys` fingerprint.
- Functions: `build()`, `check()`, `package()` with doc install (`FAQ.md`, `Keyring.txt`, `LUKS2-locking.txt`).

## Dependencies
- External tools: autotools build chain, `make`, `asciidoctor`.
- Test deps: `jq`, `procps-ng`, `xxd`.
- Packaging ecosystem dependencies: `makepkg`, pacman/Arch toolchain, keyring trust setup.

## Integration role
Defines full packaging lifecycle (compile, test, install, docs), and is the source of truth from which `.SRCINFO` is derived.

## Risks
- Source URL pattern based on `${pkgver%.*}` can break if upstream directory scheme changes.
- `--disable-ssh-token` intentionally omits SSH token support; feature expectations must match downstream users.
- `make check` may be environment-sensitive and can fail in constrained build chroots.
- Manual `libtool` edit can become fragile if upstream build scripts change.

## Study notes
- After version/dependency edits, regenerate `.SRCINFO` and refresh checksums/signature expectations.
- Revalidate `conflicts=('mkinitcpio<38-1')` necessity when mkinitcpio policy changes.
- Confirm doc install paths remain accurate across upstream releases.
