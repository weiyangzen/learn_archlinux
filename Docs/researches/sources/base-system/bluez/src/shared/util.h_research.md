# util.h Research

## Purpose
Central utility header exposing macros, endian helpers, allocation helpers, debug interfaces, iovec helpers, UUID/appearance conversion APIs, and UTF-8/string helpers.

## Important Symbols and Config
- Core macros: `ARRAY_SIZE`, `BIT`, `MIN`, `MAX`, pointer/int casts, `new0`, `malloc0`, cleanup attributes.
- Endianness conversion macros and unaligned access helpers (`get_unaligned`, `put_unaligned`).
- Auto-cleanup helpers (`_cleanup_free_`, `_cleanup_fd_`, `_steal_`, `_steal_fd_`).
- Debug interfaces (`util_debug`, `util_hexdump`, `util_debug_bit`, `util_debug_ltv`).
- LTV APIs and iovec push/pull typed accessors.
- UUID and appearance string converters.
- Inline `get_*`/`put_*` endian-safe primitive functions.

## Dependencies
- Standard C/POSIX headers (`stdint.h`, `sys/uio.h`, `unistd.h`, `alloca.h`, etc.).

## Integration Role
Primary shared include used almost everywhere in BlueZ core/shared code.

## Risks and Edge Cases
- Macros like `new0` call `util_malloc` (abort-on-OOM), affecting failure semantics globally.
- `BIT(n)` is 32-bit-style expression unless cast by caller; large shifts can overflow if misused.

## Study Notes
- Header balances portability with Linux/GNU extensions; cleanup attributes are especially useful in newer code.
