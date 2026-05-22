# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-issue-edit.1.asciidoc`

## Purpose
- The pkgctl issue edit command is used to modify an existing issue in Arch Linux packaging projects.

## Important Symbols/Config
- Command identity: `pkgctl-issue-edit - Edit and modify an issue`
- Invocation pattern: `pkgctl issue edit [OPTIONS] [IID]`
- Key flags/subcommands: `-p, --package* 'PKGBASE'`, `-t, --title* 'TITLE'`, `-e, --edit`, `--recover`, `--confidentiality* 'TYPE'`, `--priority* 'PRIORITY'`, `--resolution* 'REASON'`, `--scope* 'SCOPE'` ...

## Dependencies
- Related tools/manpages: `pkgctl-issue-edit(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Remote API interactions depend on project context and can mutate issue/repository state.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-issue-edit.1.asciidoc` | size `2169` bytes | type `text/asciidoc`.
