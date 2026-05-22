# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-aur.1.asciidoc`

## Purpose
- Provides a suite of tools designed for managing and interacting with the Arch User Repository (AUR).

## Important Symbols/Config
- Command identity: `pkgctl-aur - Interact with the Arch User Repository (AUR)`
- Invocation pattern: `pkgctl aur [OPTIONS] [SUBCOMMAND]`
- Key flags/subcommands: `-h, --help`

## Dependencies
- Related tools/manpages: `pkgctl-aur(1)`, `pkgctl-aur-drop-from-repo(1)`
- See-also links: `pkgctl-aur-drop-from-repo(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Manpage/source drift can mislead operators if implementation behavior changes without doc updates.

## Study Notes
- This page is primarily a command-group router; study downstream subcommand manpages for operational detail.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-aur.1.asciidoc` | size `694` bytes | type `text/asciidoc`.
