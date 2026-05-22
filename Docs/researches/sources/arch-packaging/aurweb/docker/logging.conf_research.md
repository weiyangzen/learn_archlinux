# Research: sources/arch-packaging/aurweb/docker/logging.conf

## Purpose
Defines Python logging configuration for console output with DEBUG verbosity.

## Important Symbols / Config
- Logger keys: `root`, `sampleLogger`.
- Handler: `consoleHandler` (`StreamHandler`, `sys.stdout`).
- Formatter: `sampleFormatter` format string `%(asctime)s - %(name)s - %(levelname)s - %(message)s`.
- Both root and sample logger levels set to `DEBUG`.

## Dependencies
- Consumed by Python logging config loader (e.g., `logging.config.fileConfig`).
- Assumes `sys` is available for handler args expression.

## Integration Role
Supports containerized debugging/observability by routing logs to standard output.

## Risks
- Global DEBUG level can be noisy and may expose sensitive details in logs.
- Placeholder logger name `sampleLogger` may not map to real module logger taxonomy.

## Study Notes
- INI-style config is conventional and easily replaceable per environment.
