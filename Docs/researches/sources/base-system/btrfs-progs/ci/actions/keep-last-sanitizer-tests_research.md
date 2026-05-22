## File
`sources/base-system/btrfs-progs/ci/actions/keep-last-sanitizer-tests`

## Purpose
Keeps only the latest `Sanitizer checks` run on `master` and `sanitize-test`; deletes older runs.

## Important Symbols / Config
- `workflow='Sanitizer checks'`
- `repo="kdave/btrfs-progs"`
- Branch list: `master sanitize-test`
- Deletion selector: `jq '.[1:] | .[].databaseId'`.

## Dependencies
- `gh`, `jq`, POSIX shell.

## Integration Role
Cleanup utility for sanitizer workflow retention, preserving current branch health signal while reducing stored run history.

## Risks
- Aggressive pruning removes historical sanitizer diagnostics.
- Hardcoded branch/workflow names and 100-item limit.
- No confirmation or dry-run behavior.

## Study Notes
- Same core retention template as coverage/ci-image/static-binaries scripts.
- Workflow naming must match GitHub UI name exactly.
