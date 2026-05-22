# Research: `sources/arch-packaging/devtools/doc/man/diffpkg.1.asciidoc`

## Purpose
- Searches for a locally built package corresponding to the PKGBUILD, and downloads the last version of that package from the Pacman repositories.

## Important Symbols/Config
- Command identity: `diffpkg - Compare package files using different modes.`
- Invocation pattern: `diffpkg [OPTIONS] [MODES] [FILE|PKGNAME...]`
- Key flags/subcommands: `-M, --makepkg-config`, `-P, --pool*='DIR'`, `-v, --verbose`, `-h, --help`, `--color*[='WHEN']`, `-u, -U, --unified`, `-y, --side-by-side`, `-W, --width*[='NUM']` ...
- Hardcoded/mentioned paths: `/srv/ftp/pool`

## Dependencies
- Related tools/manpages: not explicitly enumerated in this source.

## Integration Role
- Documents package QA/introspection utilities that validate ABI, reproducibility, or runtime link correctness.

## Risks
- Build environment drift (config, cache, mount, arch) can cause irreproducible results.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/diffpkg.1.asciidoc` | size `1747` bytes | type `text/asciidoc`.
