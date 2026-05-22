## File
`sources/base-system/btrfs-progs/ci/actions/keep-last-coverage`

## Purpose
Keeps only the newest `Code coverage tests` run on `master` and `coverage-test`; deletes older runs from the listed set.

## Important Symbols / Config
- `workflow='Code coverage tests'`
- `repo="kdave/btrfs-progs"`
- Branch loop: `master coverage-test`
- Deletion source: `jq '.[1:] | .[].databaseId'`.

## Dependencies
- `gh`, `jq`, POSIX shell (`-x -e`).

## Integration Role
Retention helper for potentially heavy coverage workflows, minimizing retained CI run history while preserving latest state on tracked branches.

## Risks
- Historical coverage runs are pruned aggressively (only latest kept).
- Hardcoded branch names may diverge from active branch strategy.
- 100-run listing window may leave older runs untouched.

## Study Notes
- Script structure matches other “keep-last-*” scripts; operationally easy to batch/schedule.
- No output summarization other than per-ID delete logging.
