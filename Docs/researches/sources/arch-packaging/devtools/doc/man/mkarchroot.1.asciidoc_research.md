# Research: `sources/arch-packaging/devtools/doc/man/mkarchroot.1.asciidoc`

## Purpose
- 'mkarchroot' is a script to create an Arch Linux chroot at a specified location with specified packages.

## Important Symbols/Config
- Command identity: `mkarchroot - Creates an arch chroot in a specified location with a specified set of packages`
- Invocation pattern: `mkarchroot [options] [location] [packages]`
- Key flags/subcommands: `-U`, `-C* <file>`, `-M* <file>`, `-c* <dir>`, `-f* <src>[:<dst>]`, `-s`, `-h`

## Dependencies
- Related tools/manpages: `pacman(1)`
- See-also links: `pacman(1)`

## Integration Role
- Documents clean-chroot build infrastructure used by Arch packagers and by higher-level tooling.

## Risks
- Build environment drift (config, cache, mount, arch) can cause irreproducible results.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/mkarchroot.1.asciidoc` | size `980` bytes | type `text/asciidoc`.
