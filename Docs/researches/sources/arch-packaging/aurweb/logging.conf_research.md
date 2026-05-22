# Research: sources/arch-packaging/aurweb/logging.conf

## Purpose
Default logging configuration for development/general runtime with INFO-level service logs and debug-capable handlers.

## Important symbols/config
- Loggers configured: `root`, `aurweb`, `uvicorn`, `hypercorn`, `alembic`.
- `aurweb` propagates, while server/alembic loggers set `propagate=0`.
- Two formatters (`simple`, `detailed`) and stdout stream handlers.
- Root has no handlers in file; comment notes NullHandler added programmatically.

## Dependencies
- Python `logging.config.fileConfig` style INI parsing.
- Runtime code that injects root handler behavior.

## Integration role
Shared base observability format across local service execution paths.

## Risks
- Typo `propogate` under `[logger_root]` is nonstandard spelling and may be ignored.
- Handler/propagation choices can duplicate or suppress logs depending on application bootstrap.

## Study notes
Compare with `logging.prod.conf` and `logging.test.conf` to understand environment-specific verbosity policy.
