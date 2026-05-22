# Research: `sources/arch-packaging/devtools/doc/man/export-pkgbuild-keys.1.asciidoc`

## Purpose
- Export the PGP keys from a PKGBUILDs validpgpkeys array into the keys/pgp/ subdirectory.

## Important Symbols/Config
- Command identity: `export-pkgbuild-keys - Export valid source signing keys from a PKGBUILD`
- Invocation pattern: `export-pkgbuild-keys`
- Key flags/subcommands: `-h, --help`

## Dependencies
- Related tools/manpages: not explicitly enumerated in this source.

## Integration Role
- CLI documentation that contributes to devtools discoverability and operational consistency.

## Risks
- Build environment drift (config, cache, mount, arch) can cause irreproducible results.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/export-pkgbuild-keys.1.asciidoc` | size `458` bytes | type `text/asciidoc`.
