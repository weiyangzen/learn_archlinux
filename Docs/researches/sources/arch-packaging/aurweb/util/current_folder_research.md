# Folder Research: sources/arch-packaging/aurweb/util

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/util/fix-coverage`

- Status: `OK`
- `fix-coverage` is a utility script for post-processing Python `coverage.py` SQLite databases generated from a different filesystem root (notably Docker runs mounted under `/aurweb`). It copies an input `.coverage` fil...
- - `main()`: End-to-end workflow and exit-code control.

### `sources/arch-packaging/aurweb/util/sendmail`

- Status: `OK`
- `sendmail` is a test double for mail delivery. Instead of sending mail, it writes raw mail content from stdin into files under `test-emails/`, producing deterministic per-test artifacts for automated test inspection.
- - `dir='test-emails'`: output spool directory.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
