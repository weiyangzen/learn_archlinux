# Research: `sources/arch-packaging/aurweb/aurweb/aur_logging.py`

## Purpose
Centralized logging bootstrap. Ensures logging config file is loaded on import and provides a thin `get_logger` wrapper.

## Important Symbols / Config
- Import-time setup:
- `aurwebdir = config.get("options", "aurwebdir")`
- `log_config = $LOG_CONFIG or "logging.conf"`
- `logging.config.fileConfig(config_path, disable_existing_loggers=False)`
- Adds `NullHandler` to root logger.
- `get_logger(name: str) -> logging.Logger`: canonical logger factory used across modules.

## Dependencies
- Python `logging` + `logging.config`.
- `aurweb.config` for `aurwebdir` lookup.

## Integration Role
Foundational infra module imported early by many files (`asgi`, `db`, `ratelimit`, etc.). Its import-time side effect ensures consistent logging behavior without each module reinitializing logging.

## Risks
- Import-time failure if config path is invalid or unreadable.
- Global config load means tests or scripts must control `LOG_CONFIG`/`AUR_CONFIG` early.

## Study Notes
Audit corresponding `logging.conf` variants to understand effective handler levels, sinks, and formatters.
