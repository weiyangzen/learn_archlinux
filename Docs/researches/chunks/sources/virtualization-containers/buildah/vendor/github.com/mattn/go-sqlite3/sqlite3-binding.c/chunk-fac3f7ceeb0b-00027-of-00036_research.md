## `sqlite3-binding.c` (chunk `fac3f7ceeb0b-00027-of-00036`)

### Purpose in this chunk
Covers core SQLite connection lifecycle and API surface in the amalgamation, then transitions into unlock-notify and FTS3 internals:
- DB close/zombie cleanup, rollback, busy/progress/interrupt handlers.
- User-defined functions/collations/hooks/URI parsing/open path/error reporting.
- Test-control and filename/URI helper APIs.
- Start of `notify.c` (`SQLITE_ENABLE_UNLOCK_NOTIFY`) and `fts3.c`/`fts3Int.h` (`SQLITE_ENABLE_FTS3/FTS4`) with FTS data format and core structs.

### Important symbols and configuration
- Connection lifecycle: `sqlite3_close`, `sqlite3_close_v2`, `sqlite3LeaveMutexAndCloseZombie`, `sqlite3RollbackAll`.
- Busy/interrupt: `sqlite3_busy_handler`, `sqlite3_busy_timeout`, `sqlite3InvokeBusyHandler`, `sqlite3_interrupt`, `sqlite3_is_interrupted`.
- Function/collation registration: `sqlite3CreateFunc`, `createFunctionApi`, `sqlite3_create_function*`, `createCollation`, `sqlite3_create_collation*`.
- Open/URI path: `sqlite3ParseUri`, `openDatabase`, `sqlite3_open*`, URI helpers (`sqlite3_uri_parameter`, `sqlite3_create_filename`, etc.).
- WAL/snapshots/hooks: `sqlite3_wal_*`, `sqlite3_snapshot_*`, commit/update/rollback/autovacuum hooks.
- Limits/errors: `aHardLimit`, `sqlite3_limit`, `sqlite3_errmsg*`, `sqlite3_errcode`, `sqlite3_errstr`.
- Compile-time gates heavily alter behavior:
  - `SQLITE_ENABLE_API_ARMOR`, `SQLITE_OMIT_WAL`, `SQLITE_ENABLE_SETLK_TIMEOUT`
  - `SQLITE_ENABLE_UNLOCK_NOTIFY`, `SQLITE_ENABLE_FTS3`, `SQLITE_ENABLE_FTS4`
  - `SQLITE_OMIT_UTF16`, `SQLITE_DQS`, `SQLITE_TEMP_STORE`, many `SQLITE_DEFAULT_*`.

### Dependencies and coupling
- Tight coupling to internal subsystems: btree/pager/vfs/vdbe/schema/hash/extension loading.
- Uses SQLite global config (`sqlite3GlobalConfig`) for mutexing, URI policy, extension and logging hooks.
- `notify.c` relies on process-global blocked-connection list protected by `SQLITE_MUTEX_STATIC_MAIN`.
- FTS3 section depends on virtual table subsystem and tokenizer/hash abstractions (`fts3_tokenizer.h`, `fts3_hash.h`).

### Integration role in this repository
- This is vendored upstream SQLite amalgamation inside `mattn/go-sqlite3`.
- It is the low-level implementation backing Go driver behavior for open/close, busy handling, hooks, WAL, and FTS features used by higher layers (e.g., container tooling relying on SQLite through Go bindings).

### Risks and edge cases
- Close semantics are subtle: `sqlite3_close()` may return `SQLITE_BUSY`; `close_v2()` zombifies and defers final free.
- URI parsing has security/compatibility branches (`authority`, `%00`, `mode`/`cache` constraints).
- Function/collation replacement blocked by active VMs (`SQLITE_BUSY`), causing runtime surprises.
- Hook callbacks and destructors must remain ownership-safe; callback ordering matters.
- Unlock-notify uses global linked-list state; deadlock detection exists but misuse can still stall apps.
- FTS3 internals are corruption-sensitive; many paths assume encoded doclist/varint invariants.

### Study notes
- Trace call flow for open/close first: `sqlite3_open_v2 -> openDatabase -> sqlite3ParseUri` and `sqlite3_close_v2 -> sqlite3Close -> sqlite3LeaveMutexAndCloseZombie`.
- Map compile-time flags actually enabled in this build; many APIs are conditional.
- For FTS work, start with `fts3Int.h` structs (`Fts3Table`, `Fts3Cursor`, `Fts3Expr`) and varint/doclist comments—they define most downstream behavior.
- Treat this file as generated/vendor code: patch minimally and prefer upstream-aligned changes.
