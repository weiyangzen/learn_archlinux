# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-repo-switch.1.asciidoc`

## Purpose
- Switch a package source repository to a specified version, tag or branch.

## Important Symbols/Config
- Command identity: `pkgctl-repo-switch - Switch a package repository to a specified version`
- Invocation pattern: `pkgctl repo switch [OPTIONS] [VERSION] [PKGBASE]...`
- Key flags/subcommands: `--discard-changes`, `-f, --force`, `-h, --help`

## Dependencies
- Related tools/manpages: `pkgctl-repo-switch(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Force-mode options can overwrite or bypass safeguards if used casually.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-repo-switch.1.asciidoc` | size `886` bytes | type `text/asciidoc`.
