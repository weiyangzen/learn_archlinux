# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-auth-login.1.asciidoc`

## Purpose
- Interactively authenticate with the GitLab instance.

## Important Symbols/Config
- Command identity: `pkgctl-auth-login - Authenticate with the GitLab instance`
- Invocation pattern: `pkgctl auth login [OPTIONS]`
- Key flags/subcommands: `-g, --gen-access-token`, `-h, --help`
- Environment/config symbols: `DEVTOOLS_GITLAB_TOKEN`, `XDG_CONFIG_HOME`

## Dependencies
- Related tools/manpages: `pkgctl-auth-login(1)`, `pkgctl-auth-status(1)`
- See-also links: `pkgctl-auth-status(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Authentication/token flows require careful secret handling and least-privilege scopes.
- Remote API interactions depend on project context and can mutate issue/repository state.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-auth-login.1.asciidoc` | size `852` bytes | type `text/asciidoc`.
