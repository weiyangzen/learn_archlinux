# Research: sources/base-system/bluez/obexd/src/plugin.h

## Purpose
Defines plugin descriptor ABI and macro for declaring built-in or external plugin descriptors.

## Important symbols/config
- `struct obex_plugin_desc { name, init, exit }`.
- `OBEX_PLUGIN_DEFINE(...)` macro behavior:
- Built-in mode defines `__obex_builtin_<name>` symbol.
- External mode exports `obex_plugin_desc` with default visibility (when `EXTERNAL_PLUGINS` enabled).

## Dependencies
- Compile-time flags: `OBEX_PLUGIN_BUILTIN`, `EXTERNAL_PLUGINS`.
- Plugin loader expectations in `plugin.c`.

## Integration role
Standardizes how plugins expose entry points for registration during `plugin_init()`.

## Risks
- Build-flag mismatch triggers compile error (`#error` guard).

## Study notes
- Macro hides symbol naming conventions required by both generated builtin list and `dlsym` lookup.
