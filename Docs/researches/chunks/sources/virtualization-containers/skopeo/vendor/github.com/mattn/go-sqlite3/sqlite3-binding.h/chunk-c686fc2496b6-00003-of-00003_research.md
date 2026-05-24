### `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.h` (chunk `c686fc2496b6-00003-of-00003`)

**Purpose**
This tail chunk defines advanced SQLite C APIs exposed through the vendored amalgamation header used by `go-sqlite3`: query scan metrics, pre-update hooks, snapshots, serialize/deserialize, carray binding, R-Tree extension hooks, session/changeset APIs, and FTS5 extension/tokenizer interfaces.

**Important symbols / configuration**
- Scan status: `sqlite3_stmt_scanstatus[_v2]`, `sqlite3_stmt_scanstatus_reset`, `SQLITE_SCANSTAT_*`, `SQLITE_SCANSTAT_COMPLEX` (gated by `SQLITE_ENABLE_STMT_SCANSTATUS`).
- Cache/system: `sqlite3_db_cacheflush`, `sqlite3_system_errno`.
- Pre-update hook: `sqlite3_preupdate_hook`, `sqlite3_preupdate_old/new/count/depth/blobwrite` (gated by `SQLITE_ENABLE_PREUPDATE_HOOK`).
- Snapshots (WAL history): `sqlite3_snapshot_*` family (gated by `SQLITE_ENABLE_SNAPSHOT`).
- In-memory DB transfer: `sqlite3_serialize`, `sqlite3_deserialize`, `SQLITE_SERIALIZE_NOCOPY`, `SQLITE_DESERIALIZE_*`.
- CARRAY TVF binding: `sqlite3_carray_bind[_v2]`, `SQLITE_CARRAY_*` plus legacy `CARRAY_*`.
- WASI platform tweak: sets `SQLITE_WASI=1`, disables loadable extensions, forces `SQLITE_THREADSAFE=0` unless already set.
- Embedded `sqlite3rtree.h`: geometry/query callback registration and `sqlite3_rtree_query_info`.
- Embedded `sqlite3session.h` (under `SQLITE_ENABLE_SESSION`): session capture, changeset/patchset iteration, apply/merge/rebase, streaming APIs, conflict constants and flags.
- Embedded `fts5.h`: `Fts5ExtensionApi`, tokenizer APIs (`fts5_tokenizer`, `fts5_tokenizer_v2`), registration API (`fts5_api`), tokenization flags.

**Dependencies and integration role**
- Heavy use of core SQLite opaque types: `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`, `sqlite3_int64`.
- Many APIs are compile-time optional; downstream Go bindings must match SQLite build flags or symbols are absent.
- Session module depends on preupdate hook semantics; docs explicitly warn about incompatibility with user preupdate hooks on same connection.
- This header is the ABI contract for CGO calls in vendored `go-sqlite3`, enabling optional advanced features without separate system headers.

**Risks / sharp edges**
- Misuse-prone lifecycle rules: many APIs only valid inside callbacks/iterators; violating this is undefined or `SQLITE_MISUSE`.
- Snapshot APIs require strict WAL/autocommit/read-transaction state; snapshot invalidation/checkpoint timing can break assumptions.
- `serialize/deserialze` ownership flags (`FREEONCLOSE`, `NOCOPY`, `RESIZEABLE`) can cause leaks or invalid memory access if misapplied.
- Session/changegroup error paths often leave objects in undefined state after failure.
- FTS5 tokenizer contracts are strict (must implement all methods; callback ordering/flags matter); wrong synonym strategy can cause correctness/perf issues.
- Experimental notes in sessions APIs (`*_v2`, rebasing) imply potential behavior/interface instability across SQLite versions.

**Study notes**
- Treat this chunk as “advanced extension surface” rather than core SQL execution API.
- If auditing feature availability, map each API to its compile-time macro and verify build tags/options in `go-sqlite3`.
- For runtime correctness, focus on transaction-state preconditions, callback-only APIs, and ownership/destructor contracts.
- For performance work, prioritize scanstatus metrics, session streaming chunk size (`SQLITE_SESSION_CONFIG_STRMSIZE`), and FTS5 `detail/columnsize/insttoken` tradeoffs.
