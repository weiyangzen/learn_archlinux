## `sources/desktop/qtbase/src/3rdparty/sqlite/sqlite3.c` (chunk `...00033/00037`)
### Purpose
This chunk is the core of SQLite’s **session/changeset subsystem** plus the start of **FTS5 API definitions**.  
It covers:
- recording row changes via preupdate hooks,
- serializing/deserializing changesets/patchsets (including streaming),
- applying changes with conflict resolution and optional rebase output,
- changegroup concat/merge logic,
- rebaser configuration and rebase execution,
- then transitions into FTS5 public/internal interface declarations.

### Important symbols and configuration
- Change merge/record helpers: `sessionMergeRecord`, `sessionMergeValue`, `sessionMergeUpdate`.
- Schema/table metadata: `sessionTableInfo`, `sessionInitTable`, `sessionReinitTable`, `sessionUpdateChanges`.
- Session capture path: `xPreUpdate` → `sessionPreupdateOneChange`.
- Session object lifecycle/API:  
  `sqlite3session_create/delete/attach/enable/indirect/isempty/object_config`.
- Output generation: `sessionGenerateChangeset`, `sqlite3session_changeset/patchset` (+ `_strm` variants).
- Iterator/read path: `sessionChangesetStart`, `sessionChangesetNext`, `sessionReadRecord`, `sqlite3changeset_old/new/op/pk/...`.
- Transform/apply: `sessionChangesetInvert`, `sessionChangesetApply`, `sessionConflictHandler`, `sessionApplyOneWithRetry`.
- Changegroup/rebase:  
  `sqlite3changegroup_*`, `sessionChangeMerge`, `sqlite3rebaser_*`, `sessionRebase`.
- Global config knob: `sqlite3session_config(SQLITE_SESSION_CONFIG_STRMSIZE)` controls `sessions_strm_chunk_size`.
- Notable flags/options:
  - session object config: `SQLITE_SESSION_OBJCONFIG_SIZE`, `...ROWID`
  - apply flags: `SQLITE_CHANGESETAPPLY_*` (invert, ignore-noop, FK no-action, no-savepoint)
  - iterator start flag: `SQLITE_CHANGESETSTART_INVERT`.

### Dependencies and interactions
- Tight coupling to SQLite core APIs:
  - preupdate hooks (`sqlite3_preupdate_*`),
  - `sqlite3_value` serialization,
  - SQL prepare/step/reset/finalize,
  - savepoints and `PRAGMA defer_foreign_keys`.
- Uses internal session structs (`SessionTable`, `SessionChange`, `SessionBuffer`, `SessionInput`, `SessionApplyCtx`) and hash-based row-key indexing (`sessionChangeHash`, `sessionChangeEqual`).
- Special-case integration for `sqlite_stat1` to normalize `idx=NULL` handling via zero-length blob wrapper hooks (`sessionStat1*`).
- End of chunk begins FTS5 interfaces (`fts5_api`, `Fts5ExtensionApi`, tokenizer v1/v2 contracts, config constants), not implementation yet.

### Integration role
This code is the **engine room** for all public `sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, and `sqlite3rebaser_*` APIs. It bridges:
1. change capture from live DB operations,
2. on-wire binary format generation/parsing,
3. deterministic conflict-aware apply,
4. higher-level merge/rebase workflows.

### Risks and edge cases
- Memory/size pressure: many dynamic buffers and record growth paths; guarded by `SQLITE_NOMEM`, but stress paths are numerous.
- Corruption hardening: iterator and record readers include bounds checks (`sessionVarintGetSafe`, column-count caps) but malformed inputs remain high-risk surface.
- Schema drift handling is complex (`sessionReinitTable` + default backfill); mismatch cases can degrade to `SQLITE_SCHEMA`.
- Conflict semantics are subtle (DATA vs NOTFOUND vs CONFLICT vs CONSTRAINT, retry/replace loops, deferred constraints).
- `sqlite_stat1` has custom behavior that differs from normal PK tables; easy source of special-case regressions.
- One suspicious allocation expression in `sessionUpdateFind`:
  `int nByte = sizeof(SessionUpdate) * nU32*sizeof(u32);`
  appears larger-than-needed by multiplication precedence; likely safe over-allocation but worth verification against upstream intent.

### Study notes
- Read in this order for comprehension:
  1. capture path (`xPreUpdate` / `sessionPreupdateOneChange`),
  2. serialization format writers (`sessionAppend*`, `sessionAppendUpdate/Delete`),
  3. iterator/parser (`sessionChangesetNextOne`, `sessionReadRecord`),
  4. apply/conflict engine (`sessionApplyOneOp`, `sessionConflictHandler`, `sessionChangesetApply`),
  5. merge/rebase (`sessionChangeMerge`, `sessionRebase`).
- Track changeset vs patchset differences carefully (record shapes differ for UPDATE/DELETE).
- Chunk ends mid-FTS5 internal headers; treat FTS5 part here as API/contract surface, not behavior implementation yet.
