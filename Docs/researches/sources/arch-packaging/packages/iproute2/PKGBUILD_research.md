# Research: sources/arch-packaging/packages/iproute2/PKGBUILD

## Purpose
Canonical Arch build recipe for packaging `iproute2` version `7.0.0-1` from upstream git tag plus one downstream FHS patch.

## Important Symbols / Config
- Package identity:
  - `pkgname=iproute2`, `pkgver=7.0.0`, `pkgrel=1`
  - `arch=('x86_64')`, `license=('GPL-2.0-or-later')`
- Dependency model:
  - Runtime: `glibc`, `libxtables.so`, `libcap`, `libelf`, `libbpf`
  - Build: `git`, `db`, `linux-atm`, `iptables`
  - Optional runtime: `db`, `linux-atm`, `python`
- Source + verification:
  - Git tag source: `.../${pkgname}.git#tag=v${pkgver}`
  - Patch source: `0001-make-iproute2-fhs-compliant.patch`
  - `validpgpkeys` set to Stephen Hemminger key fingerprint
  - `sha256sums` for both sources
- Build phases:
  - `prepare()`: applies FHS patch with `patch -Np1`
  - `build()`: `./configure --color auto` then `make`
  - `package()`: `make DESTDIR="${pkgdir}" SBINDIR="/usr/bin" install`

## Dependencies
Depends on make/configure toolchain, upstream repository tag availability, and local patch applicability.

## Integration Role
Defines deterministic packaging behavior and installation layout adjustments for Arch distribution expectations.

## Risks
- Tag/source checksum mismatch or upstream retag events break reproducibility.
- Local patch conflict on version bump can block builds.
- `SBINDIR="/usr/bin"` installation choice must remain consistent with Arch policy/tooling expectations.

## Study Notes
- `.SRCINFO` mirrors this file’s metadata, suggesting packaging metadata is currently synchronized.
- Explicit `libxtables.so` comment indicates flexible provider (`iptables` or `iptables-legacy`).
