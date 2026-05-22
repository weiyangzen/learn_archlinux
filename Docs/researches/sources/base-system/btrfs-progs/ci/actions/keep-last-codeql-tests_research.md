## File
`sources/base-system/btrfs-progs/ci/actions/keep-last-codeql-tests`

## Purpose
Retains only the latest `CodeQL (Advanced)` run on `master`; deletes older runs among the newest 100 entries.

## Important Symbols / Config
- `workflow='CodeQL (Advanced)'`
- `repo="kdave/btrfs-progs"`
- Branch set contains only `master`.
- Deletion selector: `jq '.[1:] | .[].databaseId'`.

## Dependencies
- `gh`, `jq`, POSIX shell.

## Integration Role
Security-scan retention management script to keep only the most current CodeQL run for the primary branch.

## Risks
- Removes historical scan run records beyond the newest one.
- Depends on current workflow display name exact match.
- Limited retrieval window (`--limit 100`).

## Study Notes
- Single-branch variant of the shared “keep latest per branch” cleanup pattern.
- Explicit comment documents intent clearly for maintainers.
