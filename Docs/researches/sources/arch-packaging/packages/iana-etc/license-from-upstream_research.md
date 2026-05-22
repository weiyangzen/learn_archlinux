# Research: sources/arch-packaging/packages/iana-etc/license-from-upstream

## Purpose
Short upstream licensing/provenance statement bundled into the package license path for shipped IANA data files.

## Important Symbols / Config
- Exact statement: content is “inelligible” for copyright protection (note: likely typo for “ineligible”).
- Installed by `PKGBUILD` as `/usr/share/licenses/iana-etc/LICENSE`.

## Dependencies
- Referenced directly by `PKGBUILD` and included in `source` + `sha256sums`.
- Covered by repository REUSE annotation set.

## Integration Role
Bridges legal context between upstream registry data and Arch package distribution requirements.

## Risks
- Typographical error in legal wording could create ambiguity for downstream consumers.
- Extremely terse text may be insufficient for strict compliance policies in some environments.

## Study Notes
- Kept as an explicit source artifact to make legal provenance reproducible and checksum-verifiable.
