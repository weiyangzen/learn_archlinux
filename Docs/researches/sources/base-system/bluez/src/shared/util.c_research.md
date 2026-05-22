# util.c Research

## Purpose
Large shared utility implementation for BlueZ: memory wrappers, debug/hexdump helpers, iovec serializers/parsers, UUID and appearance string lookup tables, UTF-8 validation, and string/path helpers.

## Important Symbols and Config
- Allocation and copy: `util_malloc()` abort-on-OOM, `util_memdup()`.
- Debugging: `util_debug_va`, `util_debug`, `util_hexdump`, bitfield/LTV debugging helpers.
- LTV processing: `util_ltv_foreach()`, `util_ltv_push()`, `util_debug_ltv()`.
- Random/FS helpers: `util_getrandom()` fallback to `/dev/urandom`, `util_get_dt()` for dirent type fallback.
- UID bitmap helpers: `util_get_uid()`, `util_clear_uid()`.
- I/O vector manipulation suite: duplicate, compare, push/pull typed endian values, append/free.
- Massive static registries:
  - `uuid16_table[]` + `uuid128_table[]` for Bluetooth/GATT/service text labels.
  - `appearance_table[]` for GAP appearance decoding.
- Conversion entrypoints: `bt_uuid16_to_str`, `bt_uuid32_to_str`, `bt_uuid128_to_str`, `bt_uuidstr_to_str`, `bt_appear_to_str`.
- UTF-8 checks/sanitization: `strnlenutf8`, `strisutf8`, `argsisutf8`, `strtoutf8`.

## Dependencies
- libc/POSIX (`dirent`, `stat`, random/read/open, ctype/string).
- Bluetooth base header for address and related types.
- Macro/endian helpers from `util.h`.

## Integration Role
Foundational cross-module toolbox used by shell, profile stacks, tester harnesses, and protocol parsers.

## Risks and Edge Cases
- `util_malloc()` aborts on OOM, so callers cannot recover memory failures.
- Several iov push functions assume caller allocated enough space or pre-extended via append/realloc patterns.
- Static UUID/appearance registries require manual updates as specs evolve; stale entries degrade diagnostics.
- UTF-8 functions validate structure but do not enforce full Unicode scalar constraints beyond byte pattern rules.

## Study Notes
- Table-driven mapping functions are core to human-readable logs throughout BlueZ.
- Utility APIs mix strict and permissive behavior; review each return contract before reuse in new code.
