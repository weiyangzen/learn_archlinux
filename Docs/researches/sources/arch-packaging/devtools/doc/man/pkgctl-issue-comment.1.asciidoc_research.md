# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-issue-comment.1.asciidoc`

## Purpose
- This command allows users to add comments to an issue in Arch Linux packaging projects.

## Important Symbols/Config
- Command identity: `pkgctl-issue-comment - Comment on an issue`
- Invocation pattern: `pkgctl issue comment [OPTIONS] [IID]`
- Key flags/subcommands: `-p, --package PKGBASE`, `-m, --message MSG`, `-e, --edit`, `-h, --help`

## Dependencies
- Related tools/manpages: `pkgctl-issue-comment(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Remote API interactions depend on project context and can mutate issue/repository state.

## Study Notes
- Use this page as CLI contract reference; verify implementation parity when changing scripts or wrappers.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-issue-comment.1.asciidoc` | size `1095` bytes | type `text/asciidoc`.
