# Folder Research: sources/base-system/bluez/.github/workflows

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 7
- Recursive files: 7
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/base-system/bluez/.github/workflows/btsnoop-analyze.yml`

- Status: `OK`
- Dispatches Bluetooth trace analysis when a maintainer/user comments `/analyze` on a GitHub issue. It is a thin trigger wrapper around a reusable upstream workflow.
- - Event: `issue_comment` with type `created`.

### `sources/base-system/bluez/.github/workflows/btsnoop-analyzer.yml`

- Status: `OK`
- Automatically analyzes newly opened/reopened issues containing Bluetooth trace attachments/links, then posts staged analysis comments back to the issue.
- - Event: `issues` with types `opened`, `reopened`.

### `sources/base-system/bluez/.github/workflows/checkpatch.yml`

- Status: `OK`
- Runs Linux-style patch format/lint checks on pull requests and reports through a review-oriented action.
- - Event: all `pull_request` events.

### `sources/base-system/bluez/.github/workflows/ci.yml`

- Status: `OK`
- Runs primary pull-request CI via a BlueZ-maintained composite/action pipeline.
- - Event: PR lifecycle subset `opened`, `synchronize`, `reopened`.

### `sources/base-system/bluez/.github/workflows/codacy.yml`

- Status: `OK`
- Performs scheduled and event-driven Codacy security analysis and uploads SARIF results into GitHub code scanning.
- - Triggers:

### `sources/base-system/bluez/.github/workflows/stale.yml`

- Status: `OK`
- Automates stale issue/PR management by labeling and closing inactive items.
- - Schedule: daily cron `30 1 * * *`.

### `sources/base-system/bluez/.github/workflows/sync.yml`

- Status: `OK`
- Continuously mirrors upstream repositories and synchronizes Patchwork/PR state.
- - Schedule: every 5 minutes (`*/5 * * * *`).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
