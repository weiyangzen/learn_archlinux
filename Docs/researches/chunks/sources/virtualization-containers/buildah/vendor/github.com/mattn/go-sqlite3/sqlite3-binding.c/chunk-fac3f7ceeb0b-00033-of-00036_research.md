## CHUNK Notes — `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (bytes `8388608-8650752`)

### Purpose
This chunk spans two major SQLite subsystems inside the amalgamation:

1. **Session extension tail** (`sqlite3session.c`): parsing, iterating, inverting, applying, concatenating, and rebasing changesets/patchsets.
2. **FTS5 start** (`fts5.c`): public extension/tokenizer APIs, internal FTS5 interface declarations, generated parser tables, and built-in auxiliary functions (`snippet`, `highlight`, `bm25`, `fts5_get_locale`), plus early buffer utilities.

### Important symbols and configuration
- Session iterator/parsing path:
  - `sessionReadRecord`, `sessionChangesetBufferTblhdr`, `sessionChangesetBufferRecord`, `sessionChangesetReadTblhdr`
  - `sessionChangesetNextOne`, `sessionChangesetNext`
  - Public accessors: `sqlite3changeset_next/op/pk/old/new/conflict/fk_conflicts/finalize`
- Changeset transforms:
  - `sessionChangesetInvert`, `sqlite3changeset_invert`, `sqlite3changeset_invert_strm`
- Apply engine:
  - `SessionApplyCtx` (prepared statements, PK metadata, deferred constraints, rebase buffer, flags)
  - `sessionUpdateFind` (+ `SESSION_UPDATE_CACHE_SZ`), `sessionDeleteRow`, `sessionSelectRow`, `sessionInsertRow`, `sessionStat1Sql`
  - `sessionConflictHandler`, `sessionApplyOneOp`, `sessionApplyOneWithRetry`, `sessionRetryConstraints`, `sessionChangesetApply`
  - API wrappers: `sqlite3changeset_apply*` and `*_strm*`
- Changegroup/rebaser:
  - `sqlite3_changegroup`, `sessionChangeMerge`, `sessionChangesetToHash`, `sessionChangegroupOutput`
  - APIs: `sqlite3changegroup_*`, `sqlite3changeset_concat*`
  - Rebase path: `sqlite3_rebaser`, `sessionRebase`, `sqlite3rebaser_*`
- Session global config:
  - `sqlite3session_config(SQLITE_SESSION_CONFIG_STRMSIZE)`
- Compile guards in this span:
  - End of `#if defined(SQLITE_ENABLE_SESSION) && defined(SQLITE_ENABLE_PREUPDATE_HOOK)`
  - Start of FTS5 under `#if !defined(SQLITE_CORE) || defined(SQLITE_ENABLE_FTS5)`

### Dependencies
- Heavy reliance on SQLite core APIs: statement prep/bind/step/reset, value objects, memory allocators, mutex/savepoint/pragma execution.
- Session code depends on internal serialization helpers (`sessionVarintGet`, `sessionAppendValue`, `sessionInputBuffer`, etc.) defined elsewhere in amalgamation.
- FTS5 aux/ranking logic depends on `Fts5ExtensionApi` callbacks (`xInst*`, `xTokenize_v2`, `xColumnLocale`, etc.).
- `bm25` uses `<math.h>` (`log`).

### Integration role
- This is core vendored DB behavior for `go-sqlite3` in Buildah’s dependency tree.
- Session code enables replication/sync-style workflows (changeset capture/apply/rebase/merge) and conflict resolution semantics.
- FTS5 code establishes full-text extension ABI, parser, tokenizer contracts, and built-in ranking/snippet UX functions used by FTS queries.

### Risks / maintenance hotspots
- **Untrusted input parsing:** many `SQLITE_CORRUPT_BKPT` checks exist, but the iterator/record decoding path is complex and security-sensitive.
- **Conflict logic complexity:** deferred constraints, retry modes (`REPLACE`, `OMIT`, `ABORT`), invert mode, and patchset-vs-changeset branches are easy to regress.
- **Dynamic SQL generation:** correctness depends on identifier quoting helpers (`sessionAppendIdent`) and careful bind ordering.
- **Memory ownership churn:** frequent allocate/free/reset around `sqlite3_value*`, iterator buffers, cached update statements; high leak/UAF regression risk in edits.
- **FTS5 parser/aux coupling:** generated parser tables + callback-heavy aux functions are performance-sensitive and hard to modify safely.
- **Notable oddity to review during audits:** allocation formula in `sessionUpdateFind` (`sizeof(SessionUpdate) * nU32*sizeof(u32)`) is non-obvious and deserves verification before refactors.

### Study notes
- Treat session apply flow as a state machine: `next -> bind/step -> detect conflict -> handler -> optional retry/rebase`.
- Track the three data forms distinctly: **changeset**, **patchset**, **rebase buffer**.
- For FTS5, separate layers mentally: public ABI (`fts5.h`), internal contracts (`fts5Int.h`), parser (`fts5parse`), then aux implementations (`highlight/snippet/bm25`).
