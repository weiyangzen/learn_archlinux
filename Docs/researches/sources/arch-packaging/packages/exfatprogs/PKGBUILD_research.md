# Research: sources/arch-packaging/packages/exfatprogs/PKGBUILD

## Purpose
Primary Arch build recipe for packaging `exfatprogs` (userspace utilities for exFAT support with the kernel exfat driver).

## Important Symbols / Config
- Identity/version: `pkgname=exfatprogs`, `pkgver=1.3.2`, `pkgrel=1`
- Scope: `arch=('x86_64')`
- Runtime dependency: `depends=('glibc')`
- Package transition: `provides=('exfat-utils')`, `conflicts=('exfat-utils')`
- Source artifact: GitHub release tarball built from `${pkgver}`
- Integrity: fixed `b2sums` hash
- Build flow:
  - `prepare()`: runs `./autogen.sh`
  - `build()`: `./configure --prefix=/usr --sbindir=/usr/bin && make`
  - `package()`: staged `make install` plus explicit install of section-8 man pages from subdirs

## Dependencies
- Build-time implicit tooling: autotools chain (via `autogen.sh`/`configure`) and `make`
- Runtime: `glibc`
- Upstream source availability and stable tarball naming/version tags

## Integration Role
Defines how Arch transforms upstream source into binary package layout, including command path policy (`/usr/bin`) and compatibility replacement for prior `exfat-utils` package naming.

## Risks
- `autogen.sh` requirement may fail if upstream build bootstrap expectations change.
- Manual manpage install glob (`*/*.8`) can break if upstream doc layout changes.
- `arch=('x86_64')` excludes other architectures even if upstream is portable.

## Study Notes
- The script intentionally places traditionally sbin tools under `/usr/bin` to align with modern Arch filesystem policy.
- `.SRCINFO` appears synchronized with these fields.
