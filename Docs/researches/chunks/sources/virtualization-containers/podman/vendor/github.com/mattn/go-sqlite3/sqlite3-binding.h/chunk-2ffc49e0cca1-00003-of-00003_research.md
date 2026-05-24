## Chunk Notes: `sqlite3-binding.h` (bytes 524288–690206)

### Purpose
This tail section of the vendored SQLite amalgamation header defines advanced/optional C APIs for:
- statement scan-status and cache flushing,
- pre-update hooks and snapshots,
- serialization/deserialization and `carray` binding,
- R-Tree extension callbacks,
- Session/Changeset/Changegroup/Rebaser APIs (including streaming variants),
- FTS5 extension APIs (auxiliary functions and custom tokenizers).

It also closes global compile guards (`SQLITE3_H`, `USE_LIBSQLITE3`) and includes platform tweaks (notably `__wasi__`).

### Important symbols and configuration
- Scan status:
  - `SQLITE_SCANSTAT_*`, `sqlite3_stmt_scanstatus[_v2]()`, `SQLITE_SCANSTAT_COMPLEX`.
  - Requires `SQLITE_ENABLE_STMT_SCANSTATUS`.
- Hooks/snapshots:
  - `sqlite3_preupdate_hook()` family requires `SQLITE_ENABLE_PREUPDATE_HOOK`.
  - `sqlite3_snapshot_*()` requires `SQLITE_ENABLE_SNAPSHOT`; WAL-specific semantics.
- Serialization:
  - `sqlite3_serialize()`, `sqlite3_deserialize()`,
  - flags: `SQLITE_SERIALIZE_NOCOPY`, `SQLITE_DESERIALIZE_*`,
  - omitted if `SQLITE_OMIT_DESERIALIZE`.
- `carray` binding:
  - `sqlite3_carray_bind[_v2]()` and `SQLITE_CARRAY_*` type flags.
- R-Tree:
  - `sqlite3_rtree_geometry_callback()`, `sqlite3_rtree_query_callback()`,
  - structs `sqlite3_rtree_geometry`, `sqlite3_rtree_query_info`,
  - `SQLITE_RTREE_INT_ONLY` changes coordinate type.
- Session module (guarded by `SQLITE_ENABLE_SESSION`):
  - `sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*`,
  - conflict constants (`SQLITE_CHANGESET_*`) and apply/start flags.
- FTS5 extension surface:
  - `Fts5ExtensionApi`, `fts5_api`,
  - tokenizer contracts (`fts5_tokenizer_v2`, legacy `fts5_tokenizer`),
  - tokenization flags (`FTS5_TOKENIZE_*`, `FTS5_TOKEN_COLOCATED`).
- WASI block:
  - forces `SQLITE_WASI=1`, disables load-extension, defaults `SQLITE_THREADSAFE=0` if unset.

### Dependencies
- Tight coupling to SQLite core types (`sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_int64`).
- Many APIs rely on runtime DB state (transaction mode, WAL mode, active statements, savepoints, FK behavior).
- Heavy callback-based integration with application code (filters, conflict handlers, tokenizer callbacks, destructor ownership).

### Integration role in this repo
As vendored `go-sqlite3` header surface, this chunk defines ABI/function declarations available to cgo bindings when corresponding SQLite compile options are enabled. It is the contract layer for optional advanced DB sync/search/introspection features that higher-level Go code may expose conditionally.

### Risks / footguns
- Frequent “undefined behavior” on API misuse (wrong callback context, out-of-range indices, wrong iterator lifecycle).
- Ownership/lifetime hazards (`sqlite3_free()` requirements, destructor callbacks, transient/static buffer semantics).
- Feature mismatch risk: symbol present in header but unavailable in linked SQLite build if compile flags differ.
- Snapshot/session APIs are sensitive to transaction/WAL/checkpoint timing and can fail with subtle state-dependent errors.
- Several session APIs are explicitly marked experimental and may change behavior/signature expectations.

### Study notes
- Treat this chunk as three embedded modules: core advanced APIs, `sqlite3session.h`, `fts5.h`.
- For implementation review, prioritize:
  1. compile-time feature gating in build scripts,
  2. callback error-path handling,
  3. memory ownership discipline (`free`/destructors),
  4. WAL/transaction preconditions for snapshot/session flows.
