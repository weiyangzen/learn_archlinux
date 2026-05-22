# Research: `sources/arch-packaging/devtools/doc/man/checkpkg.1.asciidoc`

## Purpose
- Searches for a locally built package corresponding to the PKGBUILD, and downloads the last version of that package from the Pacman repositories.

## Important Symbols/Config
- Command identity: `checkpkg - Compare the current build package with the repository version`
- Invocation pattern: `checkpkg`
- Key flags/subcommands: `-r, --rmdir`, `-w, --warn`, `-M, --makepkg-config`, `-h, --help`

## Dependencies
- Related tools/manpages: not explicitly enumerated in this source.
- See-also links: `find-libprovides(1)`

## Integration Role
- Documents package QA/introspection utilities that validate ABI, reproducibility, or runtime link correctness.

## Risks
- Cleanup/removal operations can delete state or artifacts; dry-runs/confirmation matter.
- Build environment drift (config, cache, mount, arch) can cause irreproducible results.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/checkpkg.1.asciidoc` | size `987` bytes | type `text/asciidoc`.
