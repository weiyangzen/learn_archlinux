# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-db-move.1.asciidoc`

## Purpose
- Move packages between binary repositories i.e.

## Important Symbols/Config
- Command identity: `pkgctl-db-move - Move packages between binary repositories.`
- Invocation pattern: `pkgctl db move [OPTIONS] [SOURCE_REPO] [TARGET_REPO] [PKGBASE]...`
- Key flags/subcommands: `-h, --help`

## Dependencies
- Related tools/manpages: `pkgctl-db-move(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Manpage/source drift can mislead operators if implementation behavior changes without doc updates.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-db-move.1.asciidoc` | size `385` bytes | type `text/asciidoc`.
