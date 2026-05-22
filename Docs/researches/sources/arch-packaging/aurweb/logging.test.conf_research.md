# Research: sources/arch-packaging/aurweb/logging.test.conf

## Purpose
Testing-focused logging profile with increased aurweb verbosity to support assertions and debugging.

## Important symbols/config
- `aurweb` logger level set to DEBUG with explicit comment explaining test expectation.
- Server/alembic logs remain INFO.
- Test formatters are shorter and assertion-friendly (`%(name)s: %(message)s` and line-focused detailed formatter).

## Dependencies
- Used when `LOG_CONFIG=logging.test.conf` in tests/CI/compose test services.

## Integration role
Supports deterministic visibility during pytest/sharness runs and CI diagnostics.

## Risks
- Higher verbosity can produce large logs in extensive test runs.
- Root `propogate` typo appears here as well.

## Study notes
Matches CI/test job defaults in `.gitlab-ci.yml` and compose test services.
