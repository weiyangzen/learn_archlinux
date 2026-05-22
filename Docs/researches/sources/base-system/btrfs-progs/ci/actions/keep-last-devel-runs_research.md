## File
`sources/base-system/btrfs-progs/ci/actions/keep-last-devel-runs`

## Purpose
Retains the 10 newest runs of workflow `Devel build and tests` and deletes older runs (from the first 100 retrieved entries).

## Important Symbols / Config
- `repo="kdave/btrfs-progs"`
- `from=11` indicates deletion starts from line 11 in the ID stream.
- Run selection:
  - `gh run list ... --workflow 'Devel build and tests' --json databaseId`
  - `jq '.[].databaseId' | tail -n +${from}`

## Dependencies
- `gh`, `jq`, `tail`.
- POSIX shell with debug/exit flags.

## Integration Role
Provides coarse retention by count rather than branch or age, focused on devel workflow history trimming.

## Risks
- Assumes list ordering is newest-first.
- Only top 100 runs are considered.
- Fixed `from=11` is policy embedded in script, not parameterized.

## Study Notes
- Distinct among peers for keeping N most recent (N=10) instead of only the last one.
- Could be generalized to accept retention count as an argument.
