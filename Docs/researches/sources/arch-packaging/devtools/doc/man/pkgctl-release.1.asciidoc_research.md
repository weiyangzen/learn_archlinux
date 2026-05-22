# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-release.1.asciidoc`

## Purpose
- Modified version controlled files will first be staged for commit, afterwards a Git tag matching the pkgver will be created and finally all build artifacts will be uploaded.

## Important Symbols/Config
- Command identity: `pkgctl-release - Release step to commit, tag and upload build artifacts`
- Invocation pattern: `pkgctl release [OPTIONS] [PATH...]`
- Key flags/subcommands: `-m, --message* 'MSG'`, `-r, --repo* 'REPO'`, `-s, --staging`, `-t, --testing`, `-u, --db-update`, `-h, --help`
- Environment/config symbols: `PATH`

## Dependencies
- Related tools/manpages: `pkgctl-db-update(1)`, `pkgctl-release(1)`
- See-also links: `pkgctl-db-update(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Build environment drift (config, cache, mount, arch) can cause irreproducible results.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-release.1.asciidoc` | size `1245` bytes | type `text/asciidoc`.
