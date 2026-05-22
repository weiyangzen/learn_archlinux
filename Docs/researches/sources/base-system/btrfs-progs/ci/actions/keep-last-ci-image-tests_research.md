## File
`sources/base-system/btrfs-progs/ci/actions/keep-last-ci-image-tests`

## Purpose
Retains only the most recent run per branch for `CI image tests` on `master` and `release-test`; deletes older runs from the latest 100 listed entries.

## Important Symbols / Config
- `workflow='CI image tests'`
- `repo="kdave/btrfs-progs"`
- Branch loop: `master release-test`
- Retention logic via `jq '.[1:] | .[].databaseId'` (skip newest item index `0`).

## Dependencies
- `gh`, `jq`, POSIX shell.

## Integration Role
Targeted retention script to control artifact/run growth for CI image testing workflows while preserving a latest baseline per tracked branch.

## Risks
- Assumes `gh run list` ordering is newest-first.
- If branch has zero/one run, no deletion occurs (expected but implicit behavior).
- Hardcoded branch/workflow names and `--limit 100` may miss older backlog.

## Study Notes
- Pattern is reused in several sibling scripts with only workflow and branch list differences.
- No dry-run mode; all selected IDs are immediately deleted.
