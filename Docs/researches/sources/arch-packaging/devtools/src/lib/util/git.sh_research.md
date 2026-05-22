# Research: sources/arch-packaging/devtools/src/lib/util/git.sh

## Purpose
Utility wrapper for small Git-related operations used by devtools scripts, especially deterministic patch extraction and SSH preflight checks against the configured GitLab host.

## Important Symbols / Config
- `DEVTOOLS_INCLUDE_UTIL_GIT_SH`: include guard preventing double sourcing.
- `_DEVTOOLS_LIBRARY_DIR`: defaults to `@pkgdatadir@`; used to source shared `common.sh`.
- `git_diff_tree(commit, path)`: emits a no-color, no-prefix, zero-context diff for a commit/path pair.
- `git_warmup_ssh_connection()`: runs `ssh -T git@${GITLAB_HOST}` and fails via `die` on error.
- External variable dependency: `GITLAB_HOST`.

## Dependencies
- Internal: `lib/common.sh` for `msg` and `die`.
- External binaries: `git`, `ssh`.

## Integration Role
Provides stable Git output formatting for downstream parsing/patch workflows and a reusable SSH-connectivity bootstrap for operations that require authenticated Git transport.

## Risks
- Hard dependency on `GITLAB_HOST`; unset/misconfigured value causes connection failure.
- `ssh -T` behavior depends on host key and account setup; first-use host key prompts can break automation.
- `git_diff_tree` assumes commit/path exist and does not do pre-validation in this helper.

## Study Notes
- Minimal surface area by design; mostly a compatibility/control layer over CLI invocations.
- Diff options (`--no-prefix`, `--unified=0`) indicate consumers likely expect machine-friendly output rather than review-oriented context.
