# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-issue-move.1.asciidoc`

## Purpose
- The move command allows users to transfer an issue from one project to another within the Arch Linux packaging group.

## Important Symbols/Config
- Command identity: `pkgctl-issue-move - Move an issue to another project`
- Invocation pattern: `pkgctl issue move [OPTIONS] [IID] [DESTINATION_PACKAGE]`
- Key flags/subcommands: `-p, --package* 'PKGBASE'`, `-m, --message* 'MSG'`, `-e, --edit`, `-h, --help`

## Dependencies
- Related tools/manpages: `pkgctl-issue-move(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Remote API interactions depend on project context and can mutate issue/repository state.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-issue-move.1.asciidoc` | size `1207` bytes | type `text/asciidoc`.
