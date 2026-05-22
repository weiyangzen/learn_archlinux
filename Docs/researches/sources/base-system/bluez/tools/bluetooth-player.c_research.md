# Research: sources/base-system/bluez/tools/bluetooth-player.c

## Purpose
Small CLI shell wrapper for BlueZ player client submenu over system D-Bus.

## Important Symbols and Config
- Prompt: `"[bluetooth-player]> "`.
- Connection watchers: `connect_handler`, `disconnect_handler` attach/detach shell stdin.
- Lifecycle: `player_add_submenu()` before run, `player_remove_submenu()` after.

## Dependencies
- GLib + BlueZ gdbus helpers (`g_dbus_setup_bus`, `g_dbus_client_new`).
- Shared shell framework (`src/shared/shell.h`) and `client/player.h`.

## Integration Role
- Presents media player controls in BlueZ shell ecosystem for manual testing and interaction.

## Risks
- Assumes system bus availability and `org.bluez` ownership.
- Limited error handling around DBus setup failures.

## Study Notes
- Uses `bt_shell_set_env("DBUS_CONNECTION", ...)` to share connection context.
