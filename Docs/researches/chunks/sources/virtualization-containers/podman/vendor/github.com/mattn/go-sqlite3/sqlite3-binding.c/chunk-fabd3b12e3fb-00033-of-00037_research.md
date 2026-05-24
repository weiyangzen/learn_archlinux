### File: `sources/virtualization-containers/podman/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `fabd3b12e3fb-00033-of-00037`)

**Purpose in this chunk**
- Implements the core of SQLite session/change tracking: row-change capture (preupdate hook), changeset/patchset generation, streaming I/O, apply/conflict handling, inversion, concat/changegroup, and rebase logic.
- Ends the `sqlite3session.c` amalgamated section and begins `fts5.c` with public/internal FTS5 API/type declarations.

**Important symbols and configuration**
- Change merge/build helpers: `sessionMergeValue`, `sessionMergeUpdate`, `sessionAppendUpdate`, `sessionAppendDelete`, `sessionAppendTableHdr`.
- Session table/schema management: `sessionTableInfo`, `sessionInitTable`, `sessionReinitTable`, `sessionUpdateChanges`.
- Preupdate capture path: `xPreUpdate`, `sessionPreupdateOneChange`, `sessionPreupdateEqual`, `sessionGrowHash`.
- Diff path: `sqlite3session_diff`, `sessionDiffFindNew`, `sessionDiffFindModified`, `sessionDiffHooks`.
- Serialization/iteration: `sessionChangesetStart`, `sessionChangesetNext`, `sessionReadRecord`, `sessionChangesetReadTblhdr`.
- Apply/conflict engine: `sessionChangesetApply`, `sessionApplyOneWithRetry`, `sessionConflictHandler`, `sessionRetryConstraints`.
- Rebase/changegroup: `sessionChangeMerge`, `sessionChangesetToHash`, `sessionRebase`, `sqlite3changegroup_*`, `sqlite3rebaser_*`.
- Runtime/session options: `sqlite3session_object_config` (`SIZE`, `ROWID`), `sqlite3session_config` (`STRMSIZE`), apply flags (`INVERT`, `IGNORENOOP`, `NOSAVEPOINT`, `FKNOACTION`).
- Compile guards: `SQLITE_ENABLE_SESSION && SQLITE_ENABLE_PREUPDATE_HOOK`; then FTS5 guarded by `!defined(SQLITE_CORE) || defined(SQLITE_ENABLE_FTS5)`.

**Dependencies**
- Heavy reliance on SQLite internals/APIs: preupdate hooks, `sqlite3_value*`, prepared statements, varints/serialization helpers, savepoints, mutex/db status.
- Uses custom session structs (`sqlite3_session`, `SessionTable`, `SessionChange`, `SessionBuffer`, `SessionInput`, `sqlite3_changeset_iter`).
- FTS5 section introduces extension/tokenizer interfaces (`Fts5ExtensionApi`, `fts5_api`, `fts5_tokenizer_v2`) and internal config/index/storage declarations.

**Integration role**
- This is vendor-amalgamated SQLite C in `go-sqlite3`; these exported C APIs (`sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*`) are the underlying engine for session/change tracking features exposed by higher layers.
- Transition into FTS5 declarations indicates this file bundles multiple SQLite subsystems in one compilation unit.

**Risks / sharp edges**
- Complex stateful conflict/apply behavior (retry/replace/deferred constraints/rebase) is easy to misuse from callers.
- Numerous OOM/corrupt-input branches; correctness depends on careful propagation/reset/finalize paths.
- Schema drift handling is strict; mismatches can yield `SQLITE_SCHEMA` or silent table-skip behavior in filtered paths.
- `sqlite_stat1` special-casing (NULL `idx` normalization) is subtle and can surprise if assumptions differ.
- Streaming parsers (`sessionInputBuffer`, table-header/record buffering) must defend against malformed varints and large sizes.

**Study notes**
- Best way to understand flow:  
  `xPreUpdate` capture → per-table hash (`SessionChange`) → `sessionGenerateChangeset` emit → iterator (`sessionChangesetNext`) parse → `sessionChangesetApply` replay/conflict resolution.
- For merge semantics, focus on `sessionChangeMerge` operation matrix and `sessionMergeUpdate`.
- For apply correctness, trace `sessionSeekToRow` + `sessionConflictHandler` + `sessionApplyOneWithRetry`.
- FTS5 content here is mostly interface scaffolding; implementation behavior is in later `fts5_*` sections.
