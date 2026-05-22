## File
`sources/base-system/btrfs-progs/ci/actions/keep-last-static-binaries`

## Purpose
Retains only latest `Static binaries` run on `master` and `release-test`, deleting older runs.

## Important Symbols / Config
- `workflow='Static binaries'`
- `repo="kdave/btrfs-progs"`
- Branch loop: `master release-test`
- ID extraction after newest run skip: `jq '.[1:] | .[].databaseId'`.

## Dependencies
- `gh`, `jq`, POSIX shell.

## Integration Role
Supports retention hygiene for static binary build workflows whose artifacts are often large and release-oriented.

## Risks
- Historical build provenance in workflow runs is removed except newest per branch.
- Depends on ordering guarantees and exact workflow label.
- Handles at most 100 runs per branch per invocation.

## Study Notes
- Closely coupled with `update-artifacts`, which consumes artifacts from latest static binaries run.
- Shares standardized dependency checks and delete loop pattern.
