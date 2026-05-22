# Research: sources/base-system/bluez/client/telephony.c

## Purpose
BlueZ client submenu implementing telephony control over `org.bluez.Telephony1` and `org.bluez.Call1`: listing/selecting audio gateways, dialing/hangup-all, and call operations (list/show/answer/hangup).

## Important symbols and configuration
- Interface constants:
  - `BLUEZ_TELEPHONY_INTERFACE` = `org.bluez.Telephony1`
  - `BLUEZ_TELEPHONY_CALL_INTERFACE` = `org.bluez.Call1`
- Global state:
  - `default_ag`, `ags` (audio gateways), `calls`, `client`, `dbus_conn`.
- Command handlers:
  - AG: `cmd_list`, `cmd_show`, `cmd_select`, `cmd_dial`, `cmd_hangupall`.
  - Call: `cmd_list_calls`, `cmd_show_call`, `cmd_answer_call`, `cmd_hangup_call`.
- Proxy lifecycle callbacks:
  - `proxy_added/removed`, property handlers for both Telephony and Call interfaces.
- Menu descriptor:
  - `telephony_menu` with generators for completion (`ag_generator`, `call_generator`).

## Dependencies
- `gdbus/gdbus.h` and GLib `GList`.
- `src/shared/shell.h` for CLI framework and output.
- `print.h` for property/iterator formatting.

## Integration role
- Registered through `telephony_add_submenu()` and initialized lazily in `telephony_menu_pre_run()` using shared DBus connection environment.
- Works as a user-facing control layer on top of BlueZ telephony objects, complementing media/player module functionality.

## Risks and edge cases
- Async replies mostly straightforward, but several error strings are generic/copy-paste and can mislead debugging.
- Default AG assumptions: many commands fail fast when no default is set; scripts should always `select` first or pass explicit object path.
- Potential resource hygiene gap: `telephony_remove_submenu()` only unrefs client and does not explicitly clear local lists (depends on object teardown behavior).

## Study notes
- Smaller and cleaner than `player.c`; useful reference for simple D-Bus method/property command wiring in this codebase.
- Event printing pattern mirrors player module (`NEW/CHG/DEL`) with shared `print_iter` formatting.
