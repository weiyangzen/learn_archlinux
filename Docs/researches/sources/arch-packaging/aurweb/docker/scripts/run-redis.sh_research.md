# Research: `sources/arch-packaging/aurweb/docker/scripts/run-redis.sh`

## Purpose
Starts the Redis-compatible Valkey server as container foreground process using a fixed config file.

## Important symbols and config
- `exec /usr/bin/redis-server /etc/valkey/valkey.conf`
- Uses `redis-server` binary path with Valkey config, reflecting Redis protocol compatibility.

## Dependencies
- External command: `/usr/bin/redis-server`.
- Config file: `/etc/valkey/valkey.conf`.

## Integration role
- Provides caching/queue/state backend service for aurweb components expecting Redis-compatible interface.
- Separate runner keeps data-plane process decoupled from API and web entrypoints.

## Risks
- No preflight validation of config presence/syntax.
- Hardcoded paths reduce portability across non-Arch layouts.

## Study notes
- Extremely thin entrypoint; operational behavior is fully delegated to Valkey configuration.
