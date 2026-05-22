# Research: `sources/arch-packaging/aurweb/aurweb/spawn.py`

## Purpose
Developer/test utility to spawn an aurweb ASGI server and nginx reverse proxy together, with lifecycle management for child processes.

## Important Symbols / Config
- Global runtime state: `children`, `temporary_dir`, `verbosity`, `asgi_backend`, `workers`.
- `FASTAPI_NGINX_PORT` from env (`default 8002`).
- `generate_nginx_config()`: writes temporary nginx config proxying to FastAPI bind address.
- `start()`: spawns selected backend (`hypercorn`, `uvicorn`, or `gunicorn`) and nginx.
- `stop()`: terminates/waits children and raises `ProcessExceptions` aggregate when needed.
- Helpers: `spawn_child`, `_kill_children`, `_wait_for_children`.
- CLI options:
- `-v/--verbose`
- `-b/--backend`
- `-w/--workers` (gunicorn worker count).

## Dependencies
- stdlib process/tempfile/atexit modules.
- Internal `aurweb.config`, `aurweb.schema`.
- External executables required at runtime: `python -m <backend>`, `nginx`.

## Integration Role
Operational convenience layer for local integration testing and manual QA, especially for frontend behavior behind nginx proxy headers.

## Risks
- Uses global mutable process state; not suitable for multiple concurrent server instances in same process.
- External binary availability/config issues surface at runtime.
- Typo in user-facing string ("Spawing") is harmless but signals low-polish path.

## Study Notes
Useful for reproducing full-stack behavior including proxy headers and static file serving.
