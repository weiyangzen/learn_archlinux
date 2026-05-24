## Chunk Notes: `sqlite3.c` (amalgamation slice spanning `build.c` tail, `callback.c`, `delete.c`, `func.c`, `fkey.c` start)

### `build.c` (tail section)
**Purpose**: Finalization and codegen for schema objects and parser structures, especially index creation/rebuild/drop, source-list management, transaction op emission, and CTE object lifecycle.

**Important symbols/config**
- Index path: `sqlite3RefillIndex`, `sqlite3CreateIndex`, `sqlite3DropIndex`, `sqlite3DefaultRowEst`, `sqlite3KeyInfoOfIndex`.
- Parse/list utilities: `sqlite3ArrayAllocate`, `sqlite3IdList*`, `sqlite3SrcList*`, `sqlite3SrcItemAttachSubquery`.
- Transaction/schema ops: `sqlite3BeginTransaction`, `sqlite3EndTransaction`, `sqlite3Savepoint`, `sqlite3BeginWriteOperation`, `sqlite3MayAbort`, `sqlite3HaltConstraint`.
- CTE lifecycle: `sqlite3CteNew`, `sqlite3WithAdd`, `sqlite3WithDelete`.
- Feature flags: `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_AUTHORIZATION`, `SQLITE_OMIT_REINDEX`, `SQLITE_OMIT_CTE`, `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`.

**Dependencies**
- Heavy VDBE op emission (`OP_*` opcodes), schema hash tables, collation lookup, auth callbacks, table/index metadata (`Table`, `Index`, `FKey`, `Parse`).

**Integration role**
- Core DDL and parser infrastructure that bridges SQL parse trees to executable bytecode and schema mutations.
- Critical handoff point to planner/runtime via `KeyInfo`, row estimates, and index metadata flags.

**Risks**
- Complex branching by compile-time flags and parse modes (`IN_RENAME_OBJECT`, `db->init.busy`) can cause subtle behavior drift.
- Index creation handles many edge-cases (WITHOUT ROWID, expressions, partial indexes, collation availability); regressions here can break both correctness and performance.
- `sqlite3MayAbort`/multiwrite semantics are safety-critical for statement rollback behavior.

**Study notes**
- Trace `sqlite3CreateIndex` end-to-end with modes: explicit index, implicit UNIQUE/PK, schema load path.
- Map where `sortOrder`, `uniqNotNull`, `isCovering`, and `bHasExpr` affect planner/runtime.
- Review `REINDEX` matching logic (`collation`, table/index name, `EXPRESSIONS`) for ambiguous-name union behavior.

---

### `callback.c`
**Purpose**: Internal lookup/registration plumbing for collations, SQL functions, and schema object table cleanup.

**Important symbols/config**
- Collations: `callCollNeeded`, `synthCollSeq`, `sqlite3FindCollSeq`, `sqlite3GetCollSeq`, `sqlite3LocateCollSeq`, `sqlite3CheckCollSeq`.
- Functions: `matchQuality`, `sqlite3FunctionSearch`, `sqlite3InsertBuiltinFuncs`, `sqlite3FindFunction`.
- Schema management: `sqlite3SchemaClear`, `sqlite3SchemaGet`.

**Dependencies**
- Connection-level hash tables (`db->aCollSeq`, `db->aFunc`), built-in function hash, callback hooks (`xCollNeeded`, `xCollNeeded16`), Btree schema storage.

**Integration role**
- Central resolver for collation/function dispatch used by parser, expression analyzer, and runtime.
- Enforces fallback behavior when encodings/collations are missing, including index deactivation (`bNoQuery`) when needed.

**Risks**
- Missing collation handling can mark indexes unusable until schema reload; operationally important.
- Function resolution scoring (`nArg`, encoding, built-in preference) can change which implementation executes.

**Study notes**
- Follow `sqlite3FindFunction` scoring with `DBFLAG_PreferBuiltin`.
- Verify collation resolution flow for UTF8/UTF16 and callback fallback paths.

---

### `delete.c`
**Purpose**: Generates VDBE code for `DELETE`, including trigger/FK handling, one-pass/two-pass strategies, row/index deletion, view materialization, and optional `ORDER BY/LIMIT` support.

**Important symbols/config**
- Entry points: `sqlite3DeleteFrom`, `sqlite3GenerateRowDelete`, `sqlite3GenerateRowIndexDelete`.
- Helpers: `sqlite3SrcListLookup`, `sqlite3IsReadOnly`, `sqlite3MaterializeView`, `sqlite3LimitWhere`, `sqlite3GenerateIndexKey`.
- Optimizations/guards: truncate optimization (`OP_Clear`), one-pass delete (`ONEPASS_*`), virtual table handling (`OP_VUpdate`).
- Feature flags: `SQLITE_OMIT_TRIGGER`, `SQLITE_OMIT_VIEW`, `SQLITE_ENABLE_UPDATE_DELETE_LIMIT`, `SQLITE_OMIT_TRUNCATE_OPTIMIZATION`.

**Dependencies**
- WHERE engine (`sqlite3WhereBegin/End`), trigger engine, FK engine (`sqlite3FkCheck`, `sqlite3FkActions`), table/index open helpers, auth checks.

**Integration role**
- High-impact DML codegen path where planner decisions, constraint machinery, hooks, and storage ops converge.

**Risks**
- Correctness depends on cursor-position invariants across triggers and one-pass modes.
- Different paths for rowid vs WITHOUT ROWID tables are easy regression points.
- Read-only/shadow/virtual-table safety checks are policy-critical.

**Study notes**
- Compare delete flow in these scenarios: no-WHERE truncate path, one-pass rowid, WITHOUT ROWID with ephemeral PK table, virtual table delete.
- Examine how `iIdxNoSeek` optimization is disabled after BEFORE triggers.

---

### `func.c`
**Purpose**: Implements a large set of built-in SQL scalar/aggregate/window functions and registers them.

**Important symbols/config**
- Scalar functions: `minmaxFunc`, `lengthFunc`, `absFunc`, `instrFunc`, `substrFunc`, `replaceFunc`, `trimFunc`, `likeFunc`, `quoteFunc`, `unistrFunc`, `hex/unhex`, etc.
- Aggregates/window: `sum/avg/total` (`SumCtx`, Kahan-Babuska-Neumaier), `count`, `group_concat`, percentile family (`SQLITE_ENABLE_PERCENTILE`).
- Registration: `sqlite3RegisterBuiltinFunctions`, `sqlite3RegisterLikeFunctions`, per-connection hooks.
- Feature flags: `SQLITE_OMIT_FLOATING_POINT`, `SQLITE_ENABLE_MATH_FUNCTIONS`, `SQLITE_ENABLE_PERCENTILE`, `SQLITE_OMIT_LOAD_EXTENSION`, `SQLITE_CASE_SENSITIVE_LIKE`, debug/test gates.

**Dependencies**
- `sqlite3_value`/`sqlite3_context` APIs, collation comparison, memory/limits (`SQLITE_LIMIT_*`), VDBE aggregate contexts.

**Integration role**
- Defines SQL surface behavior and many planner-visible function properties (`funcFlags`, `INLINE_FUNC`, LIKE optimization metadata).

**Risks**
- Pattern matching (`LIKE/GLOB`) has recursion and potential O(N²) behavior; guarded by pattern-length limit.
- Numeric edge-cases (overflow, infinities, UTF handling) must stay aligned with documented semantics.
- Registration ordering/flags influence optimizer rewrites and function dispatch.

**Study notes**
- Track semantic differences between SQL function families (`quote` vs `unistr_quote`, `sum` vs `total`).
- Review aggregate/window inverse logic for state correctness (`groupConcatInverse`, `sumInverse`, percentile inverse).

---

### `fkey.c` (beginning of file in this chunk)
**Purpose**: Start of foreign-key codegen implementation details, especially parent key index resolution and parent lookup enforcement logic.

**Important symbols/config**
- FK index resolution: `sqlite3FkLocateIndex`.
- FK parent lookup/codegen: `fkLookupParent`.
- Expr helpers for register/table access: `exprTableRegister`, `exprTableColumn`.
- Compile guards: `SQLITE_OMIT_FOREIGN_KEY`, `SQLITE_OMIT_TRIGGER`.

**Dependencies**
- Table/index metadata, collation compatibility checks, VDBE constraint opcodes (`OP_FkCounter`, `OP_FkIfZero`, `OP_Found`, `OP_NotExists`), conflict handling.

**Integration role**
- Connects DML row changes to deferred/immediate FK counters and abort behavior.

**Risks**
- Parent-index matching requires exact uniqueness/collation semantics; mismatches surface as runtime/prepare-time FK errors.
- Immediate-vs-deferred constraint paths alter abort timing and transaction semantics.

**Study notes**
- Follow `sqlite3FkLocateIndex` criteria for composite keys and collation equality.
- Inspect `fkLookupParent` special-case behavior for single-row immediate inserts and self-referential FK checks.
