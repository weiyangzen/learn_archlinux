# Research: sources/arch-packaging/aurweb/docker/fastapi-entrypoint.sh

## Purpose
Configures the FastAPI service container with DB settings, Redis cache backend, clone URI prefixes, optional commit metadata, and Prometheus multiprocess directory setup.

## Important Symbols / Config
- DB pre-setup call: `NO_INITDB=1 /docker/mariadb-init-entrypoint.sh`.
- Options set via `aurweb-config`:
  - `options.cache='redis'`
  - `options.redis_address='redis://redis'`
  - `options.aur_location="$AURWEB_FASTAPI_PREFIX"`
  - Anonymous/private clone URIs using `AURWEB_FASTAPI_PREFIX` and `AURWEB_SSHD_PREFIX`.
- Optional devel metadata: if `COMMIT_HASH` set, writes `devel.commit_hash`.
- Metrics dir reset: `rm -rf $PROMETHEUS_MULTIPROC_DIR && mkdir -p ...`.

## Dependencies
- Environment vars: `AURWEB_FASTAPI_PREFIX`, `AURWEB_SSHD_PREFIX`, `PROMETHEUS_MULTIPROC_DIR`, optional `COMMIT_HASH`.
- Redis service reachable by hostname `redis`.

## Integration Role
Aligns API runtime config with container network topology and observability requirements.

## Risks
- Recursive delete of metrics directory is destructive if var points to wrong path.
- Assumes Redis is intentionally unauthenticated and reachable on default URL.
- Missing env vars can produce bad clone links or startup misconfiguration.

## Study Notes
- Script isolates configuration concerns; it does not launch migrations/initdb itself.
