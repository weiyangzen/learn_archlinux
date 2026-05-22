# Research: sources/base-system/bluez/obexd/src/plugin.c

## Purpose
Loads, filters, initializes, and unloads OBEX plugins (built-in and optional external shared objects).

## Important symbols/config
- Internal `struct obex_plugin { handle, desc }` list.
- Built-in descriptors consumed from generated `builtin.h` (`__obex_builtin[]`).
- Selection filters: include `pattern` and exclude list using wildcard matching.
- External plugin path `PLUGINDIR`; runtime loading via `dlopen`/`dlsym("obex_plugin_desc")`.
- Loader flags: `RTLD_NOW | RTLD_NODELETE` (`PLUGINFLAG`) for crash-avoidance on exit in threaded libs.

## Dependencies
- GLib GSList/strings and POSIX `dl*` APIs.
- Plugin descriptor ABI from `plugin.h`.

## Integration role
Extension mechanism that brings service, transport, and MIME drivers into registries during daemon startup.

## Risks
- External plugins are explicitly “not officially supported”; ABI drift and symbol/lifecycle issues are likely.
- `RTLD_NODELETE` trades cleaner unload for memory retention.

## Study notes
- Built-in plugin loading always happens first; external loading is conditional on compile-time toggle.
