# Research: sources/arch-packaging/packages/nftables/PKGBUILD

## Purpose
Primary Arch package recipe for building/installing `nftables` userspace tooling, service unit, and Python wheel.

## Important Symbols / Config
- Identity/version: `pkgname=nftables`, `epoch=1`, `pkgver=1.1.6`, `pkgrel=3`.
- Source integrity: signed git tag source with pinned Netfilter Core Team PGP key and SHA-256 checksums for local assets.
- Build flow:
  - `prepare()`: applies two upstream commits via `git cherry-pick -n`, then `autoreconf -fiv`.
  - `build()`: configures with JSON + readline CLI, disables built-in python build, runs `make`, then builds Python wheel manually in `py/`.
  - `package()`: installs binaries, installs wheel via `python -m installer`, installs `/etc/nftables.conf` and systemd unit.
- Config policy: `backup=('etc/nftables.conf')`.

## Dependencies
- Runtime libs: `glibc`, `gmp`, `jansson`, `libmnl`, `libnftnl`, `readline`.
- Build stack: `asciidoc`, `git`, Python packaging tooling.
- Operational tie-in with `nftables.install` and `nftables.service` assets.

## Integration Role
Defines canonical build/install behavior for this package in Arch packaging pipelines and determines shipped artifacts/layout.

## Risks
- `cherry-pick` in `prepare()` can fail once upstream history changes or when patches are dropped/merged differently.
- Manual Python wheel path (`py/dist/*.whl`) can break if upstream packaging structure changes.
- `--sysconfdir=/usr/share` is unconventional; packaging compensates by explicitly installing `/etc/nftables.conf`.

## Study Notes
- Contains explicit workaround for Arch bug reference (`FS#79229`) to keep Python module importable.
- Systemd service is intentionally simple oneshot loading config file, with no reload action.
