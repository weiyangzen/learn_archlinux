# Research: `sources/arch-packaging/devtools/doc/man/makechrootpkg.1.asciidoc`

## Purpose
- Run this script in a directory containing a PKGBUILD to build a package inside a clean chroot.

## Important Symbols/Config
- Command identity: `makechrootpkg - Build a PKGBUILD in a given chroot environment`
- Invocation pattern: `makechrootpkg [OPTIONS] -r <chrootdir> [--] [makepkg args]`
- Key flags/subcommands: `-h`, `-c`, `-d* <dir>`, `-D* <dir>`, `-t* <dir>[:opts]`, `-u`, `-r* <dir>`, `-I* <pkg>` ...
- Environment/config symbols: `MAKEFLAGS`, `NPROC`, `PACKAGER`

## Dependencies
- Related tools/manpages: `makepkg.conf(5)`, `systemd-nspawn(1)`
- See-also links: `systemd-nspawn(1)`

## Integration Role
- Documents clean-chroot build infrastructure used by Arch packagers and by higher-level tooling.

## Risks
- Cleanup/removal operations can delete state or artifacts; dry-runs/confirmation matter.
- Build environment drift (config, cache, mount, arch) can cause irreproducible results.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/makechrootpkg.1.asciidoc` | size `1934` bytes | type `text/asciidoc`.
