## Chunk: `sqlite3-binding.h` (bytes 524288-671937)

### Purpose
This tail section defines advanced SQLite C APIs exposed through the vendored amalgamation header: pre-update hooks, snapshots, serialize/deserialize, carray binding, R-Tree callbacks, Session/Changeset/Rebase APIs, and FTS5 extension/tokenizer interfaces.

### Important symbols and configuration gates
- `SQLITE_ENABLE_PREUPDATE_HOOK`: enables `sqlite3_preupdate_hook()` and related `sqlite3_preupdate_*()` inspectors.
- `SQLITE_ENABLE_SNAPSHOT`: enables snapshot lifecycle APIs (`sqlite3_snapshot_get/open/free/cmp/recover`) for WAL history reads.
- `SQLITE_OMIT_DESERIALIZE`: removes `sqlite3_serialize()`/`sqlite3_deserialize()` support.
- `SQLITE_ENABLE_SESSION`: enables `sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*` and streaming `_strm` variants.
- `SQLITE_RTREE_INT_ONLY`: changes `sqlite3_rtree_dbl` from `double` to `sqlite3_int64`.
- `__wasi__` block: forces `SQLITE_WASI=1`, disables loadable extensions, sets `SQLITE_THREADSAFE=0` if unset.
- FTS5 APIs: `Fts5ExtensionApi`, `fts5_tokenizer_v2`, legacy `fts5_tokenizer`, and flags like `FTS5_TOKENIZE_*`, `FTS5_TOKEN_COLOCATED`.

### Dependencies and coupling
- Heavy reliance on core SQLite opaque types: `sqlite3`, `sqlite3_stmt`, `sqlite3_value`, `sqlite3_context`.
- Session module is tightly coupled to preupdate hooks; docs explicitly warn combined use with app-managed preupdate hooks is undefined.
- Snapshot APIs depend on WAL-mode semantics and transaction state.
- Changeset/apply APIs depend on callback contracts (`xFilter`, `xConflict`) and strict conflict return values.
- FTS5 extension surface depends on virtual table/module behavior and tokenizer callback correctness.

### Integration role in this repository
As a vendored `go-sqlite3` header, this is the ABI contract for C symbols the Go binding may compile against. Compile-time defines determine which SQLite features are available to higher layers (including container tooling paths that indirectly use SQLite via Go dependencies).

### Risks and sharp edges
- Many APIs document undefined behavior on misuse (wrong callback context, invalid iterator state, wrong operation type, bad arg ranges).
- Memory ownership is error-prone (`sqlite3_free` responsibility, `FREEONCLOSE`/destructor callbacks, snapshot free requirements).
- Session/changegroup state can become undefined after certain errors (`SQLITE_SCHEMA`, corrupt input, mixed patchset/changeset use).
- Snapshot correctness is fragile around checkpoints/WAL lifecycle; stale snapshots can fail with `SQLITE_ERROR_SNAPSHOT`.
- WASI/thread/load-extension compile-time overrides can silently change runtime capability/security posture.

### Study notes
- Treat this chunk as API contract docs, not implementation logic.
- For practical use, map each feature to its required compile flag first.
- Build a quick matrix: feature family → required macro → key lifecycle API → ownership rules.
- Pay special attention to callback legality windows and conflict-resolution return codes; most correctness failures here are contract violations, not syntax issues.
