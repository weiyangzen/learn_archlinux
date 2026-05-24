# Research: sources/gaming/wine/dlls/msi/tests/db.c

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/gaming/wine/dlls/msi/tests/db.c`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/gaming/wine/dlls/msi/tests/db.c/chunk-6802a8d969d7-00001-of-00002_research.md` |
| 2 | 262144-332265 | `Docs/researches/chunks/sources/gaming/wine/dlls/msi/tests/db.c/chunk-6802a8d969d7-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-6802a8d969d7-00001-of-00002`

## `sources/gaming/wine/dlls/msi/tests/db.c` (chunk `00001/00002`)
### Purpose
Large Wine conformance test suite for MSI database behavior. It stress-tests MSI SQL parsing/execution, table metadata, stream/storage internals, transforms, package opening via DB handle, and many `MsiViewModify` modes to match native Windows behavior.

### Key symbols and configuration
- File-level test DB artifacts: `msifile`, `msifile2`, `mstfile` (+ wide variants).
- Core helpers:
  - `check_record_` / `check_record`: asserts fetched record field count and string values.
  - `do_query`, `run_queryW`, `try_query[_param]`, `try_insert_query`: open/execute/fetch/close wrappers.
  - `create_db`, `create_package_db`, `package_from_db`: common DB/package setup.
  - `write_file`, `add_table_to_db`, `read_file_data`: import/export test utilities.
- Table builders/macros:
  - `create_*_table` + `add_*_entry` macros for repeatable fixture creation.
- Transform fixtures:
  - `generate_transform_manual()` writes MST OLE streams directly via `IStorage/IStream`.
  - Encoded stream/table names (`name1..name9`, `_StringData`, `_StringPool`, etc.) and expected binary payload arrays (`data1..data14`).

### Dependencies
- Win32/MSI APIs: `MsiOpenDatabase*`, `MsiDatabaseOpenView*`, `MsiView*`, `MsiRecord*`, `MsiSummaryInfo*`, `MsiDatabaseImport/Export`, `MsiDatabaseApplyTransform`, `MsiOpenPackage`, `MsiDoAction`, etc.
- COM structured storage: `StgCreateDocfile`, `StgOpenStorage`, `IStorage_*`, `IStream_*`.
- Wine test harness: `ok`, `ok_`, `todo_wine`, `skip` from `wine/test.h`; helper funcs from `utils.h` (`create_file`, `create_file_data`).

### Integration role
Defines expected compatibility contract for Wine’s `msi` implementation. This file acts as a broad regression net across:
- SQL grammar quirks (`CREATE/INSERT/SELECT/UPDATE/DELETE`, quoting, markers, carriage returns).
- Persistence semantics (`CREATE`, `CREATEDIRECT`, `HOLD/FREE`, temporary columns/tables).
- Internal MSI system tables (`_Tables`, `_Columns`, `_Streams`, `_Storages`, `_ForceCodepage`, summary info stream).
- Transform generation/application and `_TransformView` inspection.
- Stream/blob storage correctness and binary import/export.

### Risks / fragile areas
- Heavy filesystem side effects and fixed filenames can cause cross-test interference if cleanup fails.
- Many assertions are exact error-code compatibility checks; behavior drift in parser/engine breaks lots of cases.
- Locale/codepage/collation-sensitive tests (`_ForceCodepage`, Unicode collation) are environment-sensitive.
- `todo_wine` and `if (0)` blocks mark known gaps/unstable paths.
- Transform tests depend on precise binary stream encoding and OLE storage layout.

### Study notes
- Test organization is thematic: open/commit lifecycle, bad syntax matrix, view modify modes (`INSERT/UPDATE/DELETE/ASSIGN/REFRESH`), joins/order semantics, import/export, stream/storage internals, transform mechanics.
- MSI parameter markers (`?`) are valid for values but mostly invalid for identifiers/schema tokens.
- Temporary table lifecycle (`HOLD`/`FREE`) and temporary column behavior are explicitly validated.
- Chunk ends mid-`test_droptable`; remaining behavior is in chunk `00002/00002`.

### Chunk 2: `chunk-6802a8d969d7-00002-of-00002`

## `sources/gaming/wine/dlls/msi/tests/db.c` (CHUNK `chunk-6802a8d969d7-00002-of-00002`)

### Purpose
This chunk is the back half of Wine’s MSI database test suite. It stress-tests SQL/view behavior and MSI API contracts for table drop/create, merge, column ordering, key handling, view modification, parser edge cases, import/export encoding, and error reporting.

### Important symbols and configuration
- Core test functions in this chunk:
  - `test_dbmerge`
  - `test_select_with_tablenames`
  - `test_insertorder`
  - `test_columnorder`
  - `test_createtable`
  - `test_embedded_nulls`
  - `test_select_column_names`
  - `test_primary_keys`
  - `test_viewmodify_merge`
  - `test_viewmodify_insert`
  - `test_view_get_error`
  - `test_viewfetch_wraparound`
- MSI API flags/types heavily exercised:
  - Open modes: `MSIDBOPEN_CREATE`, `MSIDBOPEN_TRANSACT`
  - Column info: `MSICOLINFO_NAMES`, `MSICOLINFO_TYPES`
  - Modify modes: `MSIMODIFY_MERGE`, `MSIMODIFY_INSERT`, `MSIMODIFY_VALIDATE_NEW`
  - Error enums: `MSIDBERROR_*`
  - Sentinel: `MSI_NULL_INTEGER`
- Internal metadata tables validated:
  - `_Tables`, `_Columns`, `_Validation`
  - dynamically created `MergeErrors` (when merge conflicts happen)
- `todo_wine` markers identify known Wine/Windows behavior gaps.

### Dependencies
- MSI APIs (`MsiOpenDatabase*`, `MsiDatabaseOpenView*`, `MsiViewExecute/Fetch/Modify/GetError`, `MsiDatabaseMergeA`, `MsiDatabaseImportA/ExportA`, `MsiDatabaseGetPrimaryKeysA`, etc.).
- Wine test harness macros/helpers (`ok`, `todo_wine`, `winetest_push_context`, `check_record`, `run_query`, `do_query`, `try_query`, `create_db`).
- File I/O helpers for IDT/stream tests (`create_file_data`, `write_file`, `read_file_data`, `DeleteFile*`).

### Integration role
- These tests are wired into `START_TEST(db)` and run as part of the repository’s MSI conformance/regression suite.
- They validate parser/engine semantics and persistence behavior that upstream MSI consumers depend on.
- `test_viewfetch_wraparound` is explicitly regression-oriented (repeat fetch passes to catch cursor wraparound/state bugs).

### Risks and fragility points
- Many assertions rely on exact Windows-compatible error codes (`ERROR_BAD_QUERY_SYNTAX`, `ERROR_FUNCTION_FAILED`, `ERROR_DATATYPE_MISMATCH`, etc.); small engine changes can cascade failures.
- `todo_wine` expectations indicate unresolved compatibility deltas; changes may flip expected outcomes.
- Merge tests are broad and stateful; missing cleanup or schema drift can cause misleading failures.
- Encoding/newline/null handling in `test_embedded_nulls` is subtle and platform-sensitive.
- Partial-view caveat: helper implementations and earlier setup logic are outside this chunk.

### Study notes
- `test_dbmerge` is the densest behavioral spec in this chunk; treat it as a compatibility matrix for schema/row merge outcomes.
- `test_columnorder` documents MSI’s primary-key-driven column slot reordering behavior and verifies it through both view metadata and `_Columns`.
- `test_select_column_names` is a parser edge-case catalog for quoted identifiers vs string literals.
- `test_view_get_error` is key for understanding how `MsiViewGetErrorA` uses buffer size and when it reports/clears duplicate-key context.
