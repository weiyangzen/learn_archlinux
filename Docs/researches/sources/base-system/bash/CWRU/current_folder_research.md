# Folder Research: sources/base-system/bash/CWRU

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 11
- Direct child folders: 1

## Direct Child Folders

- `sources/base-system/bash/CWRU/misc`

## Direct File Signals

### `sources/base-system/bash/CWRU/README`

- Status: `OK`
- Catalog file for the `CWRU` supplemental patch directory in historical Bash sources. It identifies which artifacts are official notes/tools versus unsupported diffs that require manual adaptation.
- - Mentions core entries: `changelog`, `POSIX.NOTES`, `misc`, and `README`.

### `sources/base-system/bash/CWRU/audit-patch`

- Status: `OK`
- Mail-thread patchset (2007) adding optional Linux audit integration to Bash 3.2 so root command execution can be logged via kernel audit (`AUDIT_USER_CMD`).
- - Build/config toggles:

### `sources/base-system/bash/CWRU/changelog`

- Status: `OK`
- This per-file research document was synthesized from completed oversized-file chunk reports.
- Source path: `sources/base-system/bash/CWRU/changelog`

### `sources/base-system/bash/CWRU/mh-folder-comp`

- Status: `OK`
- Historical email + diff bundle (1994, against Bash 1.14.2) implementing MH mail folder completion using `+folder` prefixes in Bash/Readline.
- - Prefix behavior:

### `sources/base-system/bash/CWRU/sh-redir-hack`

- Status: `OK`
- Tiny parser hack note for `parse.y` enabling shell syntax compatibility for redirection before subshell compound commands (example: `< file (command)`) when compiled with `-DREDIRECTION_HACK`.
- - Parser production to add under `subshell`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
