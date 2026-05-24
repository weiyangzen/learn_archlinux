# Folder Research: sources/base-system/btrfs-progs/ci/actions

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 10
- Recursive files: 10
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/btrfs-progs/ci/actions/delete-all-failed-devel-runs`

- Status: `OK`
- `sources/base-system/btrfs-progs/ci/actions/delete-all-failed-devel-runs`
- Deletes failed workflow runs for the `Devel build and tests` workflow in `kdave/btrfs-progs`, up to the latest 100 runs.

### `sources/base-system/btrfs-progs/ci/actions/delete-all-runs-of-branch`

- Status: `OK`
- `sources/base-system/btrfs-progs/ci/actions/delete-all-runs-of-branch`
- Deletes all workflow runs for a provided branch in `kdave/btrfs-progs` (latest 100), with limited branch protection checks and interactive confirmation.

### `sources/base-system/btrfs-progs/ci/actions/keep-last-ci-image-tests`

- Status: `OK`
- `sources/base-system/btrfs-progs/ci/actions/keep-last-ci-image-tests`
- Retains only the most recent run per branch for `CI image tests` on `master` and `release-test`; deletes older runs from the latest 100 listed entries.

### `sources/base-system/btrfs-progs/ci/actions/keep-last-codeql-tests`

- Status: `OK`
- `sources/base-system/btrfs-progs/ci/actions/keep-last-codeql-tests`
- Retains only the latest `CodeQL (Advanced)` run on `master`; deletes older runs among the newest 100 entries.

### `sources/base-system/btrfs-progs/ci/actions/keep-last-coverage`

- Status: `OK`
- `sources/base-system/btrfs-progs/ci/actions/keep-last-coverage`
- Keeps only the newest `Code coverage tests` run on `master` and `coverage-test`; deletes older runs from the listed set.

### `sources/base-system/btrfs-progs/ci/actions/keep-last-devel-runs`

- Status: `OK`
- `sources/base-system/btrfs-progs/ci/actions/keep-last-devel-runs`
- Retains the 10 newest runs of workflow `Devel build and tests` and deletes older runs (from the first 100 retrieved entries).

### `sources/base-system/btrfs-progs/ci/actions/keep-last-sanitizer-tests`

- Status: `OK`
- `sources/base-system/btrfs-progs/ci/actions/keep-last-sanitizer-tests`
- Keeps only the latest `Sanitizer checks` run on `master` and `sanitize-test`; deletes older runs.

### `sources/base-system/btrfs-progs/ci/actions/keep-last-static-binaries`

- Status: `OK`
- `sources/base-system/btrfs-progs/ci/actions/keep-last-static-binaries`
- Retains only latest `Static binaries` run on `master` and `release-test`, deleting older runs.

### `sources/base-system/btrfs-progs/ci/actions/keep-last-week`

- Status: `OK`
- `sources/base-system/btrfs-progs/ci/actions/keep-last-week`
- Deletes CI workflow runs older than about one week (`daysmax=8`) across a curated set of workflows, based on each run’s `startedAt` timestamp.

### `sources/base-system/btrfs-progs/ci/actions/update-artifacts`

- Status: `OK`
- `sources/base-system/btrfs-progs/ci/actions/update-artifacts`
- Uploads static binary artifacts from the latest `Static binaries` workflow run on `master` to a specified GitHub release tag in `kdave/btrfs-progs`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
