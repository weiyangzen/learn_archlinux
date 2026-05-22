# Research: sources/arch-packaging/packages/iana-etc/PKGBUILD

## Purpose
Build recipe that packages IANA protocol/service registries into Arch Linux files: canonical snapshots under `/usr/share/iana-etc` and generated compatibility files `/etc/protocols` and `/etc/services`.

## Important Symbols / Config
- Core metadata: `pkgname=iana-etc`, `pkgver=20260511`, `_ports=service-names-port-numbers-${pkgver}`, `_protocols=protocol-numbers-20260310`, `pkgrel=1`, `arch=('any')`.
- Sources pinned to Arch-hosted versioned XML snapshots, not live IANA URLs.
- `backup=('etc/'{protocols,services})` to preserve local admin changes.
- Installs:
  - `license-from-upstream` -> `/usr/share/licenses/iana-etc/LICENSE`
  - `_ports.xml` -> `/usr/share/iana-etc/port-numbers.iana`
  - `_protocols.xml` -> `/usr/share/iana-etc/protocol-numbers.iana`
- Uses two `gawk` transforms:
  - Protocols: emit lowercase short name, numeric value, canonical name.
  - Services: emit `name port/proto`; excludes `Unassigned`, `Reserved`, `historic`, and names containing `(`.

## Dependencies
- Runtime build tooling: `bash`, `install`, `gawk`.
- Input data dependency on XML schema/content of IANA snapshots.
- Checksum locking for reproducible source integrity.

## Integration Role
Primary authoritative build logic for package release; `.SRCINFO` and update tooling orbit this file.

## Risks
- Parsing is regex/field-position based, so XML structure changes could silently corrupt generated `/etc` outputs.
- `_protocols` version is manually pinned and currently not tied to `pkgver`; can drift.
- Filter rules may drop legitimate records (`historic` substring, parenthesized names) if semantics evolve.

## Study Notes
- Comments document original unversioned URLs, while production source uses archived/versioned mirrors for deterministic builds.
