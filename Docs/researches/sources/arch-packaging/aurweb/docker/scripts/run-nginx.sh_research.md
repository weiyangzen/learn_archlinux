# Research: `sources/arch-packaging/aurweb/docker/scripts/run-nginx.sh`

## Purpose
Displays local-access guidance for HTTPS endpoints and CA trust setup, then launches nginx with explicit config path.

## Important symbols and config
- Informational banner includes:
  - FastAPI endpoint: `https://localhost:8444/`
  - cgit endpoint: `https://localhost:8444/cgit/`
  - CA hint: `./data/ca.root.pem`
- `exec nginx -c /etc/nginx/nginx.conf`: runs nginx as container foreground process.

## Dependencies
- External command: `nginx`.
- Nginx config file: `/etc/nginx/nginx.conf`.
- Assumes companion CA artifacts exist under `./data` for client trust instructions.

## Integration role
- Reverse proxy/front door for backend services (FastAPI and cgit) over TLS in local/dev container workflow.
- User-facing diagnostics script to reduce setup friction for certificate trust.

## Risks
- Printed URLs and paths can diverge from actual deployment config if ports/paths change.
- No config test (`nginx -t`) before startup; syntax errors fail only at runtime.

## Study notes
- Operator UX is intentionally embedded in startup logs; this script doubles as quickstart guidance.
