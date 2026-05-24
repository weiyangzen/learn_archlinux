## `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk `00033/00037`)

### Purpose (this chunk)
Implements most of SQLite’s **session/changeset subsystem** runtime pipeline, from capturing row changes (`preupdate_hook`) through serialization (`changeset`/`patchset`), parsing, inversion, application with conflict resolution, changegroup merge/concat, and rebasing.  
The chunk then transitions into the start of **FTS5** amalgamated interfaces (`fts5.h` / `fts5Int.h`).

### Important symbols and configuration
- Session schema/introspection:
  - `sessionTableInfo`, `sessionInitTable`, `sessionReinitTable`
  - Uses `PRAGMA table_xinfo`, tracks hidden columns, PK layout, defaults, implicit rowid PK behavior.
- Change capture:
  - `xPreUpdate`, `sessionPreupdateOneChange`, `sessionFindTable`
  - Hook adapters: `sessionPreupdateHooks`, `sessionDiffHooks`
  - `SessionStat1Ctx` + `sessionStat1Old/New` special-cases `sqlite_stat1.idx` NULL.
- Buffer/serialization helpers:
  - `sessionBufferGrow`, `sessionAppend*` family, `sessionAppendUpdate`, `sessionAppendDelete`, `sessionAppendTableHdr`.
- Changeset generation/export:
  - `sessionGenerateChangeset`, `sqlite3session_changeset[_strm]`, `sqlite3session_patchset[_strm]`.
- Changeset parsing/iteration:
  - `sessionChangesetStart`, `sessionChangesetNext`, `sessionReadRecord`, `sessionChangesetReadTblhdr`.
- Apply/conflict engine:
  - `sessionChangesetApply`, `sessionApplyOneOp`, `sessionApplyOneWithRetry`, `sessionConflictHandler`, `sessionRetryConstraints`.
  - Context structs: `SessionApplyCtx`, `SessionUpdate`.
- Diff/invert/rebase/changegroup:
  - `sqlite3session_diff`, `sessionChangesetInvert`, `sqlite3changegroup_*`, `sqlite3rebaser_*`, `sessionChangeMerge`.
- Runtime knobs:
  - `sqlite3session_object_config` (`SIZE`, `ROWID`)
  - `sqlite3session_config(SQLITE_SESSION_CONFIG_STRMSIZE)` via `sessions_strm_chunk_size`.
- FTS5 interface start:
  - `Fts5ExtensionApi` (versioned extension API), tokenizer APIs (`fts5_tokenizer_v2`, `fts5_api`), token flags/constants, and large internal declarations in `fts5Int.h`.

### Dependencies and integration role
- Tight integration with core SQLite internals/APIs:
  - `sqlite3_preupdate_hook`, `sqlite3_preupdate_old/new/count/depth`
  - statement lifecycle (`prepare/step/reset/finalize`), `sqlite3_value` ops, varint/value encoders.
  - database mutex discipline (`sqlite3_mutex_enter/leave`).
  - transaction boundaries via savepoints (`changeset`, `changeset_apply`, `replace_op`).
  - deferred FK behavior via `PRAGMA defer_foreign_keys`.
- Acts as the bridge between:
  - live DB mutations and on-disk/streamed change blobs,
  - change blobs and deterministic replay/conflict handling,
  - multiple change feeds merged/rebased over shared PK semantics.

### Risks and tricky areas
- High complexity state machine around apply/conflict retry paths (`DATA` vs `CONFLICT`, `REPLACE`, deferred constraints); easy place for behavioral regressions.
- Schema drift handling is nuanced (`sessionReinitTable` + default-value backfill): column adds/PK shape changes can force `SQLITE_SCHEMA`.
- `sqlite_stat1` compatibility path is special and non-obvious (zero-length blob sentinel for NULL `idx`).
- Streaming parser/buffer code is corruption-sensitive; many bounds/varint checks exist, but this is a high-risk area for malformed input handling.
- Patchset vs changeset format differences are pervasive (especially UPDATE/DELETE encoding and PK-only records).

### Study notes
- Recommended reading order:
  1. `sessionTableInfo` / `sessionInitTable`
  2. `xPreUpdate` + `sessionPreupdateOneChange`
  3. `sessionGenerateChangeset` + `sessionAppend*`
  4. `sessionChangesetNext*` / `sessionReadRecord`
  5. `sessionChangesetApply*` conflict paths
  6. `changegroup` and `rebaser` layers
- Keep a quick map of format variants: `changeset` vs `patchset`, and UPDATE old/new record semantics.
- The FTS5 section here is mostly API/type surface setup; implementation logic appears in later chunks/files.
