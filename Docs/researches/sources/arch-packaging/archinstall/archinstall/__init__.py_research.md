# Research: sources/arch-packaging/archinstall/archinstall/__init__.py

## Purpose
Defines the package-level public export for `archinstall` by re-exporting a plugin object.

## Important symbols/config
- `plugin` (imported from `archinstall.lib.plugins`): exposed as public API.
- `__all__ = ['plugin']`: explicit export contract for wildcard imports.

## Dependencies
- Internal dependency: `archinstall.lib.plugins`.

## Integration role
Acts as a minimal package entry surface so external callers can access `archinstall.plugin` without importing deeper internal modules directly.

## Risks
- Tight coupling to `archinstall.lib.plugins` import path; refactors there will break top-level import behavior.
- Very small file, but import-time failures here can block any package import.

## Study notes
- This file is intentionally thin and API-oriented.
- `__all__` indicates maintainers want to keep package namespace narrow and explicit.
