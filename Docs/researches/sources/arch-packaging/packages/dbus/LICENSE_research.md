# Research: sources/arch-packaging/packages/dbus/LICENSE

## Purpose
Repository-local license file (0BSD text) for Arch packaging contributions in this package directory.

## Important symbols/config
- Copyright holder: `Arch Linux Contributors`.
- Permission grant: copy/modify/distribute with or without fee.
- Warranty disclaimer and liability limitation.

## Dependencies
- Complements `REUSE.toml` annotations that mark packaging files as `SPDX-License-Identifier = "0BSD"`.

## Integration role
Provides auditable legal terms for packaging scripts/metadata distinct from upstream dbus source licensing.

## Risks
- Confusion risk if readers conflate this with upstream dbus project license (which is separately packaged from upstream sources).

## Study notes
- `PKGBUILD` installs upstream license artifacts (`COPYING`, `AFL-2.1`) into runtime packages, while this file covers packaging-repo authored files.
