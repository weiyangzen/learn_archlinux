# Folder Research: sources/arch-packaging/aurweb/conf

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 5
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/conf/cgitrc.proto`

- Status: `OK`
- Template cgit configuration for serving AUR Git repository browsing and clone endpoints under `/cgit/`.
- - `virtual-root=/cgit/`: URL prefix for cgit routes.

### `sources/arch-packaging/aurweb/conf/config.defaults`

- Status: `OK`
- Authoritative default configuration baseline for aurweb services (web app, FastAPI components, git serving/update hooks, notifications, maintenance, caching, auth/SSO, tracing, and archive jobs).
- - `[database]`: backend and connection defaults (`mysql`, socket path, DB/user names).

### `sources/arch-packaging/aurweb/conf/config.dev`

- Status: `OK`
- Development override config layered on top of `config.defaults` for local/container testing and debugging.
- - `[database]`: uses `mysql`, local DB name `aurweb`, user `root`, socket-based localhost connectivity.

### `sources/arch-packaging/aurweb/conf/fcgiwrap.service.proto`

- Status: `OK`
- Systemd service unit prototype for running `fcgiwrap`, providing CGI execution support for the web stack.
- - `[Unit]`:

### `sources/arch-packaging/aurweb/conf/fcgiwrap.socket.proto`

- Status: `OK`
- Systemd socket unit prototype for `fcgiwrap`, defining the FastCGI Unix socket endpoint and permissions.
- - `[Socket]`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
