# Group Research Trace: `group-000024-fde3a88b2507`

## Scope
This group covers three locale-related source files in Archinstall’s locale subsystem:
- Package export surface (`__init__.py`)
- Interactive locale TUI submenu (`locale_menu.py`)
- System-facing locale/keymap/timezone utilities (`utils.py`)

## Group Summary
- The files form a layered locale stack:
  - `utils.py` provides command/filesystem backed discovery and keymap mutation logic.
  - `locale_menu.py` provides async TUI selectors and menu orchestration over those utilities.
  - `__init__.py` defines the package-level public API by re-exporting selected utility functions.
- Main integration pattern: UI selections resolve to configuration values and, for keyboard layout, may trigger immediate runtime side effects through `set_kb_layout()`.
- Main risk concentration is in system-output parsing and environment coupling (`localectl`, `timedatectl`, Arch-specific data files).

## Per-File Research Docs Written
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/locale/__init__.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/locale/locale_menu.py_research.md`
- `Docs/researches/sources/arch-packaging/archinstall/archinstall/lib/locale/utils.py_research.md`
