## `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk-0705c8edb70c-00027-of-00037)

### Purpose
This chunk covers a major control-plane slice of SQLite:
- SQL tokenization/parsing execution (`sqlite3RunParser`) and SQL normalization (`sqlite3Normalize`).
- Statement completeness checks (`sqlite3_complete`, `sqlite3_complete16`).
- Core library/runtime lifecycle and connection APIs in `main.c` (`sqlite3_initialize`, `sqlite3_shutdown`, `sqlite3_config`, `openDatabase`, close paths, hooks, error/reporting, URI/filename helpers).
- Unlock-notify coordination (`notify.c`) behind `SQLITE_ENABLE_UNLOCK_NOTIFY`.
- Start of FTS3 internals (`fts3.c` + `fts3Int.h` + tokenizer/hash headers): on-disk format docs, core structs, and interfaces.

### Important symbols and configuration
- Parsing/tokenization: `sqlite3RunParser`, `sqlite3GetToken`, Lemon parser engine (`sqlite3Parser*`), window-token reinterpretation (`analyzeWindowKeyword`, `analyzeOverKeyword`, `analyzeFilterKeyword`), `SQLITE_LIMIT_SQL_LENGTH`.
- Normalization: `sqlite3Normalize` under `SQLITE_ENABLE_NORMALIZE`; parameterization of literals to `?`, `IN (...)` collapsing to `?,?,?`, identifier normalization/casing rules.
- Completeness state machine: `sqlite3_complete` transition table; trigger-aware `;END;` handling; `SQLITE_OMIT_TRIGGER` alters machine complexity.
- Init/config: `sqlite3_initialize`, `sqlite3_shutdown`, `sqlite3_config`, `sqlite3_db_config`, global `sqlite3GlobalConfig`, threading modes (`SINGLETHREAD/MULTITHREAD/SERIALIZED`).
- Connection open/close: `openDatabase`, `sqlite3_open[_v2|16]`, `sqlite3Close`, `sqlite3LeaveMutexAndCloseZombie`, `connectionIsBusy`.
- URI handling: `sqlite3ParseUri`, `sqlite3_uri_parameter`, `sqlite3_create_filename` and filename layout helpers.
- Hook/callback APIs: busy/progress/commit/update/rollback/wal/autovacuum/preupdate/trace/profile.
- FTS3 controls and limits: `FTS3_MERGE_COUNT`, `FTS3_MAX_PENDING_DATA`, `SQLITE_FTS3_MAX_EXPR_DEPTH`, `FTS3_VARINT_MAX`, position sentinels `POS_COLUMN`/`POS_END`.

### Dependencies and interactions
- Heavy coupling to core subsystems: mutex layer, allocator, VFS/OS init, pager, btree, schema cache, prepared statement invalidation.
- Parser path depends on generated Lemon parser and tokenizer semantics.
- URI/open path feeds VFS selection and open flags into btree/pager.
- WAL/checkpoint and busy handling bridge connection-level APIs to pager/btree behavior.
- Unlock-notify uses global blocked-connection list under `SQLITE_MUTEX_STATIC_MAIN`.
- FTS3 interfaces tie into virtual table framework, tokenizer modules, and segment storage tables (`%_segments`, `%_segdir`).

### Integration role
- This chunk is where public SQLite C API behavior is concretely enforced for startup, connection management, error propagation, hooks, and file-opening semantics.
- It also introduces FTS3’s storage/query model and core data structures used by later FTS3 implementation files.
- In Wine’s sqlite amalgamation, this is foundational runtime behavior that higher-level SQL execution, extension loading, and full-text search depend on.

### Risks and edge cases
- Parser interruption/length limits: long SQL or interrupt flag can terminate parse mid-stream; callers must handle partial parse state and `zTail`.
- Compile-time feature matrix risk: behavior changes significantly with `SQLITE_OMIT_*` / `SQLITE_ENABLE_*` flags.
- Concurrency sensitivity: initialization, close/zombie cleanup, unlock-notify list, and callbacks rely on strict mutex discipline.
- API misuse hazards: many functions return `SQLITE_MISUSE_BKPT` under armor checks; some no-ops differ by legacy compatibility expectations.
- URI parsing pitfalls: authority validation, `%00` handling behavior differs with `SQLITE_ENABLE_URI_00_ERROR`, mode/cache option permission checks.
- Function/collation replacement is blocked while VDBEs are active (`SQLITE_BUSY`), requiring statement lifecycle awareness.
- FTS3 recursion and memory pressure risks: expression depth, pending-term buffering, and segment merge strategy affect stability/perf.

### Study notes
- Follow call chains in this order for comprehension: `sqlite3_open_v2 -> openDatabase -> sqlite3ParseUri -> sqlite3BtreeOpen`.
- For shutdown correctness, trace: `sqlite3_close[_v2] -> sqlite3Close -> sqlite3LeaveMutexAndCloseZombie`.
- For parser behavior, compare `sqlite3RunParser` token loop with `sqlite3_complete`’s simpler lexical state machine.
- For FTS3, treat this chunk as architecture/spec plus type contracts; implementation mechanics continue in later chunks/files.
