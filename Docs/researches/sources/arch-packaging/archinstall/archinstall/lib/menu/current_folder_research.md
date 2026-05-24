# Folder Research: sources/arch-packaging/archinstall/archinstall/lib/menu

This folder-level research note was generated from completed per-file research artifacts.

## Coverage

- Direct files: 6
- Recursive files: 6
- Direct child folders: 0

## Direct Child Folders

- None

## Direct File Signals

### `sources/arch-packaging/archinstall/archinstall/lib/menu/__init__.py`

- Status: `OK`
- Package export surface for the `archinstall.lib.menu` module. It centralizes commonly used menu primitives so callers can import from `archinstall.lib.menu` instead of deep module paths.
- - `AbstractMenu`, `AbstractSubMenu` imported from `abstract_menu.py`.

### `sources/arch-packaging/archinstall/archinstall/lib/menu/abstract_menu.py`

- Status: `OK`
- Defines the core async menu framework used by archinstall TUI flows. `AbstractMenu` provides config synchronization, result handling, and special action semantics; `AbstractSubMenu` adds a translated back item for nes...
- - `CONFIG_KEY = '__config__'`: namespace prefix for special actions.

### `sources/arch-packaging/archinstall/archinstall/lib/menu/helpers.py`

- Status: `OK`
- Provides high-level wrapper classes around TUI screens to standardize interaction patterns (selection, confirmation, input, notifications, loading, table selection) and reset-confirmation behavior.
- - `Selection[ValueT]`:

### `sources/arch-packaging/archinstall/archinstall/lib/menu/list_manager.py`

- Status: `OK`
- Defines an abstract, reusable controller for managing editable lists in TUI: show entries plus global actions, run entry-specific sub-actions, and return updated list or cancellation.
- - `ListManager[ValueT]` constructor:

### `sources/arch-packaging/archinstall/archinstall/lib/menu/menu_helper.py`

- Status: `OK`
- Transforms structured list data into a `MenuItemGroup` suitable for TUI display, including optional extra action rows separated from table data.
- - `MenuHelper[ValueT]`:

### `sources/arch-packaging/archinstall/archinstall/lib/menu/util.py`

- Status: `OK`
- Utility functions for common interactive prompts in menu flows: password collection/confirmation, directory path prompting, abort confirmation, and delayed irreversible-action warning.
- - `get_password(...) -> Password | None`:


## Integration Notes

- Folder role is inferred from source-tree position, child folders, and direct per-file research notes.
- Use child folder reports for deeper subsystem detail when this folder has many descendants.
- Risk and test signals are inherited from direct file research notes and should be checked at file level for exact evidence.
