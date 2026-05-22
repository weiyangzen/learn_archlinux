# Research: `sources/arch-packaging/devtools/doc/man/pkgctl-issue.1.asciidoc`

## Purpose
- Work with GitLab packaging issues.

## Important Symbols/Config
- Command identity: `pkgctl-issue - Work with GitLab packaging issues`
- Invocation pattern: `pkgctl issue [SUBCOMMAND] [OPTIONS]`
- Key flags/subcommands: `-h, --help`

## Dependencies
- Related tools/manpages: `pkgctl-issue(1)`, `pkgctl-issue-close(1)`, `pkgctl-issue-comment(1)`, `pkgctl-issue-create(1)`, `pkgctl-issue-edit(1)`, `pkgctl-issue-list(1)`, `pkgctl-issue-move(1)`, `pkgctl-issue-reopen(1)`, `pkgctl-issue-view(1)`
- See-also links: `pkgctl-issue-close(1)`, `pkgctl-issue-comment(1)`, `pkgctl-issue-create(1)`, `pkgctl-issue-edit(1)`, `pkgctl-issue-list(1)`, `pkgctl-issue-move(1)`, `pkgctl-issue-reopen(1)`, `pkgctl-issue-view(1)`

## Integration Role
- Part of the `pkgctl` command documentation surface; defines user-facing behavior and CLI contract for packaging/repository workflows.

## Risks
- Remote API interactions depend on project context and can mutate issue/repository state.

## Study Notes
- This page is primarily a command-group router; study downstream subcommand manpages for operational detail.
- Source metadata: `sources/arch-packaging/devtools/doc/man/pkgctl-issue.1.asciidoc` | size `898` bytes | type `text/asciidoc`.
