# Research: sources/base-system/bluez/obexd/src/main.c

## Purpose
Daemon entrypoint: parses CLI options, initializes logging/DBus/plugins/server/client manager, and drives GLib main loop.

## Important symbols/config
- Signal handling via `signalfd` for `SIGINT`, `SIGTERM`, `SIGUSR2`.
- CLI options include debug/plugin filters, root path/setup script, symlink policy, capability file, auto-accept, system-bus mode.
- Option accessors exposed: `obex_option_auto_accept`, `obex_option_root_folder`, `obex_option_symlinks`, `obex_option_capability`.
- DBus helpers: `obex_get_dbus_connection`, `obex_setup_dbus_connection`.
- Startup order: `manager_init` -> `plugin_init` -> `obex_server_init` -> root setup -> `client_manager_init`.

## Dependencies
- GLib main loop and option parser.
- DBus (`gdbus` + raw dbus).
- Internal subsystems: manager, server, plugin loader, client manager, logging.

## Integration role
Coordinates lifecycle of all obexd subsystems and process-level policies (foreground/background logging, session/system bus selection).

## Risks
- Multiple `exit(EXIT_FAILURE)` paths after partial init can bypass some cleanup.
- `root-setup` external script execution is trusted and synchronous.
- Relative `--root` path rebasing to `$HOME` depends on environment presence.

## Study notes
- `SIGUSR2` is runtime debug escalation hook (`__obex_log_enable_debug`).
