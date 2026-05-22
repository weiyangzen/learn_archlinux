# Research: `sources/base-system/bluez/src/plugin.h`

## Purpose
Defines plugin descriptor ABI and compile-time registration macros for builtin or external BlueZ plugins.

## Important Symbols
- `enum bluetooth_plugin_priority` (`LOW`, `DEFAULT`, `HIGH`).
- `struct bluetooth_plugin_desc`:
  - name/version/priority
  - init/exit callbacks
  - debug descriptor section bounds
- `BLUETOOTH_PLUGIN_DEFINE(...)` macro:
  - Builtin mode: exports `__bluetooth_builtin_<name>`.
  - External mode: exports default-visible `bluetooth_plugin_desc` with debug range symbols.

## Dependencies
- Build-time flags: `BLUETOOTH_PLUGIN_BUILTIN`, `EXTERNAL_PLUGINS`.
- Debug descriptor symbols from logging subsystem.

## Integration Role
Standard contract plugin units compile against so `plugin.c` can discover and load them consistently.

## Risks
- ABI mismatch across versions causes plugin rejection or compile errors.
- External plugin path depends on symbol visibility and linker behavior.

## Study Notes
Macro branching encodes build-policy: builtin-first, external optional.
