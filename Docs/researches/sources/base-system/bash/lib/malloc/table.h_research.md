# Research: sources/base-system/bash/lib/malloc/table.h

## Purpose
Header for malloc registration data structures, APIs, and hash-mixing macro.

## Important Symbols / Config
- Enabled section under `MALLOC_REGISTER`.
- Flags: `MT_ALLOC`, `MT_FREE`.
- Types: `mr_table_t` (pointer lifecycle record), `ma_table_t` (allocation site counter).
- Table size constant: `REG_TABLE_SIZE = 8192`.
- APIs for entry lookup, alloc/free registration, table dumps, location-table maintenance.
- `HASH_MIX(a,b,c)` macro from dmalloc.

## Dependencies
Includes `imalloc.h`; some APIs require `FILE *` consumers.

## Integration Role
Defines the contract used by `table.c` and referenced by `malloc.c` diagnostic paths.

## Risks
- Struct fields store raw pointer/file references with no ownership semantics.
- Capacity is fixed and may truncate high-volume traces.

## Study Notes
Treat as schema reference for interpreting `mregister_dump_table` output lines.
