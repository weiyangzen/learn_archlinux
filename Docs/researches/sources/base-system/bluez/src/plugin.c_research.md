# Research: `sources/base-system/bluez/src/plugin.c`

## Purpose
Implements plugin loading/unloading for bluetoothd, supporting builtin plugins (primary path) and optional external shared-object plugins.

## Important Symbols and Flow
- Runtime list: `GSList *plugins` storing `struct bluetooth_plugin { handle, desc }`.
- Loading:
  - Builtins: `plugin_init()` iterates generated `__bluetooth_builtin[]`, filters via CLI patterns, sorts by priority, initializes.
  - Externals (if enabled): scans `PLUGINDIR`, `dlopen` + `dlsym(bluetooth_plugin_desc)`, validates `desc->version == VERSION`, then initializes.
- Filter logic: `enable_plugin(name, cli_enable, cli_disable)`.
- Init helper: `init_plugin()` treats `-ENOSYS`/`-ENOTSUP` as unsupported platform message.
- Cleanup: `plugin_cleanup()` runs optional `desc->exit()`, closes `dlopen` handles, frees list.

## Dependencies
- GLib list/string/file APIs.
- `dlopen`/`dlsym` for external plugin mode.
- Generated `src/builtin.h` from `genbuiltin`.

## Integration Role
Primary extensibility mechanism for daemon features and profiles; invoked from `main.c` after D-Bus setup.

## Risks
- External plugins are explicitly marked unsupported; ABI/version drift can break runtime.
- No plugin sandboxing; init/exit code runs in daemon process.
- Initialization order depends on declared priority and could create hidden coupling.

## Study Notes
Read alongside `plugin.h` macro contract and build-generated builtin list.
