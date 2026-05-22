# Research: sources/arch-packaging/archinstall/archinstall/lib/menu/menu_helper.py

## Purpose
Transforms structured list data into a `MenuItemGroup` suitable for TUI display, including optional extra action rows separated from table data.

## Important Symbols / Config
- `MenuHelper[ValueT]`:
  - Constructor stores `data`, `additional_options`, and separator token (`''`).
  - `create_menu_group()`:
    - Builds `table_data_mapping` via `_table_to_data_mapping`.
    - Converts mapping to `MenuItem` objects.
    - Marks rows with `value is None` as `read_only=True` (table header, separator).
    - Returns `MenuItemGroup(sort_items=False)` to preserve row order.
  - `_table_to_data_mapping(data)`:
    - Uses `as_table(data)` string output.
    - First two lines become read-only header rows.
    - Remaining rows map one-to-one to original entries via `zip(rows[2:], data)`.
    - Appends separator and additional options (option text maps to itself).

## Dependencies
- `as_table` formatter from `archinstall.lib.utils.format`.
- TUI menu models: `MenuItem`, `MenuItemGroup`.

## Integration Role
Serves as a formatting adapter between arbitrary list data and interactive menu rendering, used by `ListManager` for mixed content menus (data rows + actions).

## Risks
- Mutable default argument `additional_options: list[str] = []` can share state across instances.
- Assumes `as_table` always emits at least two header rows; malformed/empty formatter output could trigger index errors.
- Row-to-entry mapping relies on alignment between rendered rows and original list order.

## Study Notes
- Read-only rows are a key UX mechanism to show non-selectable headers/separators without separate view logic.
- Empty-string separator creates a blank selectable slot that is safely made read-only.
