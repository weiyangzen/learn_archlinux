# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-auth-status.1.asciidoc`

## Purpose
- Verifies and displays information about your authentication state of services like the GitLab instance and reports issues if any.

## Important Symbols/Config
- Command identity: `pkgctl-auth-status - View authentication status`
- Invocation pattern: `pkgctl auth status [OPTIONS]`
- Key flags/subcommands: `-t, --show-token`, `-h, --help`

## Dependencies
- Related tools/manpages: `pkgctl-auth-login(1)`, `pkgctl-auth-status(1)`
- See-also links: `pkgctl-auth-login(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Authentication/token flows require careful secret handling and least-privilege scopes.
- Remote API interactions depend on project context and can mutate issue/repository state.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-auth-status.1.asciidoc` | size `481` bytes | type `text/asciidoc`.
