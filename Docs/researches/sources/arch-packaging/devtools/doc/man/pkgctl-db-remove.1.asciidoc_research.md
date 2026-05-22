# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-db-remove.1.asciidoc`

## Purpose
- Remove packages from pacman repositories.

## Important Symbols/Config
- Command identity: `pkgctl-db-remove - Remove packages from binary repositories`
- Invocation pattern: `pkgctl db remove [OPTIONS] [REPO] [PKGBASE]...`
- Key flags/subcommands: `--partial`, `-a, --arch* 'ARCH'`, `--noconfirm`, `-h, --help`

## Dependencies
- Related tools/manpages: `pkgctl-db-remove(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Cleanup/removal operations can delete state or artifacts; dry-runs/confirmation matter.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-db-remove.1.asciidoc` | size `1040` bytes | type `text/asciidoc`.
