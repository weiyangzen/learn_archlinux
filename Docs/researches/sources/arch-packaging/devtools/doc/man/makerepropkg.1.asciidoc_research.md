# Research: `sources/arch-packaging/devtools/doc/man/makerepropkg.1.asciidoc`

## Purpose
- Given the path to a built pacman package(s), attempt to rebuild it using the PKGBUILD in the current directory.

## Important Symbols/Config
- Command identity: `makerepropkg - Rebuild a package to see if it is reproducible`
- Invocation pattern: `makerepropkg [OPTIONS] [<package_file|pkgname>...]`
- Key flags/subcommands: `-d`, `-n`, `-c`, `-M* <file>`, `-l* <chroot>`, `-h`

## Dependencies
- Related tools/manpages: `BUILDINFO(5)`

## Integration Role
- Documents package QA/introspection utilities that validate ABI, reproducibility, or runtime link correctness.

## Risks
- Build environment drift (config, cache, mount, arch) can cause irreproducible results.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/makerepropkg.1.asciidoc` | size `1955` bytes | type `text/asciidoc`.
