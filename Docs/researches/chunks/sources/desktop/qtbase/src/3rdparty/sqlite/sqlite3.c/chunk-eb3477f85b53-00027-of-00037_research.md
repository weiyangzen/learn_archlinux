## Chunk Research Notes — `sqlite3.c` (tokenizer/complete/main/notify + FTS3 headers)

### Purpose
- This chunk covers core SQL front-end and runtime plumbing: tokenization and parser driving (`tokenize.c`), statement-completeness detection (`complete.c`), major public APIs and connection lifecycle (`main.c`), unlock-notify coordination (`notify.c`), and the start of FTS3 internals (`fts3.c` + `fts3Int.h`/tokenizer/hash headers).
- It is central glue between SQL text input, parser/VDBE setup, database handle state, VFS/pager/btree layers, and extension modules.

### Important symbols and configuration
- Keyword/token APIs: `sqlite3KeywordCode()`, `sqlite3_keyword_count/name/check()`, `sqlite3GetToken()`, `sqlite3RunParser()`.
- Identifier rules: `IdChar` macro (ASCII/EBCDIC variants), `sqlite3IsIdChar()`.
- Window-function keyword disambiguation: `analyzeWindowKeyword()`, `analyzeOverKeyword()`, `analyzeFilterKeyword()`; guarded by `SQLITE_OMIT_WINDOWFUNC`.
- SQL normalization (optional): `sqlite3Normalize()` under `SQLITE_ENABLE_NORMALIZE`.
- Completeness API: `sqlite3_complete()` / `sqlite3_complete16()` using a small token/state machine, with trigger-aware `;END;` handling.
- Initialization/shutdown/global config: `sqlite3_initialize()`, `sqlite3_shutdown()`, `sqlite3_config()`, hard-limit table `aHardLimit[]`, `sqlite3_limit()`.
- Connection lifecycle: `openDatabase()`, `sqlite3_open/open_v2/open16`, `sqlite3Close()/sqlite3_close/_v2`, zombie finalizer `sqlite3LeaveMutexAndCloseZombie()`.
- URI handling and filename packing: `sqlite3ParseUri()`, `sqlite3_create_filename()`, `sqlite3_uri_parameter/key/boolean/int64()`, `sqlite3_filename_database/journal/wal()`.
- Runtime callbacks/hooks: busy/progress/interrupt, commit/update/rollback/preupdate/autovacuum/wal hooks, trace/profile APIs.
- Built-in extension registration list: `sqlite3BuiltinExtensions[]` (FTS3/FTS5/ICU/RTREE/etc by compile flags).
- Unlock-notify internals (`SQLITE_ENABLE_UNLOCK_NOTIFY`): `sqlite3_unlock_notify()`, blocked-list management, deadlock check.
- FTS3 interface/constants: `sqlite3_tokenizer_module` ABI, `Fts3Hash`, `FTS3_MERGE_COUNT`, `FTS3_MAX_PENDING_DATA`, `Fts3Table/Fts3Cursor/Fts3Phrase` struct foundations.

### Dependencies
- Parser/tokenizer depends on generated Lemon parser entry points (`sqlite3Parser...`) and token constants (`TK_*`).
- Main APIs depend heavily on mutex, memory, VFS, pager, btree, schema, virtual table, and extension subsystems.
- URI/open path integrates with VFS discovery (`sqlite3_vfs_find`) and btree open.
- Unlock-notify requires shared-cache lock interaction and STATIC_MAIN mutex discipline.
- FTS3 headers define a virtual-table extension contract and custom hash/tokenizer abstractions.

### Integration role
- This chunk is the API and control-flow backbone of SQLite: it converts SQL bytes to parse events, manages connection/global state, mediates file open policy, and exposes operational hooks used by applications and extensions.
- It also defines how optional features are compiled in/out, making it a key compatibility layer for downstream builds (like bundled Qt SQLite).

### Risks and sharp edges
- Tokenizer ambiguity handling (`WINDOW`/`OVER`/`FILTER`) is context-sensitive; changes can silently break valid SQL parse behavior.
- `sqlite3_complete()` is lexical/state-machine based, not full parse; edge SQL/comment/quote patterns are easy regression points.
- `sqlite3_config()` and many globals are only safe pre-initialization; misuse causes `SQLITE_MISUSE` or undefined behavior patterns.
- Close/zombie path has complex resource ordering; mistakes can leak objects or break pending statement/backup semantics.
- URI parser has nuanced `%00`, authority, and mode/cache flag handling; platform/security behavior depends on compile options.
- Callback and destructor ownership (functions/collations/clientdata/hooks) is lifetime-sensitive; active statements block some mutations (`SQLITE_BUSY`).
- Unlock-notify list management is deadlock-prone if invariants break; relies on strict mutex ordering and list properties.
- FTS3 structures/constants imply memory/merge trade-offs; wrong tuning impacts write amplification and query-time segment fan-in.

### Study notes
- Track feature guards first (`SQLITE_OMIT_*`, `SQLITE_ENABLE_*`): they radically change control paths.
- For parser behavior, read `sqlite3GetToken()` and `sqlite3RunParser()` together; token classing and post-token rewrites are both critical.
- For connection semantics, follow `openDatabase()` + `sqlite3Close()` + `sqlite3LeaveMutexAndCloseZombie()` as one lifecycle.
- For operational APIs, group by concern: error reporting, hooks, WAL checkpointing, URI/filename helpers, limits/config.
- FTS3 intro comments are a high-value design spec (varints/doclists/segment trees/merge model); useful before diving into implementation functions in later chunks.
