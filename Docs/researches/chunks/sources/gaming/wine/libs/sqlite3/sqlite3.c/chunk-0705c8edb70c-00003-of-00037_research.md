## CHUNK Research Notes: `sources/gaming/wine/libs/sqlite3/sqlite3.c` (bytes 524288–786432)

### Purpose
This chunk is mostly API surface and core configuration scaffolding in the SQLite amalgamation:
- Tail of `sqlite3.h` public APIs (virtual table helpers, scanstatus, hooks, snapshot, serialize/deserialize, sessions, FTS5, RTree).
- Transition into internal headers (`sqliteInt.h`, `sqliteLimit.h`, `os.h`, `pager.h`, `btree.h`, `parse.h`, `hash.h`) that define engine-wide limits, compile-time behavior, platform abstraction, and core type/macros.

### Important Symbols / Configuration
- Virtual table planning/execution helpers:
  - `sqlite3_vtab_distinct`, `sqlite3_vtab_in`, `sqlite3_vtab_in_first/next`, `sqlite3_vtab_rhs_value`.
  - Contract-heavy; many calls are valid only inside `xBestIndex()` or `xFilter()`.
- Statement introspection:
  - `sqlite3_stmt_scanstatus[_v2]`, `sqlite3_stmt_scanstatus_reset`, `SQLITE_SCANSTAT_*`.
- Change hooks / snapshot / state:
  - `sqlite3_preupdate_hook` (+ old/new/count/depth/blobwrite), guarded by `SQLITE_ENABLE_PREUPDATE_HOOK`.
  - `sqlite3_snapshot_*`, guarded by `SQLITE_ENABLE_SNAPSHOT`.
- Serialization:
  - `sqlite3_serialize`, `sqlite3_deserialize` and flags `SQLITE_SERIALIZE_NOCOPY`, `SQLITE_DESERIALIZE_*`.
- Session/changeset subsystem (`SQLITE_ENABLE_SESSION`):
  - `sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*`, streaming `*_strm`.
  - Conflict/result constants: `SQLITE_CHANGESET_*`.
- FTS5 extension ABI:
  - `Fts5ExtensionApi`, `fts5_tokenizer_v2`, `fts5_api`, tokenizer/aux-function registration paths.
- Internal compile-time defaults/limits:
  - `SQLITE_MAX_LENGTH`, `SQLITE_MAX_COLUMN`, `SQLITE_MAX_SQL_LENGTH`, `SQLITE_DEFAULT_CACHE_SIZE`, `SQLITE_MAX_ATTACHED`, etc.
  - Threading/memory/platform knobs: `SQLITE_THREADSAFE`, `SQLITE_POWERSAFE_OVERWRITE`, `SQLITE_DEFAULT_MEMSTATUS`, endian/ptr-size detection, atomics.
- Parser/token infrastructure:
  - `parse.h` token IDs (`TK_*`) and `hash.h` table API (`sqlite3Hash*`).

### Dependencies
- Heavy compile-time feature gating via macros:
  - `SQLITE_ENABLE_SESSION`, `SQLITE_ENABLE_SNAPSHOT`, `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_STMT_SCANSTATUS`, `SQLITE_OMIT_*`, OS selection macros.
- Internal layering starts here:
  - `os.h` abstracts VFS and locking.
  - `pager.h` handles page cache/journaling/WAL.
  - `btree.h` exposes table/index storage interfaces.
- Public APIs depend on callback contracts from virtual tables, FTS5 modules, and session conflict handlers.

### Integration Role
This chunk is a contract boundary:
- Exposes extensibility and replication/search APIs to embedders (virtual tables, FTS5, sessions, snapshot, carray).
- Defines the compile-time/runtime behavior knobs that shape the entire SQLite engine build used by this repository.
- Bridges from public header declarations into internal engine architecture definitions.

### Risks / Pitfalls
- Many APIs document “undefined and probably harmful” behavior outside specific callback contexts.
- Build-flag mismatch risk: features disappear or semantics change by compile options, affecting ABI/behavior.
- Experimental markers (e.g., some v2/v3 changeset APIs) imply compatibility caution.
- Snapshot APIs are WAL/autocommit-sensitive; misuse returns subtle runtime errors (`SQLITE_ERROR_SNAPSHOT`, etc.).
- Large default limits can hide resource risks unless explicitly constrained.
- Platform macro branches (endianness, atomics, OS locking) can produce cross-platform divergence.

### Study Notes
- Treat this chunk as reference/spec, not algorithmic implementation.
- For deeper behavior, follow implementations tied to these declarations:
  - Virtual table planner paths (`xBestIndex`/`xFilter` callsites).
  - Session/changeset apply/conflict handling logic.
  - Pager/BTree implementations for durability and locking semantics.
- When auditing runtime behavior, first confirm active compile options; they materially change available API and code paths.
