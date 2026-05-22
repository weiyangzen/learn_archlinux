# Research: `sources/base-system/bluez/client/mgmt.h`

## Purpose
`mgmt.h` is the minimal public header exposing the management submenu lifecycle and index selection APIs to other client compilation units (primarily `main.c`).

## Important Symbols
- `void mgmt_add_submenu(void);`
- `void mgmt_remove_submenu(void);`
- `void mgmt_set_index(const char *arg);`

## Dependencies
- No includes or type dependencies in this header; it relies on consumers including needed standard/system headers independently.

## Integration Role
- `main.c` calls `mgmt_add_submenu()` during startup and `mgmt_remove_submenu()` during shutdown.
- `mgmt_set_index()` is used by management command flows to switch target controller context (e.g., `hciX`, `none/any/all`).

## Risks And Observations
- Interface is intentionally tiny; any behavioral contract changes happen in `mgmt.c` and are not visible from this header.
- No documentation comments in header; downstream maintainers must inspect `mgmt.c` for semantics (especially accepted `arg` forms for `mgmt_set_index`).

## Study Notes
- Treat this header as ABI surface for client module wiring.
- Semantics of index parsing and prompt updates are implemented in `mgmt_set_index()` inside `mgmt.c`.
