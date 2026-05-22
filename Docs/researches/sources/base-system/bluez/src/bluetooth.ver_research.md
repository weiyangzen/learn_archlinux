# Research: sources/base-system/bluez/src/bluetooth.ver

## Purpose
Linker version script controlling exported symbols from BlueZ shared objects/binaries.

## Important symbols/config
- Global exports patterns: `btd_*`, `g_dbus_*`, logging funcs (`info/error/debug`), address helpers (`baswap`, `ba2str`), sanitizer symbols (`__asan*`, etc.).
- `local: *;` hides all other symbols.

## Dependencies
- Consumed by linker during build.

## Integration role
- Enforces ABI visibility boundaries and avoids symbol leakage.

## Risks
- Overly broad wildcard exports (`btd_*`) can unintentionally freeze internal APIs.
- Missing required exports can break runtime linking for plugins/tools.

## Study notes
- Review against actual consumers of exported symbols before tightening or broadening patterns.
