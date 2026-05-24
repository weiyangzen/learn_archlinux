## `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `00027/00037`)

### Purpose
This chunk covers core SQLite front-end plumbing inside the amalgamation:
- SQL tokenization and parser driving (`tokenize.c` tail).
- Statement completeness checks (`complete.c`).
- Large portions of public C API lifecycle/config/runtime hooks (`main.c`).
- Unlock-notify concurrency support (`notify.c`, gated).
- Start of FTS3/FTS4 implementation docs and internal types (`fts3.c` / `fts3Int.h`).

### Important symbols / configuration
- Tokenization/keywords:
  - `sqlite3KeywordCode`, `sqlite3_keyword_*`, `IdChar`, `sqlite3GetToken`, `sqlite3RunParser`.
  - Window keyword disambiguation: `analyzeWindowKeyword`, `analyzeOverKeyword`, `analyzeFilterKeyword`.
  - Normalize support under `SQLITE_ENABLE_NORMALIZE` (`sqlite3Normalize`).
- Statement completeness:
  - `sqlite3_complete`, `sqlite3_complete16`.
  - Trigger-aware state machine (`;END;` handling) unless `SQLITE_OMIT_TRIGGER`.
- Init/shutdown and global config:
  - `sqlite3_initialize`, `sqlite3_shutdown`, `sqlite3_config`, `sqlite3_limit`.
  - Compile-time gates: `SQLITE_THREADSAFE`, `SQLITE_OMIT_AUTOINIT`, `SQLITE_ENABLE_*` extension macros.
- Connection/runtime APIs:
  - Open/close: `openDatabase`, `sqlite3_open*`, `sqlite3_close*`, zombie close path.
  - Hooks: busy/progress/trace/profile/commit/update/rollback/preupdate/WAL/autovacuum.
  - Error/reporting: `sqlite3_errmsg*`, `sqlite3_errcode*`, `sqlite3_error_offset`, `sqlite3ErrStr`.
  - URI/filename handling: `sqlite3ParseUri`, `sqlite3_uri_*`, `sqlite3_create_filename`.
- Extensions:
  - Built-in extension init array (`sqlite3BuiltinExtensions[]`) includes FTS3/5, RTREE, ICU, etc. by macros.
- Unlock notify (`SQLITE_ENABLE_UNLOCK_NOTIFY`):
  - Global blocked list, `sqlite3_unlock_notify`, `sqlite3ConnectionBlocked/Unlocked/Closed`.
- FTS3 internals (beginning):
  - Constants like `FTS3_MERGE_COUNT`, `FTS3_MAX_PENDING_DATA`, `FTS3_VARINT_MAX`.
  - Core structs: `Fts3Table`, `Fts3Cursor`, `Fts3Expr`, `Fts3Phrase*`, tokenizer/hash interfaces.

### Dependencies
- Heavy reliance on SQLite internal subsystems: parser (lemon), VDBE, Btree, Pager, mutex/atomics, memory allocators, VFS, hash tables, schema/init code.
- Feature-specific compile-time dependencies (`SQLITE_OMIT_*`, `SQLITE_ENABLE_*`) materially change code paths and API behavior.
- FTS3 block depends on virtual tables and tokenizer module contracts.

### Integration role
- This is central control-path code: every SQL string is tokenized/parsing here; all DB handles are created/configured/closed here; many public APIs are thin wrappers around these internals.
- URI parsing and filename packing directly shape VFS behavior and open flags.
- Extension bootstrap list determines which optional modules auto-register at open time.
- Unlock-notify logic coordinates cross-connection lock-wait callbacks in shared-cache scenarios.
- FTS3 definitions here establish data model and limits used by later FTS execution code.

### Risks / sharp edges
- Macro complexity: behavior changes significantly with build flags; mismatched assumptions across builds can cause subtle bugs.
- Parser/tokenizer ambiguity handling (WINDOW/OVER/FILTER) is context-sensitive and easy to regress.
- Global init/shutdown and mutex lifecycle are concurrency-critical; misuse can deadlock or leak.
- Close/zombie paths must handle outstanding statements/backups/vtabs correctly; resource ordering is delicate.
- URI option parsing (`mode`, `cache`, `%00`, authority handling) is security- and compatibility-sensitive.
- FTS3 limits and recursion depth (`SQLITE_FTS3_MAX_EXPR_DEPTH`) are important for stack/memory safety.

### Study notes
- Read flow in order: `sqlite3GetToken` → `sqlite3RunParser` → `sqlite3_complete` state machine.
- For connection lifecycle, trace `openDatabase` + `sqlite3Close`/`sqlite3LeaveMutexAndCloseZombie`.
- For config behavior, map `sqlite3_config` and `sqlite3_db_config` opcodes to affected fields/flags.
- For lock behavior, pair `sqlite3InvokeBusyHandler` with `sqlite3_unlock_notify` mechanics.
- FTS3 comment block is highly informative: segment/doclist format and merge strategy are design-critical context for later FTS code.
