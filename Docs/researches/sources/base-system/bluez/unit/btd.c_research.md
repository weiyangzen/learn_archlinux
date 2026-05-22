# Research: `sources/base-system/bluez/unit/btd.c`

## Purpose
Test-only stub replacement for daemon `main.c` dependencies so unit targets can link without full daemon runtime.

## Important symbols and configuration
- Defines global `struct btd_opts btd_opts`.
- Stub functions:
  - `btd_get_main_conf()` returns `NULL`
  - `btd_kernel_experimental_enabled()` returns `false`
  - `btd_exit()` no-op

## Dependencies
- Includes `../src/btd.h` and GLib types.

## Integration role
Provides minimal symbols required by unit tests under `sources/base-system/bluez/unit/` to isolate protocol components from production daemon initialization.

## Risks and edge cases
- Any test relying on real config/kernel experimental behavior will get hardcoded defaults.
- Silent no-op `btd_exit` may hide shutdown-order issues in tests.

## Study notes
- Keep this file lean; adding behavior here can unintentionally alter many unit tests’ assumptions.
