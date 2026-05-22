# Research: sources/base-system/bash/lib/malloc/table.c

## Purpose
Allocation bookkeeping/registration subsystem used for debug tracking of allocations, frees, and allocation source locations.

## Important Symbols / Config
- Active mostly under `MALLOC_REGISTER`.
- Ring/hash-like tables: `mem_table[REG_TABLE_SIZE]`, `mem_overflow`, `mlocation_table[]`.
- Key functions: `mregister_alloc`, `mregister_free`, `mr_table_entry`, `mregister_describe_mem`, `mregister_dump_table`, `mlocation_*` APIs.
- Hash helper: `mt_hash` with `HASH_MIX` macro from `table.h`.
- Signal hardening around register operations via `_malloc_block_signals`/`_malloc_unblock_signals`.
- Output path for location dumps: `/var/tmp/maltrace/locations.`.

## Dependencies
Depends on `imalloc.h`, `table.h`, `malloc_register` global, and `_imalloc_fopen` from `stats.c`; optional shell signal state APIs.

## Integration Role
Provides provenance context for allocations and supports postmortem diagnostics invoked from allocator assertion failures.

## Risks
- Bounded tables overwrite history (ring behavior), reducing forensic completeness.
- Not thread-safe; designed for single-threaded/signal-aware shell model.
- Unknown-location slot management is simplistic.

## Study Notes
`find_entry` behavior is central: allocation insert is append-overwrite, lookup scans backward from current index.
