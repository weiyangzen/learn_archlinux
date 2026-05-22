# Research: `sources/arch-packaging/aurweb/docker/scripts/run-fastapi.sh`

## Purpose
Entrypoint to run aurweb’s ASGI app with selectable backend (`uvicorn`, `gunicorn`, or `hypercorn`), while applying DB migrations before server start.

## Important symbols and config
- Worker defaulting:
  - `if [ -z ${FASTAPI_WORKERS+x} ]; then FASTAPI_WORKERS=2; fi`
- `export FASTAPI_BACKEND="$1"` and startup echo lines for observability.
- `alembic upgrade head`: mandatory migration step executed on each launch.
- Backend branches:
  - `uvicorn`: `--reload`, bind `0.0.0.0:8000`, log config `/docker/logging.conf`.
  - `gunicorn`: `-w $FASTAPI_WORKERS`, worker class `uvicorn.workers.UvicornWorker`, proxy options.
  - `hypercorn`: `--reload`, bind `0.0.0.0:8000`.
- Fallback error path for unsupported backend values.

## Dependencies
- External commands: `alembic`, `uvicorn`, `gunicorn`, `hypercorn`.
- Python module target: `aurweb.asgi:app`.
- Logging config file: `/docker/logging.conf`.
- Database connectivity for migration at startup.

## Integration role
- Primary API/web app launcher in Dockerized environment.
- Aligns with reverse proxy/frontend services (nginx) and DB lifecycle by enforcing schema migration first.
- Supports both dev (`--reload`) and production-style (`gunicorn` workers) modes through simple argument switch.

## Risks
- Migration failure blocks service start entirely (desired for correctness, but operationally sensitive).
- `--reload` in uvicorn/hypercorn can be inefficient or unsafe outside development.
- `$1` empty defaults to uvicorn path; implicit behavior may surprise operators expecting strict argument requirement.
- No strict shell mode; some unset/command issues may be less visible.

## Study notes
- Script centralizes ASGI backend experimentation while keeping identical app import target.
- Proxy-related flags indicate intended deployment behind forwarding proxies/load balancers.
