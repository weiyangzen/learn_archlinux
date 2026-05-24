## Chunk `chunk-fac3f7ceeb0b-00032-of-00036` notes (`sqlite3-binding.c`)

### Purpose in this chunk
This slice is the handoff between several major SQLite extension subsystems compiled into the amalgamation file:

- Tail of **RBU** (`sqlite3rbu.c`): resumable bulk update/vacuum engine + custom VFS shim.
- Full **dbstat** virtual table (`dbstat.c`): page-level storage introspection.
- Full **sqlite_dbpage** virtual table (`dbpage.c`): raw page read/write interface.
- Full **carray** virtual table (`carray.c`): expose C arrays as table-valued input.
- Start of **session/changeset** engine (`sqlite3session.c`): capture/serialize row changes.

### Important symbols and configuration gates
- RBU stage machine: `RBU_STAGE_OAL`, `RBU_STAGE_MOVE`, `RBU_STAGE_CKPT`, `RBU_STAGE_DONE`.
- RBU APIs: `sqlite3rbu_step`, `sqlite3rbu_open`, `sqlite3rbu_vacuum`, `sqlite3rbu_close`, `sqlite3rbu_savestate`, `sqlite3rbu_state`, `sqlite3rbu_progress`.
- RBU VFS hooks: `rbuVfsOpen/Read/Write/Lock/Shm*`, `sqlite3rbu_create_vfs`, `sqlite3rbu_destroy_vfs`.
- Compile-time gates:
  - `SQLITE_ENABLE_RBU`
  - `SQLITE_ENABLE_DBSTAT_VTAB`
  - `SQLITE_ENABLE_DBPAGE_VTAB`
  - `SQLITE_ENABLE_CARRAY`
  - `SQLITE_ENABLE_SESSION && SQLITE_ENABLE_PREUPDATE_HOOK`
- dbstat module API: `sqlite3DbstatRegister`.
- dbpage module API: `sqlite3DbpageRegister`.
- carray registration/bind: `sqlite3CarrayRegister`, `sqlite3_carray_bind`.
- session API beginnings: `sqlite3session_create/delete/attach/...`, changeset iterator startup.

### Dependencies and integration role
- Heavy dependency on SQLite internals (`Btree`, `Pager`, `DbPage`, VFS IO methods, preupdate hook APIs).
- RBU integrates at filesystem and transaction layers:
  - Intercepts WAL/OAL and SHM behavior.
  - Uses file controls (`SQLITE_FCNTL_RBU`, `SQLITE_FCNTL_RBUCNT`, zipvfs controls).
  - Persists resumable state in `rbu_state`.
- dbstat/dbpage are virtual-table modules registered into a connection and used by tooling/debug/low-level maintenance.
- carray bridges host memory to SQL execution via pointer binding, often used for set-style parameter passing.
- session module hooks into `sqlite3_preupdate_hook` to track row deltas and emit changeset/patchset formats.

### Risks and edge cases visible here
- RBU correctness is stage-sensitive; mismatched `rbu_state` or cookie drift triggers `SQLITE_BUSY`/`SQLITE_CORRUPT`.
- WAL/OAL file rename and checkpoint flows are sensitive to lock behavior and VFS semantics.
- RBU intentionally blocks EXCLUSIVE locks in non-done stages to prevent unintended checkpoint on close.
- dbstat parses raw page structures; corrupt pages can produce `"corrupted"` outputs and must avoid unsafe reads.
- dbpage writes raw pages directly; defensive mode blocks writes, and malformed page blobs are rejected.
- carray uses raw pointers from host; type/count/pointer mismatch can cause invalid reads at application level.
- session code has strict schema/PK assumptions; schema drift can yield `SQLITE_SCHEMA` and requires table reinit.

### Study notes
- Treat this chunk as “extension plumbing” rather than query engine logic.
- For RBU, track lifecycle: open → OAL apply → MOVE rename → CKPT frame copy → DONE.
- For virtual tables (`dbstat`, `dbpage`, `carray`), `xBestIndex/xFilter/xColumn` are the key control points.
- For session, focus on record wire format and hash-table tracking of row identity; much logic is about stable serialization and conflict-ready deltas.
- The `sqlite3session.c` section here is partial and ends mid-deserializer (`sessionReadRecord`), so full iterator/apply semantics continue in later chunks.
