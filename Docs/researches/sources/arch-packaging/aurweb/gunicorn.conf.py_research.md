# Research: sources/arch-packaging/aurweb/gunicorn.conf.py

## Purpose
Provides Gunicorn lifecycle hook required for Prometheus multiprocess metric cleanup.

## Important symbols/config
- Defines `child_exit(server, worker)` calling `multiprocess.mark_process_dead(worker.pid)`.
- Annotated `# pragma: no cover`, indicating intentional test coverage exclusion.

## Dependencies
- `prometheus_client.multiprocess` package behavior.
- Gunicorn hook mechanism expects function signature.

## Integration role
Prevents stale metrics files when workers exit/restart in multiprocess deployment mode.

## Risks
- Missing or broken hook leads to metric cardinality/staleness issues.

## Study notes
Small file but operationally important for reliable monitoring in Gunicorn backend mode.
