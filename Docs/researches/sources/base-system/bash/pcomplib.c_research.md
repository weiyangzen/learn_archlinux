# Research: sources/base-system/bash/pcomplib.c

## Purpose
Implements storage/lifecycle primitives for programmable completion specs: allocation/copy/free of `COMPSPEC` and hash-table operations for command->compspec lookup.

## Important symbols/config
- Global table: `HASH_TABLE *prog_completes`.
- Capacity: `COMPLETE_HASH_BUCKETS` (512, power-of-two).
- Core functions:
  - `compspec_create`, `compspec_copy`, `compspec_dispose` (refcounted)
  - `progcomp_create`, `progcomp_flush`, `progcomp_dispose`
  - `progcomp_insert`, `progcomp_remove`, `progcomp_search`, `progcomp_walk`, `progcomp_size`

## Dependencies
- Gated by `PROGRAMMABLE_COMPLETION`.
- Uses shell alloc/hash infra from `shell.h`, `pcomplete.h`, `hashlib` utilities.

## Integration role
- Backend map used by completion builtins to register/remove compspecs.
- Queried by `pcomplete.c` when resolving command/default completions.

## Risks
- Refcount discipline is critical: `progcomp_insert` increments refcount; overwrite/remove paths must dispose exactly once.
- `progcomp_search` returns shared pointer; callers needing isolation must copy (`compspec_copy`).

## Study notes
- Design is intentionally small and data-structure-centric; no completion semantics are here.
- `progcomp_walk` enables introspection/listing without exposing hash internals.
