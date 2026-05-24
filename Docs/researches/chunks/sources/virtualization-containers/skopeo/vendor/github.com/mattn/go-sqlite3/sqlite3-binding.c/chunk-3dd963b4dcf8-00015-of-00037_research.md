## Chunk Notes: `sqlite3-binding.c` (bytes `3670016-3932160`)

### Purpose in this chunk
This segment is the heart of SQLite’s VDBE execution engine plus the start of incremental BLOB I/O and sorter internals. It covers:
- Row decoding/encoding (`OP_Column`, `OP_MakeRecord`)
- Type enforcement/affinity (`OP_TypeCheck`, `OP_Affinity`)
- Cursor/seek/scan primitives (`OP_Open*`, `OP_Seek*`, `OP_Next/Prev`, `OP_Found/NotFound`, `OP_DeferredSeek`)
- Transaction/schema control (`OP_Savepoint`, `OP_AutoCommit`, `OP_Transaction`, `OP_SetCookie`, `OP_ParseSchema`)
- DML/index ops (`OP_Insert`, `OP_Delete`, `OP_IdxInsert`, `OP_IdxDelete`)
- Virtual table opcodes (`OP_V*`)
- Aggregate/function execution (`OP_AggStep*`, `OP_AggFinal`, `OP_Function`, `OP_PureFunc`)
- Error/abort path (`abort_due_to_error`, `too_big`, `no_mem`)
- `vdbeblob.c` entry (`Incrblob`, `sqlite3_blob_open/read/write/reopen`)
- `vdbesort.c` setup (`VdbeSorter`, PMA readers/writers, merge model)

### Important symbols and configuration
- Core VM data types: `VdbeCursor`, `Mem`, `UnpackedRecord`, `BtreePayload`.
- Record format logic: serial types (`0..11`, `>=12`), varint headers, `aOffset[]`, `aType[]`.
- Cursor classes: `CURTYPE_BTREE`, `CURTYPE_PSEUDO`, `CURTYPE_SORTER`, `CURTYPE_VTAB`.
- Compile-time feature gates seen throughout:
  - `SQLITE_ENABLE_NULL_TRIM`
  - `SQLITE_ENABLE_PREUPDATE_HOOK`
  - `SQLITE_OMIT_*` blocks (VIRTUALTABLE, INCRBLOB, WAL, TRIGGER, AUTOINCREMENT, etc.)
  - `SQLITE_ENABLE_CURSOR_HINTS`, `SQLITE_DEBUG`
- Behavioral flags with high impact:
  - Opcode flags (`OPFLAG_*`: `USESEEKRESULT`, `SEEKEQ`, `FORDELETE`, `P2ISREG`, `SAVEPOSITION`, `ISUPDATE`, etc.)
  - Btree flags (`BTREE_*`) and pager journal modes.

### Dependencies
- B-tree layer heavily used: `sqlite3Btree*` APIs for cursor movement, payload fetch, insert/delete, transactions, savepoints, metadata.
- VDBE memory/runtime helpers: `sqlite3VdbeMem*`, `applyAffinity`, `sqlite3VdbeSerialGet`, `sqlite3VdbeRecordCompareWithSkip`.
- Schema/parse subsystems: `sqlite3Init*`, `sqlite3Reset*Schema*`, `sqlite3LocateTable`.
- Virtual table module callbacks: `xOpen/xFilter/xNext/xColumn/xUpdate/xIntegrity/...`.
- Pager/WAL/journal mode machinery.
- Mutex and error plumbing via `sqlite3_mutex_enter`, `sqlite3ApiExit`, `sqlite3ErrorWithMsg`.

### Integration role
This chunk is the execution-path glue between SQL bytecode and storage engines:
- Converts logical SQL operations into low-level B-tree cursor actions.
- Enforces typing and strict-table semantics at runtime.
- Maintains transaction/savepoint semantics and statement invalidation on schema changes.
- Exposes extension points (virtual tables, user functions, hooks).
- Bridges high-level incremental blob API to a small VDBE program and borrowed cursor.
- Initializes external merge-sort infrastructure for large ORDER BY / CREATE INDEX workloads.

### Risks and tricky areas
- `OP_Column` has deliberate tolerance of malformed headers (historical behavior, possible bounded overread on corrupt pages); correctness depends on many invariants.
- Numerous fast-path assumptions and flag-dependent branches; misuse of opcode flags can cause subtle mispositioning or stale cache issues.
- Error handling is centralized and stateful (`abort_due_to_error`), so missed state resets can cascade.
- Schema-cookie/generation checks can expire statements mid-execution.
- Incremental blob handles can become invalid (`SQLITE_ABORT`) when underlying statement/cursor state changes.
- Sorter code introduces threading, temp files, and merge-state complexity; careful around PMA boundaries and memory limits.

### Study notes
- Read opcode families in groups: record (`Column/MakeRecord`), seek (`Seek*/Idx*`), DML (`Insert/Delete/Idx*`), txn/schema (`Transaction/Savepoint/SetCookie/ParseSchema`), vtab (`V*`).
- Track cursor state fields across opcodes: `nullRow`, `deferredMoveto`, `seekResult`, `cacheStatus`, `movetoTarget`.
- For blob API, follow: `sqlite3_blob_open` -> generated mini-VDBE program -> `blobSeekToRow` -> `blobReadWrite`.
- For sorter, focus on PMA lifecycle and `MergeEngine` tree semantics before diving into thread paths.
