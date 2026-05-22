# Research: `sources/arch-packaging/archinstall/archinstall/lib/general/__init__.py`

## Purpose
This package initializer re-exports selected menu helper functions from sibling modules so callers can import from `archinstall.lib.general` without knowing internal file boundaries.

## Important Symbols / Config
- Imported from `general_menu`:
  - `select_archinstall_language`
  - `select_hostname`
  - `select_ntp`
  - `select_timezone`
- Imported from `system_menu`:
  - `select_driver`
  - `select_kernel`
  - `select_swap`
- `__all__`: explicit public API list for wildcard import and module interface control.

## Dependencies
- Internal only: depends on
  - `archinstall.lib.general.general_menu`
  - `archinstall.lib.general.system_menu`
- No runtime logic beyond imports and symbol curation.

## Integration Role
Acts as the stable facade for “general” installer prompts. Other components can depend on this module path and stay decoupled from menu file split decisions.

## Risks
- API drift risk: if upstream function names/signatures change in source modules, this facade can silently become stale until import-time failures.
- Export scope is manual: new helper functions are not automatically surfaced unless `__all__` and imports are updated.

## Study Notes
- File is intentionally minimal and interface-focused.
- Good reference point to identify currently supported high-level general/system selection entry points.
