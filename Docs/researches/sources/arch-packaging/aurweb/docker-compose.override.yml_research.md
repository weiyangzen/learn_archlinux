# Research: sources/arch-packaging/aurweb/docker-compose.override.yml

## Purpose
Local development override for base compose stack, favoring bind mounts and host-visible data for rapid iteration.

## Important symbols/config
- Binds `./data` into multiple services for local artifact visibility.
- Mounts source directories (`./aurweb`, `./migrations`, `./test`, `./templates`, `./schema`) into `fastapi` for hot reload/development.
- Uses local schema mount for `mariadb` service.

## Dependencies
- Auto-applied by Docker Compose when present with `docker-compose.yml`.

## Integration role
Converts base image-driven runtime into editable live-code developer workflow.

## Risks
- Bind mounts can diverge from immutable-image behavior and hide packaging/runtime issues.
- Host filesystem permissions can cause container write failures.

## Study notes
Designed for local loop speed; not intended as production deployment configuration.
