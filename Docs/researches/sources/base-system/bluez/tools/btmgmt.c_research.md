# Research: sources/base-system/bluez/tools/btmgmt.c

## Purpose
CLI shell entrypoint that wires BlueZ management submenu into shared shell framework.

## Important Symbols and Config
- Option support: `--index` passed through `bt_shell_opt`.
- Lifecycle: `mgmt_add_submenu()` -> shell run -> `mgmt_remove_submenu()`.
- Non-interactive help route: `bt_shell_handle_non_interactive_help()`.

## Dependencies
- Shared shell layer (`src/shared/shell.h`) and mgmt client submenu (`client/mgmt.h`).

## Integration Role
- Front door for interactive/non-interactive mgmt command workflows in BlueZ.

## Risks
- Thin wrapper; functionality depends entirely on external `client/mgmt` command handlers.

## Study Notes
- If index is provided, `mgmt_set_index(index_option)` scopes adapter operations.
