### `sources/virtualization-containers/buildah/vendor/github.com/mattn/go-sqlite3/sqlite3-binding.c` (chunk `chunk-fac3f7ceeb0b-00015-of-00036`)

**Purpose in this chunk**
- Continues the SQLite VDBE opcode execution loop (`vdbe.c`) for core cursor, seek, insert/delete, schema, virtual table, trigger, FK, aggregate, journal/WAL, and control-flow opcodes.
- Includes VDBE global error-exit path (`abort_due_to_error`, `vdbe_return`) and transitions into two subsystems:
  - `vdbeblob.c`: incremental BLOB API (`sqlite3_blob_*`)
  - `vdbesort.c`: external/multithreaded sorter internals (`VdbeSorter`, PMA merge pipeline)

**Important symbols/configuration**
- Opcode handlers: `OP_OpenRead/OpenWrite/ReopenIdx`, `OP_Seek*`, `OP_Found/NotFound/NoConflict/IfNoHope`, `OP_Insert/Delete/IdxInsert/IdxDelete`, `OP_DeferredSeek/FinishSeek`, `OP_ParseSchema`, `OP_Program/Param`, `OP_V*` (virtual table family), `OP_AggStep/AggFinal`, `OP_Filter/Add`.
- Cursor/state invariants are enforced with heavy `assert()` usage (`CURTYPE_*`, `nullRow`, `deferredMoveto`, `seekOp`, `seekResult`, cache invalidation).
- Compile-time feature gates are everywhere (`SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_DEBUG`, `SQLITE_MAX_WORKER_THREADS`, `SQLITE_MAX_MMAP_SIZE`), meaning behavior/available opcodes vary by build.
- Sorter constants/structures introduced:
  - `SORTER_MAX_MERGE_COUNT`, `SQLITE_MAX_PMASZ`
  - `SorterFile`, `SorterList`, `MergeEngine`, `SortSubtask`, `VdbeSorter`, `PmaReader`, `IncrMerger`, `PmaWriter`.

**Dependencies**
- Tight coupling to SQLite internals: B-Tree layer (`sqlite3Btree*`), pager/WAL, VFS I/O, VDBE memory/register system (`Mem`, `VdbeCursor`, `VdbeFrame`), schema/cache machinery, and virtual table module callbacks (`xOpen/xFilter/xColumn/xNext/xUpdate/...`).
- Sorter depends on temp-file APIs and optional threading primitives (`sqlite3ThreadCreate/Join`).
- Blob API depends on a synthesized VDBE program plus borrowed BT cursor lifecycle.

**Integration role**
- This chunk is central runtime machinery: query execution correctness, DML effects, hooks/counters, and transactional side effects all route through these opcode cases.
- `vdbeblob.c` exposes incremental BLOB read/write by reusing VDBE transactional/locking semantics rather than bypassing engine internals.
- `vdbesort.c` provides scalable ORDER BY / CREATE INDEX sorting (in-memory when small, PMA external merge when large, optional background workers).

**Risks / sharp edges**
- Opcode sequencing assumptions are strict (many comments/asserts rely on exact predecessor ops); planner/codegen regressions can break invariants.
- State-heavy error paths (`abort_due_to_error`) must preserve schema reset, statement invalidation, and mutex/lock release correctness.
- Incremental BLOB handle invalidation is intentional but easy to misuse: once statement/cursor is finalized/aborted, later blob ops return `SQLITE_ABORT`.
- Sorter threading and PMA merge logic are concurrency-sensitive; incorrect join/swap/error propagation could cause stalls or corruption.
- Many optimizations are “correctness-preserving hints” only if flags are set correctly (`OPFLAG_USESEEKRESULT`, `BTREE_SEEK_EQ`, seek-hit/IN early-out).

**Study notes**
- Read opcode families together (open/seek/scan/mutate) rather than one-by-one.
- Track `VdbeCursor` fields (`nullRow`, `deferredMoveto`, `seekOp`, `seekResult`) across handlers; most subtle behavior lives there.
- For sorter, follow lifecycle: `Init -> Write -> Flush/PMA -> Rewind -> Next/Rowkey`.
- For blob API, focus on `blobSeekToRow()` and the mini VDBE program it drives (`OP_NotExists`, `OP_Column`, `OP_ResultRow`).
