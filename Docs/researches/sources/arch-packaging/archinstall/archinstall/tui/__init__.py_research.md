# Research: sources/arch-packaging/archinstall/archinstall/tui/__init__.py

## Purpose
Package marker for the `archinstall.tui` module namespace. This file is intentionally empty and contributes import structure only.

## Important symbols/config
- No symbols, constants, imports, or executable code.
- File size is 0 bytes.

## Dependencies
- None at code level (no imports).

## Integration role
- Allows Python to treat `archinstall/tui` as an explicit package.
- Supports relative/import-based access to sibling modules such as `components`, `menu_item`, `result`, and `rich`.

## Risks
- Functional risk is minimal.
- If deleted in environments that still depend on classic package markers, module resolution may break.

## Study notes
- This file is structural, not behavioral.
- All TUI behavior in this directory lives in sibling modules.
