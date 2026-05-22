# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-repo-create.1.asciidoc`

## Purpose
- Create a new Git packaging repository in the canonical GitLab namespace.

## Important Symbols/Config
- Command identity: `pkgctl-repo-create - Create a new GitLab package repository`
- Invocation pattern: `pkgctl repo create [OPTIONS] [PKGBASE...]`
- Key flags/subcommands: `-c, --clone`, `-h, --help`

## Dependencies
- Related tools/manpages: `pkgctl-auth(1)`, `pkgctl-repo-clone(1)`, `pkgctl-repo-configure(1)`, `pkgctl-repo-create(1)`
- See-also links: `pkgctl-auth(1)`, `pkgctl-repo-clone(1)`, `pkgctl-repo-configure(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Authentication/token flows require careful secret handling and least-privilege scopes.
- Build environment drift (config, cache, mount, arch) can cause irreproducible results.
- Remote API interactions depend on project context and can mutate issue/repository state.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-repo-create.1.asciidoc` | size `818` bytes | type `text/asciidoc`.
