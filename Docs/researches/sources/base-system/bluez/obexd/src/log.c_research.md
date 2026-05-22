# Research: sources/base-system/bluez/obexd/src/log.c

## Purpose
Implements logging and debug-selector initialization for `obexd` using syslog and linker-section based debug descriptors.

## Important symbols/config
- `info()`, `error()`, `obex_debug()` map to `vsyslog` levels INFO/ERR/DEBUG.
- `__start___debug` / `__stop___debug`: linker section boundaries for `DBG` sites.
- `__obex_log_init(debug, detach)`: parses debug patterns (`g_strsplit_set`) and enables matching descriptors.
- `__obex_log_enable_debug()`: enables all debug descriptors (used by SIGUSR2 path).
- `openlog("obexd", LOG_NDELAY|LOG_PID[|LOG_PERROR], LOG_DAEMON)`.

## Dependencies
- GLib string/pattern APIs.
- syslog facility.
- `log.h` debug descriptor contract.

## Integration role
Central observability backend used across daemon modules; startup/shutdown called from `main.c`.

## Risks
- Pattern matching against file/name is runtime-config driven; broad patterns may produce noisy logs.
- Descriptor name backfill logic relies on adjacent section ordering assumptions.

## Study notes
- Debug selection combines wildcard patterns over source file and optional descriptor name.
