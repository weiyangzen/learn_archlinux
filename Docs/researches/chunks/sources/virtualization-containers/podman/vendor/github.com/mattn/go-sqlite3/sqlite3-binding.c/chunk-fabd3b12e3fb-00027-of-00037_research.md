## Chunk `chunk-fabd3b12e3fb-00027-of-00037` (partial `sqlite3-binding.c`)

### Purpose
This chunk covers core SQLite front-end/runtime plumbing inside the amalgamation:
- SQL tokenization and parser driving (`tokenize.c` tail).
- Statement completeness checker (`complete.c`).
- Large part of public API/runtime core (`main.c`): init/shutdown, config, open/close, hooks, errors, collation/function registration, URI/open handling, WAL/snapshot helpers.
- Unlock-notify coordination (`notify.c`).
- Start of FTS3 internals/docs and interface headers (`fts3.c`, `fts3Int.h`, `fts3_tokenizer.h`, `fts3_hash.h`).

### Important symbols and configuration
- Token/keyword path:
  - `sqlite3KeywordCode`, `sqlite3_keyword_*`, `sqlite3GetToken`, `sqlite3RunParser`.
  - Context-sensitive keyword handling for window syntax: `analyzeWindowKeyword`, `analyzeOverKeyword`, `analyzeFilterKeyword`.
  - `IdChar` macro and `sqlite3IsIdChar()` affect identifier rules.
- Normalization (conditional):
  - `#ifdef SQLITE_ENABLE_NORMALIZE` → `sqlite3Normalize()` canonicalizes SQL (replaces literals with `?`, normalizes case, compresses `IN (...)` lists).
- Complete-statement detection:
  - `sqlite3_complete()`, `sqlite3_complete16()` with trigger-aware FSM (`;END;` handling).
- Core lifecycle/config:
  - `sqlite3_initialize`, `sqlite3_shutdown`, `sqlite3_config`, `sqlite3_db_config`, `sqlite3_limit`.
  - Extensive compile-time gates: `SQLITE_THREADSAFE`, `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`.
- Connection/runtime APIs:
  - Open/close: `openDatabase`, `sqlite3_open*`, `sqlite3Close`, `sqlite3LeaveMutexAndCloseZombie`.
  - Hooks: busy/progress/trace/profile/commit/update/rollback/preupdate/WAL/autovacuum.
  - Error surfaces: `sqlite3_errmsg*`, `sqlite3_errcode`, `sqlite3ErrStr`, `sqlite3_error_offset`.
- URI/file-name model:
  - `sqlite3ParseUri`, `sqlite3_create_filename`, `sqlite3_uri_parameter/key/boolean/int64`, filename split helpers.
- Unlock notify:
  - `sqlite3_unlock_notify`, `sqlite3ConnectionBlocked/Unlocked/Closed`, global blocked list under `STATIC_MAIN` mutex.
- FTS3 interface/constants:
  - Segment/doclist format commentary, merge policy constants (`FTS3_MERGE_COUNT`, `FTS3_MAX_PENDING_DATA`), tokenizer module ABI, hash API, expression/depth limits.

### Dependencies and integration role
- Tight coupling with SQLite subsystems: Lemon parser, VDBE, pager/btree, VFS, mutex, memory allocators, schema/cache.
- Many APIs are thin wrappers over internal state (`sqlite3` handle fields) with mutex discipline.
- FTS3 section establishes contract/types used by later FTS3 implementation files in same amalgamation.

### Risks and sharp edges
- Tokenizer/parser correctness is fragile (context-sensitive keywords, numeric/quoted token edge-cases, comment handling).
- Global runtime config is process-wide; misuse timing (`sqlite3_config` after init) leads to `SQLITE_MISUSE`.
- URI parsing is security-sensitive (authority, `%00`, mode/cache flags); behavior varies by compile flags.
- Callback APIs can create reentrancy/threading complexity (busy, hooks, unlock-notify).
- Close semantics differ (`sqlite3_close` vs `sqlite3_close_v2` zombie behavior) and can leak expectations if statements/backups remain.
- FTS3 constants (merge count, expression depth, pending data thresholds) are performance/memory tradeoff points.

### Study notes
- Treat this as API/control-plane code, not query-engine algorithms.
- For debugging parser issues, start at `sqlite3GetToken` + `sqlite3RunParser` token transitions.
- For connection-lifecycle bugs, trace: `openDatabase` → flags/URI parse → btree open → built-in extension init.
- For lock/wait issues in shared cache, inspect unlock-notify list transitions and deadlock detection path.
- FTS3 comments here are architecture documentation; actual behavior lives in subsequent FTS3 implementation sections.
