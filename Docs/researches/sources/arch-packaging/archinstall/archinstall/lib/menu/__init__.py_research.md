# Research: sources/arch-packaging/archinstall/archinstall/lib/menu/__init__.py

## Purpose
Package export surface for the `archinstall.lib.menu` module. It centralizes commonly used menu primitives so callers can import from `archinstall.lib.menu` instead of deep module paths.

## Important Symbols / Config
- `AbstractMenu`, `AbstractSubMenu` imported from `abstract_menu.py`.
- `ListManager` imported from `list_manager.py`.
- `__all__` explicitly restricts public re-exports to those three names.

## Dependencies
- Internal imports only:
  - `archinstall.lib.menu.abstract_menu`
  - `archinstall.lib.menu.list_manager`

## Integration Role
Acts as the menu package boundary API. Downstream code that does wildcard or package-level imports depends on this file to expose intended classes and hide helper internals.

## Risks
- Export drift risk: if new menu primitives are added but not included in `__all__`, package-level consumers may not see them.
- Tight naming contract: renaming exported classes requires synchronized updates for downstream imports.

## Study Notes
- Minimal file, no runtime logic.
- `__all__` usage indicates deliberate API curation for this subpackage.
