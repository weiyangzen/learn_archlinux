## `sources/gaming/wine/libs/sqlite3/sqlite3.c` (chunk `0705c8edb70c-00015-of-00037`)

### Purpose (this chunk)
Core of SQLite VDBE execution loop for data access/manipulation opcodes, then transitions into incremental BLOB I/O (`vdbeblob.c`) and sorter internals (`vdbesort.c`).

### Important symbols and configuration
- **Row decode/encode path**
  - `OP_Column`: decodes record headers/payload, handles overflow pages, default values, null-row/pseudo-cursor behavior, corruption checks.
  - `OP_MakeRecord`: builds SQLite record format (serial types, varint header, payload, `MEM_Zero`/`IntReal` handling).
- **Type enforcement**
  - `OP_TypeCheck` (STRICT tables), `OP_Affinity`.
- **Transaction/control**
  - `OP_Savepoint`, `OP_AutoCommit`, `OP_Transaction`, `OP_ReadCookie`/`OP_SetCookie`.
- **Cursor lifecycle and navigation**
  - `OP_OpenRead/OpenWrite/ReopenIdx/OpenEphemeral/SorterOpen/OpenPseudo/Close`.
  - Seek family: `OP_Seek*`, `OP_Found/NotFound/NoConflict/IfNoHope`, `OP_Idx*`, `OP_Next/Prev/Rewind/Last`.
- **Write path**
  - `OP_Insert`, `OP_Delete`, `OP_IdxInsert`, `OP_IdxDelete`, `OP_NewRowid`.
- **Schema/meta/maintenance**
  - `OP_ParseSchema`, `OP_Drop*`, `OP_IntegrityCk`, `OP_Checkpoint`, `OP_JournalMode`, `OP_Vacuum`, `OP_IncrVacuum`, `OP_Expire`.
- **Extensibility**
  - Trigger opcodes (`OP_Program`, `OP_Param`), virtual table opcodes (`OP_V*`), function opcodes (`OP_Function`, `OP_PureFunc`, aggregate opcodes).
- **Feature flags in this slice**
  - Heavy conditional code under `SQLITE_OMIT_*`, `SQLITE_ENABLE_*`, `SQLITE_DEBUG`, `SQLITE_OMIT_WAL`, `SQLITE_ENABLE_COLUMN_USED_MASK`, etc.

### Dependencies
- B-tree/pager APIs (`sqlite3Btree*`, `sqlite3Pager*`), VDBE memory/register APIs (`sqlite3VdbeMem*`), schema/parser/execution (`sqlite3_exec`, `sqlite3Init*`), vtab module callbacks (`xOpen/xFilter/xColumn/xUpdate/...`), hooks (`update`, `preupdate`), WAL/checkpoint, mutex and thread primitives.

### Integration role
- This is the **execution heart** between SQL plans and storage engine operations.
- `vdbeblob.c` bridges SQL VM and direct incremental blob reads/writes by running a tiny VDBE program and borrowing a cursor.
- `vdbesort.c` starts the external sort subsystem interface/structures used by ORDER BY and CREATE INDEX when in-memory sort is insufficient.

### Risks and sharp edges
- **State-heavy cursor invariants**: deferred moveto, cache invalidation, null-row semantics; fragile if opcode sequencing assumptions break.
- **Corruption tolerance quirks**: historical acceptance paths (e.g., header-length edge cases) include bounded overreads.
- **Concurrency/transaction complexity**: savepoint/autocommit/WAL mode transitions plus active VM constraints can return `BUSY/LOCKED`.
- **Hook side-effects**: update/preupdate/vtab callbacks alter behavior and error paths.
- **Incremental blob invalidation**: statement finalization invalidates handles; subsequent blob ops return `SQLITE_ABORT`.
- **Sorter complexity**: PMA spill/merge and optional threading increase correctness/perf debugging burden.

### Study notes
- Read opcodes by workflow:  
  1. **open/seek** (`Open*`, `Seek*`)  
  2. **read/write rows** (`Column`, `RowData`, `Insert/Delete`)  
  3. **loop control** (`Next/Prev/Rewind/Last`)  
  4. **tx/schema/meta**  
- Track key structs across this chunk: `VdbeCursor`, `Mem`, `UnpackedRecord`, `Incrblob`, `VdbeSorter`/`SortSubtask`/`PmaReader`.
- For debugging, focus on shared labels and exits: `abort_due_to_error`, `too_big`, `no_mem`, `vdbe_return`.
