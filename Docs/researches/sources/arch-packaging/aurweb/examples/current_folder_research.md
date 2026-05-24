# Folder Research: sources/arch-packaging/aurweb/examples

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 5
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/aurweb/examples/aurweb-git-auth.sh`

- Status: `OK`
- Minimal wrapper script that runs `aurweb-git-auth` via Poetry from the aurweb app directory. It is meant for external hooks/services that cannot directly activate the project virtualenv.
- - `aurweb_dir="$HOME"`: working directory anchor before launching app command.

### `sources/arch-packaging/aurweb/examples/aurweb-git-serve.sh`

- Status: `OK`
- Wrapper script to execute aurweb’s Git serve handler (`aurweb-git-serve`) through Poetry, enabling external Git transport hooks to call into the Python app environment.
- - `aurweb_dir="$HOME"`: deployment root assumption.

### `sources/arch-packaging/aurweb/examples/aurweb-git-update.sh`

- Status: `OK`
- External wrapper for running `aurweb-git-update` inside the aurweb Poetry environment; likely used by repository update hooks.
- - `aurweb_dir="$HOME"`

### `sources/arch-packaging/aurweb/examples/aurweb.service`

- Status: `OK`
- Example `systemd` unit for running aurweb as an ASGI service with Gunicorn + Uvicorn workers.
- - `[Unit] Description=aurweb asgi server`

### `sources/arch-packaging/aurweb/examples/jsonp.html`

- Status: `OK`
- Manual browser test page for aurweb RPC JSONP callback behavior. It builds a JSONP request and logs callback data to the developer console.
- - `rpcCallback(data)`: JSONP callback sink (`console.log`).


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
