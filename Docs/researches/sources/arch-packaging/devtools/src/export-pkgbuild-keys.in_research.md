# Research: sources/arch-packaging/devtools/src/export-pkgbuild-keys.in

## Purpose
Exports `validpgpkeys` declared in `PKGBUILD` into repository-tracked armored key files at `keys/pgp/*.asc`.

## Important Symbols / Config
- Reads `validpgpkeys` by sourcing `PKGBUILD` in a subshell/mapfile pipeline.
- Exports minimal public key material using:
  `gpg --armor --export --export-options export-minimal`.
- Existing key fallback behavior:
  - export failure + existing file => warning
  - export failure + missing file => hard error

## Dependencies
`lib/common.sh`, `gpg`, `mktemp`, local `PKGBUILD`.

## Integration Role
Supports release provenance by vendoring upstream source-signing keys alongside package metadata.

## Risks
- Depends on local GPG keyring availability.
- `gpg --export` failure is inferred from output file existence (explicitly compensates for weak exit status behavior).

## Study Notes
Commonly called from `commitpkg` to keep key material synchronized with `validpgpkeys` declarations.
