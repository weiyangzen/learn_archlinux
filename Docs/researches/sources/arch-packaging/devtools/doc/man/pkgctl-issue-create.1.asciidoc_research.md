# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-issue-create.1.asciidoc`

## Purpose
- The create command is used to create a new issue for an Arch Linux package.

## Important Symbols/Config
- Command identity: `pkgctl-issue-create - Create a new issue`
- Invocation pattern: `pkgctl issue create [OPTIONS]`
- Key flags/subcommands: `-p, --package* 'PKGBASE'`, `-t, --title* 'TITLE'`, `-F, --file* 'FILE'`, `-e, --edit`, `-w, --web`, `--recover`, `--confidentiality* 'TYPE'`, `--priority* 'PRIORITY'` ...

## Dependencies
- Related tools/manpages: `pkgctl-issue-create(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Remote API interactions depend on project context and can mutate issue/repository state.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-issue-create.1.asciidoc` | size `2110` bytes | type `text/asciidoc`.
