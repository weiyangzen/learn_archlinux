## Chunk `chunk-3dd963b4dcf8-00020-of-00037` (from `sqlite3-binding.c`)

### 1) Foreign-key enforcement and action machinery (`fkey.c` tail)
- Purpose: Generates VDBE bytecode for FK checks/counters on INSERT/UPDATE/DELETE, builds FK action triggers (CASCADE/SET NULL/SET DEFAULT/RESTRICT), and manages FK trigger cache/lifecycle.
- Important symbols/configuration: `sqlite3FkCheck`, `sqlite3FkActions`, `fkScanChildren`, `fkLookupParent`, `fkActionTrigger`, `sqlite3FkRequired`, `sqlite3FkOldmask`, `sqlite3FkDropTable`, `sqlite3FkDelete`; flags `SQLITE_ForeignKeys`, `SQLITE_DeferFKs`, `SQLITE_FkNoAction`; actions `OE_*`; opcodes `OP_FkCounter`, `OP_FkIfZero`.
- Dependencies/integration role: Tightly coupled to parser/codegen (`Parse`, `Expr`, `SrcList`, `WhereBegin/End`), trigger subsystem, and DML paths (especially `INSERT`/`UPDATE`/`DELETE` compile flow).
- Risks: Self-referential FK handling and deferred/immediate counters are error-prone; trigger cache invalidation on schema change must be correct; behavior differs under `disableTriggers` (drop-table path) and authorization callbacks (`SQLITE_IGNORE`).
- Study notes: Track control flow for one UPDATE through `sqlite3FkRequired` -> `sqlite3FkCheck` -> `fkScanChildren`/action triggers; compare deferred vs immediate branches.

### 2) INSERT pipeline, constraints, generated columns, autoincrement, xfer-opt (`insert.c` large span)
- Purpose: Main INSERT compiler (`sqlite3Insert`) plus helper routines for opening tables/cursors, applying affinity/type checks, generated column computation, autoincrement bookkeeping, constraint checking, and final writes.
- Important symbols/configuration:  
  `sqlite3Insert`, `sqlite3GenerateConstraintChecks`, `sqlite3CompleteInsertion`, `sqlite3OpenTableAndIndices`, `sqlite3TableAffinity`, `sqlite3ComputeGeneratedColumns`, `sqlite3AutoincrementBegin/End`, `sqlite3MultiValues`, `xferOptimization`; flags/macros `TF_Strict`, `TF_HasGenerated`, `COLFLAG_*`, `OPFLAG_*`, `SQLITE_RecTriggers`, `SQLITE_ForeignKeys`, `SQLITE_CountRows`, `SQLITE_OMIT_*`.
- Dependencies/integration role: Central DML codegen hub integrating select engine (co-routines/temp table), trigger engine, FK checker, upsert logic, index subsystem, and VDBE opcode emission.
- Risks: Very high branch complexity (UPSERT + REPLACE + triggers + FK + WITHOUT ROWID); two-pass NOT NULL/generated-column interactions can regress subtly; uniqueness recheck after replace-triggers is delicate; xfer optimization correctness depends on strict schema/index compatibility checks.
- Study notes:  
  1. Read `sqlite3Insert` in template order (single-row, xfer-opt, coroutine direct, coroutine+temp).  
  2. Then follow `sqlite3GenerateConstraintChecks` conflict-order rules (`OE_Update` before others, `OE_Replace` last).  
  3. Validate where affinity/type-check is applied vs where records are materialized.

### 3) Legacy convenience API (`legacy.c`)
- Purpose: Implements `sqlite3_exec` wrapper over prepare/step/finalize loop with callback dispatch and error-message allocation.
- Important symbols/configuration: `sqlite3_exec`, `sqlite3_prepare_v2`, `sqlite3_step`, `sqlite3VdbeFinalize`, `sqlite3ApiExit`, `SQLITE_NullCallback`.
- Dependencies/integration role: Public API facade; bridges SQL text execution to statement engine while preserving legacy callback behavior.
- Risks: Callback abort semantics (`return non-zero -> SQLITE_ABORT`) and OOM paths (`column_text` conversion) are key behavior points.
- Study notes: Confirm ownership/lifetime of `azCols`/`pzErrMsg` and finalize paths on both normal and abort exits.

### 4) Extension loading and extension ABI table (`loadext.c` + `sqlite3ext.h` excerpt)
- Purpose: Defines extension-facing API jump table (`sqlite3_api_routines`), dynamic loader (`sqlite3LoadExtension`), enable/disable controls, and auto-extension registration/cancellation/reset/autoload.
- Important symbols/configuration: `sqlite3Apis`, `sqlite3_load_extension`, `sqlite3_enable_load_extension`, `sqlite3_auto_extension`, `sqlite3_cancel_auto_extension`, `sqlite3_reset_auto_extension`; compile guards `SQLITE_OMIT_LOAD_EXTENSION`, `SQLITE_CORE`, many `SQLITE_OMIT_*` pointer-null substitutions.
- Dependencies/integration role: Connects runtime VFS dynamic loader (`sqlite3OsDlOpen/DlSym/DlClose`) to stable extension ABI; used by both explicit and automatic extension loading.
- Risks: Security-sensitive feature (disabled by default unless enabled); entry-point name fallback logic is complex; ABI compatibility depends on append-only ordering in `sqlite3_api_routines`.
- Study notes: Focus on two invariants: load authorization flags (`SQLITE_LoadExtension`) and API-table backward compatibility contract.

### 5) PRAGMA registry table generation start (`pragma.c` + generated `pragma.h` excerpt)
- Purpose: Enumerates pragma types, flags, result-column metadata, and static pragma name table used for lookup/dispatch.
- Important symbols/configuration: `PragTyp_*`, `PragFlg_*`, `pragCName[]`, `aPragmaName[]`; build-time feature gating via many `#if !defined(SQLITE_OMIT_...)`.
- Dependencies/integration role: Feeds pragma command parser/executor with compact metadata-driven dispatch behavior.
- Risks: Table is auto-generated; manual edits are unsafe; compile-time feature combinations can remove pragma handlers unexpectedly.
- Study notes: Treat `pragma.h` as generated artifact from `tool/mkpragmatab.tcl`; debugging pragma availability should start from compile flags and generated entries.
