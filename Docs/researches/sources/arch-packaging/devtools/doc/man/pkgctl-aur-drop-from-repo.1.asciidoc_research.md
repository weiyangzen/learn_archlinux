# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-aur-drop-from-repo.1.asciidoc`

## Purpose
- Drops a specified package from the official repositories to the Arch User Repository.

## Important Symbols/Config
- Command identity: `pkgctl-aur-drop-from-repo - Drop a package from the official repository to the AUR`
- Invocation pattern: `pkgctl aur drop-from-repo [OPTIONS] [PATH]...`
- Key flags/subcommands: `--no-disown`, `-f, --force`, `-h, --help`
- Environment/config symbols: `PATH`

## Dependencies
- Related tools/manpages: `pkgctl-aur-drop-from-repo(1)`, `pkgctl-db-remove(1)`
- See-also links: `pkgctl-db-remove(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Force-mode options can overwrite or bypass safeguards if used casually.
- Cleanup/removal operations can delete state or artifacts; dry-runs/confirmation matter.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-aur-drop-from-repo.1.asciidoc` | size `860` bytes | type `text/asciidoc`.
