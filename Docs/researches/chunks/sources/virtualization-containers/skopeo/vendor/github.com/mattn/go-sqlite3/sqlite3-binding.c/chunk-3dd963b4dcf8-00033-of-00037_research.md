## `sources/virtualization-containers/skopeo/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `3dd963b4dcf8-00033-of-00037`)

### Purpose
This chunk is the core of SQLite **session/changeset machinery** (`sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*`) and then transitions into the start of **FTS5 public/internal headers**.  
It handles:
- capturing table changes via preupdate hooks,
- serializing/deserializing changesets/patchsets (including streaming),
- applying/inverting/concatenating/rebasing changesets with conflict handling,
- initializing changegroup operations and schema-aware merging,
- beginning FTS5 extension/tokenizer API declarations.

### Important symbols and configuration
- Change capture and merge helpers: `sessionMergeValue`, `sessionMergeUpdate`, `sessionPreupdateEqual`, `sessionGrowHash`.
- Table/schema introspection: `sessionTableInfo`, `sessionInitTable`, `sessionReinitTable`, `sessionUpdateChanges`.
- Hook plumbing: `xPreUpdate`, `sessionPreupdateHooks`, `sessionDiffHooks`, `sessionStat1*`.
- Changeset generation/output: `sessionGenerateChangeset`, `sessionAppendUpdate`, `sessionAppendDelete`, `sessionAppendTableHdr`.
- Iterator/read path: `sessionChangesetStart`, `sessionChangesetNext*`, `sessionReadRecord`, `sessionChangesetReadTblhdr`.
- Apply/conflict path: `sessionChangesetApply`, `sessionApplyOneOp`, `sessionConflictHandler`, `sessionRetryConstraints`.
- Rebase/invert/group: `sessionChangesetInvert`, `sessionRebase`, `sessionChangeMerge`, `sessionChangesetToHash`.
- Public APIs exposed in this chunk: `sqlite3session_*`, `sqlite3changeset_*`, `sqlite3changegroup_*`, `sqlite3rebaser_*`.
- Config flags/constants appearing here:
  - session object config: `SQLITE_SESSION_OBJCONFIG_SIZE`, `SQLITE_SESSION_OBJCONFIG_ROWID`
  - apply flags: `SQLITE_CHANGESETAPPLY_*`
  - stream chunking: `sessions_strm_chunk_size`, `SQLITE_SESSION_CONFIG_STRMSIZE`
  - opcodes: `SQLITE_INSERT`, `SQLITE_UPDATE`, `SQLITE_DELETE`
  - special table handling: `sqlite_stat1`, `SESSIONS_ROWID`
- FTS5 header start introduces:
  - `Fts5ExtensionApi`, `fts5_api`, `fts5_tokenizer_v2`,
  - tokenizer/query flags (`FTS5_TOKENIZE_*`, `FTS5_TOKEN_COLOCATED`),
  - many internal FTS5 constants/types (`FTS5_MAX_TOKEN_SIZE`, `FTS5Config`, `Fts5Buffer`, etc.).

### Dependencies
- Heavy use of SQLite core internals/APIs: `sqlite3_prepare_v2`, `sqlite3_step/reset/finalize`, `sqlite3_preupdate_*`, `sqlite3_value_*`, mutex APIs, `sqlite3_exec`, memory allocators.
- Relies on session-specific helpers defined elsewhere in amalgamation (e.g., `sessionSerialLen`, `sessionVarint*`, `sessionSerializeValue`, `sessionChangeHash/Equal`).
- Uses dynamic SQL generation via `sqlite3_mprintf` and quoted identifiers for table/column-safe statement construction.

### Integration role
- This is the transactional replication/diff layer for SQLite sessions:
  - records local row changes,
  - emits portable change blobs,
  - reapplies changes with conflict callbacks,
  - supports streaming and rebase workflows for sync pipelines.
- Transition to FTS5 section indicates this file is an amalgamated vendor C source combining multiple SQLite subsystems in one compile unit.

### Risks and edge cases
- High complexity state machine across change formats (changeset vs patchset, invert, rebase, deferred constraints).
- Subtle schema-drift behavior (`sessionReinitTable`, default-value backfill) can produce `SQLITE_SCHEMA` or altered matching semantics.
- Conflict resolution depends on callback correctness; invalid return values map to `SQLITE_MISUSE`/abort paths.
- Memory pressure paths are frequent; many guarded OOM branches, but correctness depends on consistent `rc` propagation.
- Stream decoding is corruption-sensitive; malformed varints/record lengths trigger `SQLITE_CORRUPT_BKPT`.
- Special-case `sqlite_stat1` NULL/empty-blob mapping is non-obvious and can surprise consumers.

### Study notes
- Trace one end-to-end path: `xPreUpdate` → hash capture (`sessionPreupdateOneChange`) → `sessionGenerateChangeset` → `sqlite3changeset_apply_v2`.
- Keep format distinctions explicit while reading:
  - changeset UPDATE has old+new records,
  - patchset UPDATE primarily carries changed/new info with PK semantics.
- Pay attention to places that intentionally ignore “non-fatal OOM” for performance-only optimizations (e.g., hash growth).
