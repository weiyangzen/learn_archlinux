# Research: sources/arch-packaging/archinstall/archinstall/lib/menu/abstract_menu.py

## Purpose
Defines the core async menu framework used by archinstall TUI flows. `AbstractMenu` provides config synchronization, result handling, and special action semantics; `AbstractSubMenu` adds a translated back item for nested navigation.

## Important Symbols / Config
- `CONFIG_KEY = '__config__'`: namespace prefix for special actions.
- `SpecialMenuKey(Enum)`:
  - `SAVE`, `INSTALL`, `ABORT` keys (`__config___*`).
  - `matches(key)` helper for identifying special keys.
- `AbstractMenu[ValueT](InstanceRunnable[ValueT])`:
  - Constructor args: `item_group`, `config`, `title`, `auto_cursor`, `allow_reset`, `reset_warning`.
  - Sync methods:
    - `_sync_from_config()`: copies config attrs to menu items.
    - `sync_all_to_config()`: writes item values back to config attrs.
    - `_sync(item)`: per-item bidirectional sync fallback.
  - Control methods:
    - `set_enabled(key, enabled)`: toggles item enablement; supports broad `CONFIG_KEY` matching for special keys.
    - `disable_all()`.
    - `is_config_valid()` default `True`, intended override for validation gates.
  - Execution:
    - `run()` delegates to `show()`.
    - `show()` loops on `Selection` results, executes `item.action`, handles special install/abort/reset branches, then returns updated config.
  - Context manager hooks:
    - `__enter__` marks context mode.
    - `__exit__` logs exception and prints issue-report prompt; on success syncs config.
- `AbstractSubMenu[ValueT](AbstractMenu[ValueT])`:
  - Adds `MenuItem('← ' + tr('Back'))` before parent init.

## Dependencies
- Logging/translation: `archinstall.lib.log.error`, `archinstall.lib.translationhandler.tr`.
- Menu runtime helpers: `Selection` from `archinstall.lib.menu.helpers`.
- TUI model/result objects:
  - `InstanceRunnable`
  - `MenuItem`, `MenuItemGroup`
  - `ResultType`
- Python: `Enum`, typing (`Self`, `override`), traceback types.

## Integration Role
This is the base contract for all higher-level configuration menus. It bridges `MenuItemGroup` UI state and mutable config objects, enforces control-flow conventions (`INSTALL`, `ABORT`, reset), and standardizes async execution in TUI workflows.

## Risks
- Reflection coupling: `getattr/setattr(self._config, item.key)` assumes key names match config attributes; typos break at runtime.
- Uses private collection `_menu_item_group._menu_items` for sync loops, increasing fragility if `MenuItemGroup` internals change.
- `__exit__` prints directly and mixes exception policy with UI concerns; may complicate noninteractive usage/testing.
- `reset_warning` constructor arg is currently unused in this module.

## Study Notes
- The action model supports both passive selection (no `action`) and dynamic mutation (`item.action`).
- `auto_cursor` is stored but not consumed in this file, implying downstream consumption or legacy residue.
- Install path validation hook (`is_config_valid`) is the intended extension point for menu-specific gating.
