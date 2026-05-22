# Research: `sources/arch-packaging/pacman/doc/BUILDINFO.5.asciidoc`

## Purpose
Man page specification for the `BUILDINFO` file emitted by `makepkg`, documenting reproducibility-oriented build environment metadata.

## Important Symbols / Config
- Format version documented: `format=2`
- Core identity fields: `pkgname`, `pkgbase`, `pkgver`, `pkgarch`
- Provenance fields: `pkgbuild_sha256sum`, `packager`, `builddate`, `builddir`, `startdir`
- Reproducibility fields: `buildtool`, `buildtoolver`, `buildenv[]`, `options[]`, `installed[]`

## Dependencies
- References `makepkg(8)`, `pacman(8)`, `makepkg.conf(5)`.
- Includes shared footer via `include::footer.asciidoc[]`.

## Integration Role
Defines the contract consumers can rely on when parsing package build metadata for auditing and reproducible-build validation.

## Risks
- Doc and producer implementation must stay synchronized; format drift can break downstream parsers.
- `installed[]` string formatting assumptions (`$pkgname-$pkgver-$pkgrel-$pkgarch`) are parser-sensitive.

## Study Notes
- Key-value, repeated-key arrays, one value per line; easy to parse with line-oriented tooling.
