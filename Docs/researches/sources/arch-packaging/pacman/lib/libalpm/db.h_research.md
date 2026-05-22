# db.h Research

## Purpose
Defines internal database structures, status flags, backend operation vtable, and cache/database helper declarations.

## Important Symbols And Config
- Types: `alpm_dbinfrq_t`, `_alpm_dbstatus_t`, `struct db_operations`, `struct _alpm_db_t`.
- Core fields: handle pointer, tree name/path, pkg hash cache, group cache, server lists, siglevel, usage, status flags.
- Internal APIs for db create/free/register/search and cache operations.

## Dependencies
- Includes libarchive headers and `alpm.h`, `pkghash.h`, `signing.h`.

## Integration Role
- Contract between generic db code (`db.c`) and backend-specific database implementations.

## Risks
- High coupling: struct layout and bitflag semantics are consumed broadly.
- Mismanaging status flags can produce stale cache reads or false validity.

## Study Notes
- `_path` is lazily initialized and should be accessed through `_alpm_db_path`.
