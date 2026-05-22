# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-issue-list.1.asciidoc`

## Purpose
- The pkgctl issue list command is used to list issues associated with a specific packaging project or the entire packaging subgroup in Arch Linux.

## Important Symbols/Config
- Command identity: `pkgctl-issue-list - List project or group issues`
- Invocation pattern: `pkgctl issue list [OPTIONS] [PKGBASE]`
- Key flags/subcommands: `-g, --group`, `-w, --web`, `-h, --help`, `-A, --all`, `-c, --closed`, `-U, --unconfirmed`, `--search* 'SEARCH'`, `--in* 'LOCATION'` ...

## Dependencies
- Related tools/manpages: `pkgctl-issue-list(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Authentication/token flows require careful secret handling and least-privilege scopes.
- Remote API interactions depend on project context and can mutate issue/repository state.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-issue-list.1.asciidoc` | size `2533` bytes | type `text/asciidoc`.
