# Folder Research: sources/arch-packaging/archinstall/archinstall/tui

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 5
- Recursive files: 5
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/tui/__init__.py`

- Status: `OK`
- Package marker for the `archinstall.tui` module namespace. This file is intentionally empty and contributes import structure only.
- - No symbols, constants, imports, or executable code.

### `sources/arch-packaging/archinstall/archinstall/tui/components.py`

- Status: `OK`
- Implements the Textual-based interactive terminal UI framework used by archinstall flows. It defines reusable screens (single-select, multi-select, confirmation, input, table selection, loading), app lifecycle wiring,...
- - `_translate_bindings(source, target)`: Rewrites binding descriptions through `tr(...)` to support runtime language changes without double translation.

### `sources/arch-packaging/archinstall/archinstall/tui/menu_item.py`

- Status: `OK`
- Defines the core menu data model (`MenuItem`) and collection/navigation manager (`MenuItemGroup`) used by TUI screen components.
- - `MenuItem` dataclass fields:

### `sources/arch-packaging/archinstall/archinstall/tui/result.py`

- Status: `OK`
- Provides a typed result envelope for TUI interactions, encoding user intent (`Selection`, `Skip`, `Reset`) plus either raw data or selected `MenuItem` objects.
- - `ResultType` enum: `Selection`, `Skip`, `Reset`.

### `sources/arch-packaging/archinstall/archinstall/tui/rich.py`

- Status: `OK`
- Adds a small helper wrapper around `rich.table.Table` for generating plain string output from a configured table style.
- - `BaseRichTable(RichTable)`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
