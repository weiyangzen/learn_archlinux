## File
`sources/base-system/btrfs-progs/ci/actions/keep-last-week`

## Purpose
Deletes CI workflow runs older than about one week (`daysmax=8`) across a curated set of workflows, based on each run’s `startedAt` timestamp.

## Important Symbols / Config
- `repo="kdave/btrfs-progs"`
- `daysmax=8`
- `clean_workflow()` function:
  - queries `databaseId,startedAt` via `gh run list --limit 100 --workflow <name>`
  - iterates JSON array by index `i`
  - computes `days=(now-ts)/3600/24`
  - deletes runs with `days >= daysmax`
- Covered workflows include testing, devel, pull-request, codespell, image tests, sanitizer, codeql, python bindings, coverage.

## Dependencies
- `gh`, `jq`, GNU-like `date` supporting `--date` and `%s` conversion.
- Shell supports `local` and `==` in test expressions (implementation-sensitive under `/bin/sh`).

## Integration Role
Broad time-based retention policy script spanning multiple CI pipelines; complements per-workflow/per-branch “keep last” scripts.

## Risks
- Portability concerns: `date --date`, `local`, `==`, and `-o` are not strictly portable POSIX `sh` constructs.
- Uses `--limit 100`, so runs older than the retrieved window may remain.
- Time parsing errors or timezone interpretation differences can affect deletion decisions.

## Study Notes
- Most policy-rich script in the set due to age calculation and multi-workflow coverage.
- Could be hardened with stricter shell portability or explicit `bash` shebang.
