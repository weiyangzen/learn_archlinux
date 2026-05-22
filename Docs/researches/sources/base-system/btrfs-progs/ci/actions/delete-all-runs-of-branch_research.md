## File
`sources/base-system/btrfs-progs/ci/actions/delete-all-runs-of-branch`

## Purpose
Deletes all workflow runs for a provided branch in `kdave/btrfs-progs` (latest 100), with limited branch protection checks and interactive confirmation.

## Important Symbols / Config
- `repo="kdave/btrfs-progs"`
- Input: `branch="$1"` (required positional argument).
- Guard functions:
  - `notthatone()` blocks deletion for `master`.
  - `areyousure()` warns for `devel`.
- Interactive gate:
  - prompts user and requires exact `y` input.
- Deletion pipeline:
  - `gh run list ... --branch "$branch" --json databaseId`
  - `jq '.[].databaseId'`
  - `gh run delete <id>`

## Dependencies
- `gh`, `jq`.
- Interactive stdin (uses `read -n 1`).
- Shell compatibility for the `read -n` flag.

## Integration Role
Administrative script for branch-level CI history cleanup, usable when stale feature/release branches should have CI runs removed.

## Risks
- `read -n 1` is not portable in all `/bin/sh` implementations.
- Only `master` and `devel` have explicit handling; other critical branches are not protected.
- Hard limit of 100 runs per call.
- Broad deletion scope if branch name is supplied incorrectly.

## Study Notes
- This is the only script in the set with an explicit interactive confirmation.
- Safety model is policy-by-branch-name rather than role/permission checks.
