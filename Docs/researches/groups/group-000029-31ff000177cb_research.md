# Group Research: group-000029-31ff000177cb

## Scope Summary
This group covers the `archinstall.lib.packages` package core for package metadata retrieval and upgrade checks:
- Structural package marker: `__init__.py`.
- Main pacman parsing + TUI selection orchestration: `packages.py`.
- Focused `archinstall` self-upgrade utility: `util.py`.

## Cross-File Integration Notes
- `util.py` depends directly on `packages.py` (`check_package_upgrade`) and adds logging/caching around a single package name (`archinstall`).
- `packages.py` is the central integration hub between pacman execution, typed package models, and TUI selection primitives.
- Empty `__init__.py` provides package namespace structure for imports.

## Per-File Research Docs
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/packages/__init__.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/packages/packages.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/packages/util.py_research.md`
