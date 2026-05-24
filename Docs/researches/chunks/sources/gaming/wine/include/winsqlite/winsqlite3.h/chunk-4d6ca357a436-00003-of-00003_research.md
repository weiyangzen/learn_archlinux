## CHUNK Notes: `sources/gaming/wine/include/winsqlite/winsqlite3.h` (bytes `524288-681310`)

### Purpose
This chunk is the tail of a bundled SQLite public header inside Wine’s `winsqlite` shim. It exposes advanced/optional APIs for query instrumentation, hooks, snapshots, serialization, session/changeset replication, R-Tree extension hooks, and FTS5 extension/tokenizer interfaces.

### Important symbols and configuration gates
- Scan status:
  - `SQLITE_SCANSTAT_*` (`NLOOP`, `NVISIT`, `EST`, `NAME`, `EXPLAIN`, `SELECTID`, `PARENTID`, `NCYCLE`)
  - `sqlite3_stmt_scanstatus()`, `_v2()`, `_reset()`
  - Flag: `SQLITE_SCANSTAT_COMPLEX`
  - Compile gate: `SQLITE_ENABLE_STMT_SCANSTATUS`
- Cache/system/hook utilities:
  - `sqlite3_db_cacheflush()`
  - `sqlite3_system_errno()`
  - Pre-update APIs (`sqlite3_preupdate_hook`, `_old`, `_new`, `_count`, `_depth`, `_blobwrite`)
  - Compile gate: `SQLITE_ENABLE_PREUPDATE_HOOK`
- Snapshot APIs:
  - `sqlite3_snapshot` + `sqlite3_snapshot_get/open/free/cmp/recover`
  - Compile gate: `SQLITE_ENABLE_SNAPSHOT`
  - WAL-mode assumptions are explicit
- Serialize/deserialize:
  - `sqlite3_serialize()`, `sqlite3_deserialize()`
  - Flags: `SQLITE_SERIALIZE_NOCOPY`, `SQLITE_DESERIALIZE_FREEONCLOSE|RESIZEABLE|READONLY`
  - Omission gate: `SQLITE_OMIT_DESERIALIZE`
- C array binding:
  - `sqlite3_carray_bind()`
  - Type flags: `SQLITE_CARRAY_INT32/INT64/DOUBLE/TEXT/BLOB` (+ legacy `CARRAY_*`)
- Platform tweak:
  - `__wasi__` block forces `SQLITE_WASI=1`, disables load extension, sets `SQLITE_THREADSAFE=0` if unset.
- RTree extension interface (`sqlite3rtree.h` inline):
  - Geometry/query callbacks and `sqlite3_rtree_query_info`
  - `SQLITE_RTREE_INT_ONLY` alters `sqlite3_rtree_dbl` type.
- Session/changeset framework (`sqlite3session.h`, gated by `SQLITE_ENABLE_SESSION`):
  - Core objects: `sqlite3_session`, `sqlite3_changeset_iter`, `sqlite3_changegroup`, `sqlite3_rebaser`
  - Session config/object config constants
  - Changeset/patchset create, iterate, merge, apply (`apply`, `apply_v2`, `apply_v3`)
  - Conflict/result constants: `SQLITE_CHANGESET_*`
  - Streaming `*_strm` variants and global session config (`SQLITE_SESSION_CONFIG_STRMSIZE`)
  - Several APIs marked experimental in comments.
- FTS5 extension surface (`fts5.h` inline):
  - `Fts5ExtensionApi` (versioned, `iVersion` currently 4 in struct comment)
  - Custom aux functions, tokenizers (`fts5_tokenizer_v2` and legacy `fts5_tokenizer`)
  - Tokenization/query flags: `FTS5_TOKENIZE_*`, `FTS5_TOKEN_COLOCATED`
  - Registration API `fts5_api` (tokenizers/functions, including v2 tokenizer methods)

### Dependencies and coupling
- Strong dependency on SQLite compile-time feature matrix; many declarations exist only under `#if defined(...)`.
- Session module depends on pre-update hook semantics (documented incompatibility/undefined behavior if both app hook and session try to own preupdate).
- Snapshot APIs depend on WAL mode state and connection transaction state.
- FTS5 interfaces depend on virtual table extension machinery and callback contracts.
- Wine consumers likely include this header to emulate Windows `winsqlite3` API compatibility over SQLite core.

### Integration role in repository
- Acts as an API contract layer, not implementation logic.
- Enables consumers to compile against a wide SQLite surface (including optional subsystems) from a single vendor header.
- Inline inclusion of `sqlite3rtree.h`, `sqlite3session.h`, and `fts5.h` indicates this file is a monolithic amalgamated SDK header.

### Risks and sharp edges
- Many “undefined behavior if misused” contracts (wrong callback context, wrong iterator state, illegal flag combinations, invalid indices).
- Feature-gated APIs may compile out depending on build flags; callers need robust `#ifdef`/runtime feature handling.
- Snapshot/deserialize/WAL interactions are subtle; misuse can cause runtime errors like `SQLITE_ERROR_SNAPSHOT`/`SQLITE_CANTOPEN`.
- Session apply/merge/rebase APIs are complex; conflict handler return values must be exact or risk rollback/`SQLITE_MISUSE`.
- Streaming APIs reduce memory pressure but increase callback correctness burden and error-propagation complexity.
- WASI block modifies threading and extension assumptions; portability behavior differs from default builds.

### Study notes
- Treat this chunk as API semantics documentation; implementation behavior must be verified in SQLite source/tests for edge cases.
- For learning path:
  1. Read session lifecycle first (`create -> attach -> changeset/patchset -> apply/conflict`).
  2. Then study changegroup/rebaser for distributed sync workflows.
  3. Separately map FTS5 extension callbacks and tokenizer contracts.
- When building wrappers, encode compile-time gates and callback-state preconditions explicitly to avoid UB.
