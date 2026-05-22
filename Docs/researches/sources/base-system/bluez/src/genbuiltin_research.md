# Research: `sources/base-system/bluez/src/genbuiltin`

## Purpose
Build helper script that emits C declarations and a static array for builtin plugin descriptors.

## Important Symbols/Output
- Emits `extern const struct bluetooth_plugin_desc __bluetooth_builtin_<name>;` for each argument.
- Emits array:
  - `static const struct bluetooth_plugin_desc *__bluetooth_builtin[] = { ... , NULL };`

## Dependencies
- POSIX shell.
- Consumed by build system generating `src/builtin.h` included by `plugin.c`.

## Integration Role
Connects compile-time plugin list to runtime plugin loader without manual maintenance.

## Risks
- No argument validation or escaping; malformed plugin names will generate invalid C.
- Deterministic ordering depends on argument ordering from build scripts.

## Study Notes
Tiny but critical glue for builtin plugin registration path.
