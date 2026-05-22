## File
`sources/base-system/btrfs-progs/ci/actions/delete-all-failed-devel-runs`

## Purpose
Deletes failed workflow runs for the `Devel build and tests` workflow in `kdave/btrfs-progs`, up to the latest 100 runs.

## Important Symbols / Config
- `workflow='Devel build and tests'`
- `repo="kdave/btrfs-progs"`
- Command pattern:
  - `gh run list ... --status failure --json databaseId`
  - `jq '.[].databaseId'`
  - `gh run delete <id>`

## Dependencies
- `gh` (GitHub CLI), authenticated and authorized for run deletion.
- `jq` for JSON parsing.
- POSIX shell (`/bin/sh`) with `-x -e` enabled.

## Integration Role
Repository maintenance helper for CI retention cleanup specific to failed devel runs. Likely used manually or from scheduled cleanup automation.

## Risks
- Hardcoded repo/workflow names couple behavior to current GitHub naming.
- Deletes are irreversible once executed.
- Uses command substitution over IDs without additional validation.
- Only fetches 100 runs per execution.

## Study Notes
- Similar to other cleanup scripts in this directory, but filters by failure status rather than branch or age.
- Safety is limited to dependency checks; there is no confirmation prompt.
