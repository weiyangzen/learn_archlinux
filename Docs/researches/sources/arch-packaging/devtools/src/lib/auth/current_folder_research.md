# Folder Research: sources/arch-packaging/devtools/src/lib/auth

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 2
- Recursive files: 2
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/devtools/src/lib/auth/login.sh`

- Status: `OK`
- Implements interactive login flow for `pkgctl auth login` against the configured GitLab host. It gathers a personal access token from terminal input, validates it through the GitLab API, and persists auth-related conf...
- - Include guard: `DEVTOOLS_INCLUDE_AUTH_LOGIN_SH` prevents duplicate sourcing.

### `sources/arch-packaging/devtools/src/lib/auth/status.sh`

- Status: `OK`
- Implements `pkgctl auth status`, validating current GitLab authentication and displaying login identity plus token visibility (masked by default).
- - Include guard: `DEVTOOLS_INCLUDE_AUTH_STATUS_SH`.


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
