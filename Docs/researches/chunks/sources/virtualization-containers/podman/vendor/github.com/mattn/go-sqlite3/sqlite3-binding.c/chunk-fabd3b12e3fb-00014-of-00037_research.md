## Chunk Notes: `sqlite3-binding.c` (VDBE core paths)

### Purpose
This chunk covers core SQLite VDBE mechanics: record serialization/deserialization, key comparison, cursor recovery, statement lifecycle APIs (`step/reset/finalize`), bind/result/value APIs, trace SQL expansion, and the start of opcode execution (`sqlite3VdbeExec`).

### Important Symbols and Configuration
- Record codec and sizing:
  - `sqlite3VdbeSerialGet`, `serialGet`, `serialGet7`
  - `sqlite3VdbeSerialTypeLen`, `sqlite3SmallTypeSizes`
- Comparison engine:
  - `sqlite3MemCompare`, `sqlite3IntFloatCompare`, `sqlite3BlobCompare`
  - `sqlite3VdbeRecordCompareWithSkip`, `sqlite3VdbeRecordCompare`
  - Fast paths: `vdbeRecordCompareInt`, `vdbeRecordCompareString`, `sqlite3VdbeFindCompare`
- Index/key helpers:
  - `sqlite3VdbeIdxRowid`, `sqlite3VdbeIdxKeyCompare`, `sqlite3VdbeFindIndexKey`
- Statement and API surface:
  - `sqlite3_finalize`, `sqlite3_reset`, `sqlite3_step`, `sqlite3Step`
  - bind APIs (`sqlite3_bind_*`, `vdbeUnbind`, `bindText`)
  - result/value APIs (`sqlite3_result_*`, `sqlite3_value_*`, `sqlite3_column_*`)
- Trace/debug:
  - `sqlite3VdbeExpandSql` (host-parameter rendering)
  - debug/test counters and branch-coverage scaffolding
- Key compile-time switches seen:
  - `SQLITE_ENABLE_NORMALIZE`, `SQLITE_ENABLE_STMT_SCANSTATUS`
  - `SQLITE_ENABLE_PREUPDATE_HOOK`, `SQLITE_ENABLE_CURSOR_HINTS`
  - `SQLITE_MIXED_ENDIAN_64BIT_FLOAT`
  - `SQLITE_OMIT_*` feature gates, `SQLITE_DEBUG`, `SQLITE_TEST`

### Dependencies
- Heavy dependence on internal structs: `Vdbe`, `Mem`, `UnpackedRecord`, `KeyInfo`, `CollSeq`, `VdbeCursor`, `BtCursor`, `sqlite3_context`.
- Tight coupling to btree/pager interfaces:
  - `sqlite3BtreePayload*`, cursor movement/restore, WAL callback plumbing.
- Varint and record format helpers (`getVarint32`, `sqlite3VarintLen`) are foundational for correctness and corruption detection.

### Integration Role
- This is the glue between SQL runtime semantics and low-level storage format.
- It enforces SQLite type ordering, affinity behavior, NULL/NaN rules, collation behavior, and sort-order flags.
- It also exposes stable public C APIs while translating them into VDBE register/memory operations and VM state transitions.

### Risks and Edge Cases
- Corruption-sensitive code paths: many early exits rely on precise bounds checks around header/body varints and serial lengths.
- Fast compare paths assume schema/header constraints; fallback paths are correctness backstops.
- Mixed-endian float handling and NaN-as-NULL behavior are subtle portability points.
- Auxdata lifecycle (`sqlite3_set_auxdata/get_auxdata`) and destructor ownership are easy leak/double-free footguns if altered.
- API mutex/state checks (`vdbeSafety`, READY/RUN/HALT transitions) are critical to avoid misuse regressions.
- Reprepare loop in `sqlite3_step` (`SQLITE_SCHEMA`) is correctness-critical for dynamic schema/function/collation changes.

### Study Notes
- Read in this order for comprehension:
  1. Serial format (`sqlite3VdbeSerialGet` + type-length logic)
  2. `sqlite3MemCompare` and numeric/string/blob ordering
  3. Record compare fast paths vs fallback
  4. `sqlite3Step/sqlite3_step` state machine and error propagation
  5. Bind/value/result APIs and ownership semantics
  6. `sqlite3VdbeExec` opcode loop entry to connect API-level behavior to VM execution.
