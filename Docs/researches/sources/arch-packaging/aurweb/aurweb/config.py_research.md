# Research: `sources/arch-packaging/aurweb/aurweb/config.py`

## Purpose
Global configuration loader/accessor for aurweb, supporting defaults merge, runtime mutation, and persistent save.

## Important Symbols / Config
- Lazy singleton parser `_parser` built by `_get_parser()`.
- Sources:
- `AUR_CONFIG` (default `/etc/aurweb/config`)
- `AUR_CONFIG_DEFAULTS` (default `<config>.defaults`)
- Accessors: `get`, `getint`, `getboolean`, `get_with_fallback`, `get_section`.
- Mutators: `set_option`, `unset_option`, `save`.
- `rehash()`: reset and reload parser.
- `_get_project_meta()` reads `pyproject.toml` via `tomlkit`.
- `AURWEB_VERSION` constant sourced from `[tool.poetry].version`.

## Dependencies
- `configparser`, `os`, `tomlkit`.

## Integration Role
Cross-cutting infrastructure used by nearly every module (DB, logging, templates, ASGI startup, metrics, rate limiting). Acts as runtime control plane for behavior toggles and deployment-specific values.

## Risks
- Global mutable parser means test ordering/shared process state can leak config changes.
- `save()` writes live config path directly; accidental writes can alter deployment config.
- Import-time `AURWEB_VERSION` read requires valid `aurwebdir` and `pyproject.toml`.

## Study Notes
Map all consumed sections/options to ensure config completeness checks exist for required keys (especially secrets and endpoints).
