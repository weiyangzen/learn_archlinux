# Research: `sources/arch-packaging/devtools/doc/man/arch-nspawn.1.asciidoc`

## Purpose
- 'arch-nspawn' is a wrapper around systemd-nspawn to run command or OS in a namespace container such as a directory including base utilities of a OS.

## Important Symbols/Config
- Command identity: `arch-nspawn - Run a command or OS in a light-weight namespace container`
- Invocation pattern: `arch-nspawn [options] working-dir [systemd-nspawn arguments]`
- Key flags/subcommands: `-C* <file>`, `-M* <file>`, `-c* <dir>`, `-f* <src>[:<dst>]`, `-s`, `-h`
- Hardcoded/mentioned paths: `/etc/pacman.conf`

## Dependencies
- Related tools/manpages: not explicitly enumerated in this source.

## Integration Role
- Documents clean-chroot build infrastructure used by Arch packagers and by higher-level tooling.

## Risks
- Cleanup/removal operations can delete state or artifacts; dry-runs/confirmation matter.
- Build environment drift (config, cache, mount, arch) can cause irreproducible results.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/arch-nspawn.1.asciidoc` | size `1027` bytes | type `text/asciidoc`.
