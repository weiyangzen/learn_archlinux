# Folder Research: sources/arch-packaging/aurweb/aurweb/auth

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/aurweb/auth/__init__.py`

- Status: `OK`
- This module provides FastAPI/Starlette authentication plumbing for aurweb web requests. It defines:
- - anonymous-user stubs used when no valid session exists,

### `sources/arch-packaging/aurweb/aurweb/auth/creds.py`

- Status: `OK`
- Defines numeric credential identifiers and maps each credential to allowed account-type IDs. This is the central static authorization matrix for many account, comment, package-base, and package-request actions.
- - Credential constants (examples):


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
