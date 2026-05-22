## Group
`group-000855-63d80bcbd20e`

## Scope Summary
This group contains 10 shell scripts under `sources/base-system/btrfs-progs/ci/actions` focused on GitHub Actions run retention and release artifact publication for `kdave/btrfs-progs`.

## Shared Patterns
- All scripts are operational maintenance utilities rather than build/test logic.
- Core dependency stack: `gh` + `jq` + shell loops.
- Most scripts are destructive (run deletion) and rely on hardcoded workflow/branch names.
- Retrieval windows are commonly limited to `--limit 100`, leaving potential long-tail history untouched.

## Key Integration Themes
- Retention by status (`delete-all-failed-devel-runs`), by branch (`delete-all-runs-of-branch`), by count (`keep-last-devel-runs`), and by age (`keep-last-week`).
- Retention scripts for specific workflows (`CI image`, `CodeQL`, `Coverage`, `Sanitizer`, `Static binaries`) share one-template logic: keep latest and delete the rest.
- `update-artifacts` consumes outputs from the `Static binaries` workflow and publishes release assets.

## Noted Risks Across Group
- Hardcoded workflow labels and branch names are brittle against CI naming changes.
- Limited portability in some scripts due to shell-specific constructs.
- No dry-run mode; deletion/upload operations are immediate.

## Per-File Research Docs
- `Docs/researches/sources/base-system/btrfs-progs/ci/actions/delete-all-failed-devel-runs_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/actions/delete-all-runs-of-branch_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/actions/keep-last-ci-image-tests_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/actions/keep-last-codeql-tests_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/actions/keep-last-coverage_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/actions/keep-last-devel-runs_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/actions/keep-last-sanitizer-tests_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/actions/keep-last-static-binaries_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/actions/keep-last-week_research.md`
- `Docs/researches/sources/base-system/btrfs-progs/ci/actions/update-artifacts_research.md`
