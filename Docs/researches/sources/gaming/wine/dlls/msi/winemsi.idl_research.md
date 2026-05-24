# Research: sources/gaming/wine/dlls/msi/winemsi.idl

Source group: `group-019103-79f9b6ae9d68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msi/table.c`

- **Purpose**
  - Core MSI table engine: in-memory table cache, OLE storage stream I/O, schema discovery (`_Tables`/`_Columns`), row CRUD, and transform application/recording.
  - Implements `MSIVIEWOPS` for normal table access and a special transform view path.

- **Important symbols / configuration**
  - Data structures: `MSITABLE`, `column_info`, `column_hash_entry`, `table_view`, `transform_data`.
  - Built-in schema descriptors: `_Tables_cols`, `_Columns_cols`.
  - Stream name codec: `encode_streamname()`, `decode_streamname()`, `MAX_STREAM_NAME`.
  - Row layout helpers: `bytes_per_column()`, `table_get_row_size()`, offset calc via `table_calc_column_offsets()`.
  - Table lifecycle: `get_table()`, `read_table_from_storage()`, `save_table()`, `free_cached_tables()`.
  - View ops: `table_ops` (`fetch/set/insert/delete/modify/add_column/drop/...`), `transform_view_ops`.
  - Transform pipeline: `TransformView_Create()`, `table_load_transform()`, `msi_table_apply_transform()`.
  - Commit path: `MSI_CommitTables()` persists string table then table streams then `IStorage_Commit()`.

- **Dependencies**
  - MSI internals: string table APIs (`msi_string2id`, `msi_add_string`, `msi_string_lookup`, `msi_save_string_table`), query/view APIs, record APIs, stream helpers (`msi_get_stream`), property cloning.
  - COM storage: `IStorage`, `IStream`, `IEnumSTATSTG`.
  - Uses `LONG_STR_BYTES` and dynamic `bytes_per_strref` to handle short/long string reference widths.

- **Integration role**
  - Central storage/query backend used by `WHERE`, `SELECT`, `UPDATE`, transform processing, and higher MSI database operations.
  - Owns schema mutation behavior (add/remove columns, drop tables) and metadata synchronization with `_Columns`/`_Tables`.

- **Risks / edge cases**
  - Transform SQL construction is string-concatenated (quoting sensitivity and malformed-data handling risk).
  - Complex mixed-width string-ref compatibility path in `read_table_from_storage()`; correctness depends on metadata/stream consistency.
  - Partial support/odd semantics for persistence flags (`data_persistent`, special `row_count=1` behavior in `save_table`).
  - Some error paths log and continue; transform application can degrade silently in parts.
  - Hash-table fields exist but invalidation/rebuild patterns are easy to get wrong in later edits.

- **Study notes**
  - Read in this order: stream codec + row packing, schema loading, `table_ops`, then transform ops.
  - Pay attention to key immutability enforcement (`TABLE_set_int/string`) and `_Columns` update coupling (`update_table_columns`).
  - For debugging transform bugs, trace `mask` interpretation in `table_load_transform()` and `get_transform_record()`.

---

## `sources/gaming/wine/dlls/msi/tokenize.c`

- **Purpose**
  - SQL tokenizer used by MSI query parser (`sql.tab.h` grammar interface).

- **Important symbols / configuration**
  - Keyword table `aKeywordTable` (must remain alphabetically sorted), `MAX_TOKEN_LEN`.
  - Keyword lookup: `sqliteKeywordCode()` with `bsearch()` + `compKeyword()`.
  - Character classification: `isIdChar[]`, `isDigit()`, `isSpace()`.
  - Main scanner: `sqliteGetToken()` returns token length, type, and `skip` hint.

- **Dependencies**
  - Parser token constants from `sql.tab.h`.
  - Query layer contract via `query.h`.
  - Wide-char handling (`WCHAR`, `wcsnicmp`).

- **Integration role**
  - First-stage lexical frontend for SQL executed by MSI database APIs (`SELECT`, `UPDATE`, DDL, etc.).

- **Risks / edge cases**
  - Quoted string handling is simple (no escape-doubling logic here), so parser/upper layers must tolerate this behavior.
  - `*skip` behavior for backtick-adjacent IDs is non-obvious and parser-coupled.
  - `isIdChar[*z]` assumes valid indexing domain from input character values.

- **Study notes**
  - Validate any new keyword edits against sort order and `MAX_TOKEN_LEN`.
  - If parser regressions appear, inspect token boundaries around quotes, dots, and wildcard placeholders (`?`).

---

## `sources/gaming/wine/dlls/msi/update.c`

- **Purpose**
  - Implements `UPDATE` query view by composing a filtered base view and applying merged assignment values per matched row.

- **Important symbols / configuration**
  - `update_view` holds DB ref, wrapped view (`wv`), and assignment list (`vals`).
  - Execution flow: `UPDATE_execute()` builds `where` marker record, executes wrapped view, creates merged value record via `msi_query_merge_record()`, applies `msi_select_update()` row by row.
  - Factory: `UPDATE_CreateView()` builds `WHERE` (or raw table) then `SELECT` view, wraps with `update_ops`.

- **Dependencies**
  - `WHERE_CreateView`, `TABLE_CreateView`, `SELECT_CreateView`.
  - Record helpers and update helper APIs (`msi_query_merge_record`, `msi_select_update`).

- **Integration role**
  - Bridges parsed SQL UPDATE statements into the generic view pipeline; delegates most mechanics to existing select/where/table implementations.

- **Risks / edge cases**
  - Several ops are intentionally stubbed (`fetch_int`, `modify`) and return failure if misused.
  - Error handling relies on composed views; partial updates possible if called in broader transactional contexts without rollback.
  - Correctness depends on marker-to-field alignment (`cols_count` vs `where_count`).

- **Study notes**
  - For UPDATE bugs, inspect value/where field partitioning first.
  - Verify wrapped view column ordering matches `vals` expectations.

---

## `sources/gaming/wine/dlls/msi/upgrade.c`

- **Purpose**
  - Implements `FindRelatedProducts` action logic against the MSI `Upgrade` table and registry product metadata.

- **Important symbols / configuration**
  - Filters: `check_language()`, version min/max inclusive flags, language exclusivity flag.
  - Dedup/appending to action property: `find_product()`, `append_productcode()`.
  - Main iterator: `ITERATE_FindRelatedProducts()` enumerates products by upgrade code, checks version/language, appends matching product code to configured action property, emits `INSTALLMESSAGE_ACTIONDATA`.
  - Entry action: `ACTION_FindRelatedProducts()` guards against rerun (`Installed`, unique action tracking).

- **Dependencies**
  - Registry helpers: `MSIREG_OpenUpgradeCodesKey`, `MSIREG_OpenProductKey`, `RegEnumValueW`, `RegQueryValueExW`.
  - MSI APIs: record access, property set/get, message processing, iterate-records query execution.

- **Integration role**
  - Early upgrade detection stage used by installer sequencing; populates properties consumed by subsequent upgrade actions.

- **Risks / edge cases**
  - Language parsing treats column as single decimal value (`wcstol`), not multi-language list semantics.
  - String list parsing in `find_product()` is format-sensitive.
  - Registry context probing (managed/unmanaged/machine) may miss unusual install contexts.
  - Version comparison depends on MSI string-to-dword conversion semantics.

- **Study notes**
  - Validate behavior with mixed Upgrade table attribute flags.
  - Trace action-property contents over multiple matching rows to confirm dedup and delimiter handling.

---

## `sources/gaming/wine/dlls/msi/where.c`

- **Purpose**
  - Implements WHERE/JOIN view evaluation, row filtering, optional ordering, and delegated row mutation for selected result rows.

- **Important symbols / configuration**
  - Core state: `MSIWHEREVIEW`, `join_table`, `row_entry`, `MSIORDERINFO`.
  - Row mapping cache: `reorder` array built by `WHERE_execute()`; row combinations generated via recursive `check_condition()`.
  - Expression pipeline: `parse_column()`, `WHERE_VerifyCondition()`, `WHERE_evaluate()` with helpers for numeric/string/unary/binary operators.
  - Sorting: `WHERE_sort()` stores parsed order columns; `compare_entry()` used by `qsort()`.
  - View ops: `where_ops` (fetch/set/set_row/delete_row/modify/sort/etc.).

- **Dependencies**
  - Table views from `TABLE_CreateView()`.
  - Expression AST types/operators from parser (`query.h` structs).
  - String table lookup via `wv->db->strings`.

- **Integration role**
  - Query-planning/execution layer between SQL parser and concrete table views, including multi-table joins and condition evaluation.

- **Risks / edge cases**
  - Join execution is nested-loop over all row combinations; can scale poorly.
  - Bitmask-based `set_row` limits (`1 << col_count`) risk overflow semantics on large column counts.
  - Partial NULL/unknown handling uses `ERROR_CONTINUE`; subtle tri-state logic can be hard to reason about.
  - Multi-table modifications are mostly unsupported except limited update path.

- **Study notes**
  - Understand evaluation with `INVALID_ROW_INDEX` and `ERROR_CONTINUE` before changing condition logic.
  - For correctness issues, inspect `WHERE_VerifyCondition()` type rewriting and `parse_column()` table disambiguation first.

---

## `sources/gaming/wine/dlls/msi/winemsi.idl`

- **Purpose**
  - RPC IDL contract for Wine MSI remote interface (`IWineMsiRemote`) used to proxy MSI handle/view/database/package operations across process boundaries.

- **Important symbols / configuration**
  - Wire formats: `wire_field` (typed union: null/int/wstr/stream), `wire_record` (record field array + `cookie`).
  - Interface UUID: `56D58B64-8780-4c22-A8BC-8B0B29E4A9F8`.
  - Methods grouped around:
    - View ops (`remote_ViewExecute/Fetch/Modify/...`)
    - Database ops (`remote_DatabaseOpenView`, table persistence, summary info)
    - Session/package ops (properties, mode, actions, sequence, paths, feature/component state, condition eval, costs)
    - Handle management (`remote_CloseHandle`)
  - Uses `implicit_handle(handle_t rpc_handle)`.

- **Dependencies**
  - Imports `objidl.idl` for `IStream`.
  - Relies on MSI typedefs/constants from `msiquery.h` (injected via `cpp_quote` include).

- **Integration role**
  - Defines ABI for client/server stubs generated by MIDL/WIDL; foundational for remote custom-action and service-style MSI interactions.

- **Risks / edge cases**
  - Wire compatibility is strict; field/type changes are breaking.
  - `wire_record` uses flexible array and typed union; marshalling bugs can corrupt memory or handles.
  - Stream transport (`MSIFIELD_STREAM`) depends on COM marshaling correctness and lifetime discipline.

- **Study notes**
  - Any interface change must be versioned/coordinated with both client and server code.
  - Audit all `remote_ViewModify`/record conversion paths when debugging remote query mismatches.

