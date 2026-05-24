## Chunk Notes: `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (bytes 524288–786432)

### Purpose
This chunk is mostly the **amalgamated interface layer**: public SQLite API declarations/docs (`sqlite3.h`, `sqlite3rtree.h`, `sqlite3session.h`, `fts5.h`) followed by a transition into internal core headers (`sqliteInt.h`, `sqliteLimit.h`, `os.h`, `pager.h`).  
It defines contracts, compile-time gates, constants, and subsystem boundaries more than executable logic.

### Important symbols and configuration
- Virtual table planning APIs:
  - `sqlite3_vtab_distinct()`, `sqlite3_vtab_in()`, `sqlite3_vtab_in_first()/next()`, `sqlite3_vtab_rhs_value()`.
  - Critical rule: setting `orderByConsumed` incorrectly can return wrong results.
- Scan status instrumentation:
  - `sqlite3_stmt_scanstatus[_v2]`, `sqlite3_stmt_scanstatus_reset()`.
  - Opcodes `SQLITE_SCANSTAT_*`, flag `SQLITE_SCANSTAT_COMPLEX`.
  - Gated by `SQLITE_ENABLE_STMT_SCANSTATUS`.
- Preupdate/snapshot/serialization:
  - Preupdate APIs under `SQLITE_ENABLE_PREUPDATE_HOOK`.
  - Snapshot APIs under `SQLITE_ENABLE_SNAPSHOT`.
  - `sqlite3_serialize()` / `sqlite3_deserialize()` and flags (`SQLITE_SERIALIZE_NOCOPY`, `SQLITE_DESERIALIZE_*`).
- Session/change APIs (`sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*`):
  - Extensive conflict semantics (`SQLITE_CHANGESET_*`), apply flags (`SQLITE_CHANGESETAPPLY_*`), streaming variants (`*_strm`).
  - Includes “experimental” notes on some v2/v3 APIs.
- FTS5 extension surface:
  - `Fts5ExtensionApi`, tokenizer interfaces (`fts5_tokenizer`, `fts5_tokenizer_v2`), tokenizer flags (`FTS5_TOKENIZE_*`, `FTS5_TOKEN_COLOCATED`), registration via `fts5_api`.
- Core limits/defaults (`sqliteLimit.h`):
  - `SQLITE_MAX_LENGTH`, `SQLITE_MAX_COLUMN`, `SQLITE_MAX_SQL_LENGTH`, parser/expr depth, page sizes, attached DB count, etc.
- Platform/build wiring:
  - OS selection macros (`SQLITE_OS_UNIX/WIN/OTHER/KV`), endian detection, atomic intrinsics, thread-safety defaults, mmap defaults, temp-file prefix, locking byte layout.
- Pager interface/constants:
  - Journal modes (`PAGER_JOURNALMODE_*`), sync flags, locking modes, `sqlite3Pager*` API declarations.

### Dependencies
- Heavy compile-time dependency graph via feature macros (`SQLITE_ENABLE_*`, `SQLITE_OMIT_*`, OS/compiler defines).
- Session module depends on preupdate-hook behavior.
- Snapshot APIs depend on WAL state and transaction state.
- OS/pager interfaces depend on VFS layer (`sqlite3_file`, `sqlite3_vfs`).
- FTS5 extension/tokenizer contracts depend on tokenizer callback correctness and query/runtime context.

### Integration role
- Serves as the **contract hub** between:
  - SQL planner/runtime and virtual table implementations.
  - Session/change replication APIs and clients.
  - FTS5 extension ecosystem and core FTS runtime.
  - Pager/OS abstraction and storage engine internals.
- Also centralizes global defaults and hard limits that shape behavior across the whole build.

### Risks and sharp edges
- Many APIs explicitly say “undefined and probably harmful” outside required call context (`xBestIndex`, `xFilter`, preupdate callbacks, etc.).
- Wrong `orderByConsumed` usage in virtual tables can silently corrupt query correctness.
- Snapshot handles can become invalid due to checkpoint/WAL lifecycle.
- `deserialize()` + WAL-mode caveat can lead to `SQLITE_CANTOPEN` if input format isn’t adjusted.
- Compile-time option combinations can be incompatible (`SQLITE_MMAP_READWRITE` vs `SQLITE_ENABLE_BATCH_ATOMIC_WRITE`, etc.).
- Changing defaults/limits may impact compatibility, memory behavior, and parser/planner constraints.

### Study notes
- This chunk is largely API/spec text; verify runtime behavior in implementations (`vtab`, `session`, `pager`, `os_*`, `fts5` source sections).
- Track feature flags enabled in the consuming Qt build to know which APIs are actually live.
- Chunk ends mid-`pager.h` declarations, so pager coverage is partial here.
