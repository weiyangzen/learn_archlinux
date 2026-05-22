# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-search.1.asciidoc`

## Purpose
- Search for an expression across the GitLab packaging group.

## Important Symbols/Config
- Command identity: `pkgctl-search - Search for an expression across the GitLab packaging group`
- Invocation pattern: `pkgctl search [OPTIONS] QUERY`
- Key flags/subcommands: `-h, --help`, `--no-default-filter`, `--json`, `-F, --format* 'FORMAT'`, `-N, --no-line-number`

## Dependencies
- Related tools/manpages: `pkgctl-auth(1)`, `pkgctl-search(1)`
- See-also links: `pkgctl-auth(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Authentication/token flows require careful secret handling and least-privilege scopes.
- Remote API interactions depend on project context and can mutate issue/repository state.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-search.1.asciidoc` | size `1602` bytes | type `text/asciidoc`.
