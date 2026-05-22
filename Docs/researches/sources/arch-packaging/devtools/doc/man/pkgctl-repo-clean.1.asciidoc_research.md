# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-repo-clean.1.asciidoc`

## Purpose
- Cleans the working tree by recursively removing files that are not under version control, starting from the current directory.

## Important Symbols/Config
- Command identity: `pkgctl-repo-clean - Remove untracked files from the working tree`
- Invocation pattern: `pkgctl repo clean [OPTION] [PATH]...`
- Key flags/subcommands: `-i, --interactive`, `-n, --dry-run`, `-h, --help`
- Environment/config symbols: `PATH`

## Dependencies
- Related tools/manpages: `git-clean(1)`, `pkgctl-repo-clean(1)`
- See-also links: `git-clean(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Cleanup/removal operations can delete state or artifacts; dry-runs/confirmation matter.
- Build environment drift (config, cache, mount, arch) can cause irreproducible results.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-repo-clean.1.asciidoc` | size `731` bytes | type `text/asciidoc`.
