# Research: `sources/arch-packaging/aurweb/examples/aurweb.service`

## Purpose
Example `systemd` unit for running aurweb as an ASGI service with Gunicorn + Uvicorn workers.

## Important symbols/config
- `[Unit] Description=aurweb asgi server`
- Section header is `[Description]` (nonstandard for systemd service config; expected `[Service]`).
- `User=aur`
- `WorkingDirectory=/srv/http/aurweb`
- `ExecStart=/usr/bin/poetry run gunicorn ... aurweb.asgi:app`
- Gunicorn options:
  - `--log-config /srv/http/aurweb/logging.conf`
  - `--bind '0.0.0.0:8000'`
  - `--forwarded-allow-ips '*'`
  - `--workers 4`
  - `-k uvicorn.workers.UvicornWorker`
- `[Install] WantedBy=multi-user.target`

## Dependencies
- `systemd`
- `poetry`
- `gunicorn`
- `uvicorn`
- aurweb ASGI app import path `aurweb.asgi:app`
- logging config file and working directory at `/srv/http/aurweb`

## Integration role
Defines service-manager startup for production-like hosting of aurweb HTTP/API endpoints.

## Risks
- `[Description]` likely prevents service directives from being applied; unit may fail or ignore core runtime settings.
- `--forwarded-allow-ips '*'` trusts proxy headers from any source, unsafe unless network perimeter is strict.
- Fixed worker count and bind address may not match host capacity or exposure requirements.

## Study notes
Treat this as an example template requiring hardening and correction before deployment, especially service section naming and proxy trust policy.
