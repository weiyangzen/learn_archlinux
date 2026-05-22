# Research: sources/base-system/bluez/obexd/src/genbuiltin

## Purpose
Shell helper that generates C declarations/array entries for built-in OBEX plugins from positional arguments.

## Important symbols/config
- Emits `extern const struct obex_plugin_desc __obex_builtin_<name>;` per plugin argument.
- Emits static array `__obex_builtin[]` ending in `NULL`.
- Intended as build-time code generator, not runtime logic.

## Dependencies
- POSIX shell runtime.
- Build system stage that invokes script and consumes generated C text.

## Integration role
Feeds `plugin.c` (`#include "builtin.h"`) with deterministic list of compiled-in plugin descriptors.

## Risks
- Trusts raw `$*` plugin tokens; malformed names can generate invalid C.
- No deduplication; repeated plugin args produce duplicate entries.

## Study notes
- Minimal script by design; reliability mostly depends on build-system input hygiene.
