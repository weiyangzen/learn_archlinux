## Chunk Notes: `sqlite3-binding.c` (bytes 524288-786432)

### Purpose
This chunk is primarily the SQLite amalgamation’s API/declaration layer, not runtime algorithm code. It spans:
- Public extension APIs (virtual tables, scanstatus, snapshots, serialize/deserialize, carray, rtree, session/changeset, FTS5).
- Transition from `sqlite3.h` into internal headers (`sqliteInt.h`, `sqliteLimit.h`, `hash.h`, `parse.h`, `os.h`, `pager.h`), defining compile-time limits/macros, token IDs, platform setup, and subsystem interfaces.

### Important Symbols and Configuration
- Virtual table optimization/control:
  - `sqlite3_vtab_distinct`, `sqlite3_vtab_in`, `sqlite3_vtab_in_first`, `sqlite3_vtab_in_next`, `sqlite3_vtab_rhs_value`.
  - Key correctness contract: `orderByConsumed` is only valid under strict ordering/distinct conditions.
- Scan metrics:
  - `sqlite3_stmt_scanstatus[_v2]`, `sqlite3_stmt_scanstatus_reset`.
  - Opcodes `SQLITE_SCANSTAT_*`, flag `SQLITE_SCANSTAT_COMPLEX`.
  - Gated by `SQLITE_ENABLE_STMT_SCANSTATUS`.
- Snapshot/WAL history APIs:
  - `sqlite3_snapshot_get/open/free/cmp/recover`.
  - Gated by `SQLITE_ENABLE_SNAPSHOT`.
- Serialization APIs:
  - `sqlite3_serialize` + `SQLITE_SERIALIZE_NOCOPY`.
  - `sqlite3_deserialize` + `SQLITE_DESERIALIZE_FREEONCLOSE/RESIZEABLE/READONLY`.
- Session/changeset subsystem:
  - Session lifecycle/config (`sqlite3session_create`, `sqlite3session_object_config`, `SQLITE_SESSION_OBJCONFIG_*`).
  - Changeset apply/merge/rebase APIs (`sqlite3changeset_apply_v2/v3`, `sqlite3changegroup_*`, `sqlite3rebaser_*`, streaming `*_strm` variants).
  - Apply flags `SQLITE_CHANGESETAPPLY_*`, conflict codes `SQLITE_CHANGESET_*`.
  - Gated by `SQLITE_ENABLE_SESSION`.
- FTS5 extension surface:
  - `Fts5ExtensionApi`, tokenizer structs (`fts5_tokenizer`, `fts5_tokenizer_v2`), flags `FTS5_TOKENIZE_*`, `FTS5_TOKEN_COLOCATED`.
- Platform/build toggles:
  - `SQLITE_WASI` path forces `SQLITE_OMIT_LOAD_EXTENSION`, `SQLITE_THREADSAFE 0`.
  - Many compile-time limits in `sqliteLimit.h` (`SQLITE_MAX_LENGTH`, `SQLITE_MAX_COLUMN`, `SQLITE_MAX_PAGE_SIZE`, etc.).
  - Internal threading/memory/endianness and debug/trace macros in `sqliteInt.h`.
- Parser tokens:
  - Large `TK_*` enum block (`parse.h`) used by generated parser.
- OS/pager interfaces:
  - Lock constants (`SHARED_LOCK`, `EXCLUSIVE_LOCK`, etc.), VFS wrappers in `os.h`.
  - Pager API contracts in `pager.h` (`sqlite3PagerOpen/Get/Write/Begin/Commit/Rollback...`).

### Dependencies
- Heavy dependence on compile-time feature macros to include/exclude APIs.
- Internal headers (`sqliteInt.h` stack) depend on previously defined core SQLite types/macros from amalgamation.
- Session module explicitly depends on preupdate hooks semantics.
- Snapshot APIs depend on WAL mode and transaction state constraints.

### Integration Role in This Repo
- This vendored `sqlite3-binding.c` is the embedded SQLite core for `github.com/mattn/go-sqlite3`.
- Chunk content defines what capabilities the Go driver can expose based on build flags, and establishes ABI/contracts for extensions, VFS, pager, and advanced replication/sync features.

### Risks
- Many APIs are context-restricted (“only in xBestIndex/xFilter/preupdate callback”); misuse yields undefined behavior.
- Feature-flag mismatch can silently remove APIs expected by callers.
- Ownership/lifetime pitfalls:
  - `serialize/deserialize` buffer ownership flags,
  - snapshot invalidation after checkpoint/writer activity,
  - changeset iterator/value lifetimes.
- Conflict-handler misuse in changeset apply paths can force rollback or `SQLITE_MISUSE`.
- Altering compile-time limits/macros may create compatibility divergence across builds.

### Study Notes
- Treat this chunk as contract/spec material: function semantics, flags, preconditions, and memory ownership are the main value.
- No core algorithm bodies here; follow-up chunks are needed for behavioral implementation details in pager/os/session internals.
