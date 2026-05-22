# Research: `sources/arch-packaging/archinstall/archinstall/lib/locale/__init__.py`

## Purpose
This module is a package-level export surface for locale-related helpers. It centralizes selected utility functions from `archinstall.lib.locale.utils` so callers can import from `archinstall.lib.locale` without referencing `utils.py` directly.

## Important Symbols / Configuration
- Re-exported names (imported from `utils.py`):
  - `list_keyboard_languages`
  - `list_locales`
  - `list_timezones`
  - `list_x11_keyboard_languages`
  - `set_kb_layout`
  - `verify_keyboard_layout`
  - `verify_x11_keyboard_layout`
- `__all__` explicitly defines the public API list above.

## Dependencies
- Internal dependency: `archinstall.lib.locale.utils`
- No direct external/system calls in this file; it delegates behavior to imported utilities.

## Integration Role
- Acts as a stable import facade for locale functionality.
- Supports cleaner import patterns across the project (e.g., `from archinstall.lib.locale import list_locales`).
- Helps preserve compatibility if internals move, as long as this export layer stays consistent.

## Risks
- API drift risk: if functions are renamed/removed in `utils.py` and `__init__.py` is not updated, imports break at module load time.
- Limited surface: this file does not re-export every locale utility (e.g., `get_kb_layout`, `list_console_fonts`), which may lead to inconsistent import styles across the codebase.

## Study Notes
- This file is intentionally minimal and declarative.
- `__all__` is the authoritative public contract for this package entrypoint.
