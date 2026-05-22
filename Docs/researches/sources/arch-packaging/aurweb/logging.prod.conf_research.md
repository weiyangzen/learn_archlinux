# Research: sources/arch-packaging/aurweb/logging.prod.conf

## Purpose
Production-leaning logging profile with quieter third-party server/migration logs.

## Important symbols/config
- Keeps `aurweb` at INFO.
- Lowers `uvicorn`, `hypercorn`, `alembic` logger levels to WARN.
- `simpleHandler` level set to INFO (less noisy than generic DEBUG-capable default).

## Dependencies
- Same Python logging INI mechanism as other logging config files.

## Integration role
Reduces operational noise while preserving application-level informative logs.

## Risks
- WARN level on infra loggers may hide useful troubleshooting details during incidents.
- Same `propogate` typo in root section should be validated in runtime behavior.

## Study notes
Useful baseline for production; incident response may require temporary switch to more verbose profile.
