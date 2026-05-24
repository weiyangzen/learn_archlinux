# Research: sources/gaming/wine/dlls/msi/distinct.c

Source group: `group-019099-c503d8aefb80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msi/database.c`
- **Purpose**: Core MSI database lifecycle and data interchange layer: open/create storage-backed `.msi`/`.msp`, import/export tab-delimited archives, and merge databases with conflict tracking.
- **Important symbols/config**: `MSI_OpenDatabaseW`, `db_initialize`, `MSI_DatabaseImport`, `MSI_DatabaseExport`, `MsiDatabaseMergeW`; mode handling via `MSI_OPEN_*` flags and `MSI_OPEN_PATCHFILE`; GUID checks against `CLSID_MsiDatabase` / `CLSID_MsiPatch` / `CLSID_MsiTransform`.
- **Dependencies**: COM structured storage (`IStorage`, `IStream`, `StgOpenStorage`, `StgCreateDocfile`), MSI query/view APIs (`MSI_OpenQuery`, `MSI_View*`, `TABLE_Exists`), string-table helpers (`msi_load_string_table`, `msi_set_string_table_codepage`), summary info helpers.
- **Integration role**: Bridges file/storage format to SQL-like internal views; import/export enables table-level tooling and transform workflows; merge path is used for combining MSI datasets and writing merge-error tables.
- **Risks**: Many manual alloc/free/realloc paths and early returns; merge callbacks unconditionally release possibly-null `row/dbview` in some paths; import parser mutates input buffer in place and assumes strict tab format; SQL string assembly from table/column names requires trusted metadata.
- **Study notes**: Follow flow `MSI_OpenDatabaseW -> msi_load_string_table`; for merge, trace `gather_merge_data -> merge_diff_tables -> merge_diff_row -> merge_table/update_merge_errors`; import/export special-cases `_SummaryInformation` and `_ForceCodepage`.

## `sources/gaming/wine/dlls/msi/delete.c`
- **Purpose**: Implements SQL `DELETE` view semantics for MSI engine.
- **Important symbols/config**: `struct delete_view`, `DELETE_execute`, `DELETE_get_dimensions`, `DELETE_CreateView`; `delete_ops` vtable exposes only relevant operations.
- **Dependencies**: Underlying table view (`dv->table->ops->execute/get_dimensions/delete_row/close`), MSI query framework (`MSIVIEWOPS` contract).
- **Integration role**: Wrapper view used by query execution pipeline when parser resolves a delete statement.
- **Risks**: Deletes by iterating row indices and calling `delete_row` (blanking semantics) rather than physical row compaction; behavior intentionally mirrors native quirks and can leave sparse rows.
- **Study notes**: Read comments at top: semantics are compatibility-driven. Most fetch/modify entry points intentionally return `ERROR_FUNCTION_FAILED`.

## `sources/gaming/wine/dlls/msi/dialog.c`
- **Purpose**: Full MSI UI/dialog runtime: window creation, control instantiation, event mapping/dispatch, property synchronization, modal/modeless loop, preview APIs.
- **Important symbols/config**: `msi_dialog`/`control` structures; control factory table `msi_dialog_handler[]`; event dispatch `control_events[]` + `dialog_event_handler`; message loops `dialog_run_message_loop`, `msi_dialog_check_messages`; preview entry points `MsiEnableUIPreview`, `MsiPreviewDialogW`.
- **Dependencies**: Win32 UI stack (`user32`, `comctl32`, `richedit`, `shlwapi`, `shellapi`), MSI DB tables (`Dialog`, `Control`, `ControlEvent`, `EventMapping`, `TextStyle`, etc.), package state (`MSIPACKAGE`, features/components/folders/properties).
- **Integration role**: Converts MSI table metadata into live controls and binds runtime installer state to UI interactions; drives feature selection, target path updates, and action-triggering events (`DoAction`, `SetTargetPath`, `NewDialog`, etc.).
- **Risks**: Very large stateful module with extensive subclassing (`SetWindowLongPtrW` + `SetPropW`), many ownership boundaries, and cross-thread UI proxying via hidden window; error handling in control-specific paths is uneven; several `FIXME`/partial implementations indicate behavior gaps.
- **Study notes**: Start from `dialog_create`/`dialog_oncreate`, then track one control path end-to-end (e.g., `SelectionTree` or `PathEdit`) including subscriptions and event firing (`msi_event_fire`).

## `sources/gaming/wine/dlls/msi/distinct.c`
- **Purpose**: Implements `SELECT DISTINCT`-style view wrapper by filtering duplicate rows from a backing view.
- **Important symbols/config**: `struct distinct_view`, `distinct_insert`, `DISTINCT_execute`, `dv->translation` row map.
- **Dependencies**: Relies on backing view integer fetch API (`fetch_int`) for all columns, plus standard execute/close/get_dimensions passthrough.
- **Integration role**: Query planner/executor stage that post-processes result rows before fetch.
- **Risks**: O(n²)-ish linked-structure duplicate detection and integer-only comparison model; if backing view has non-int data paths, semantics depend on how values are encoded by `fetch_int`; memory cleanup must succeed across mid-loop errors.
- **Study notes**: Key invariant is `translation[out_row] = source_row`; distinctness determined across full row column sequence.

## `sources/gaming/wine/dlls/msi/drop.c`
- **Purpose**: Minimal wrapper for `DROP TABLE` execution in MSI query engine.
- **Important symbols/config**: `struct drop_view`, `DROP_execute`, `DROP_CreateView`; uses backing table view then calls `ops->drop`.
- **Dependencies**: `TABLE_CreateView` and table view’s `execute/drop/delete` operations.
- **Integration role**: Terminal action node for parsed drop statements.
- **Risks**: Sparse implementation (most ops unimplemented or failure); assumes caller only executes then discards view.
- **Study notes**: Useful as reference for action-only views with minimal result-set surface.

## `sources/gaming/wine/dlls/msi/files.c`
- **Purpose**: Implements major file actions: `InstallFiles`, `PatchFiles`, `MoveFiles`, `DuplicateFiles`, `RemoveDuplicateFiles`, `RemoveFiles`; also filesystem wrapper helpers with WOW64 redirection control.
- **Important symbols/config**: state decision `calculate_install_state`; scheduling `schedule_install_files`; extraction callbacks `installfiles_cb`/`patchfiles_cb`; action entry points `ACTION_*`; wrappers `msi_create_file`, `msi_copy_file`, `msi_move_file`, etc.
- **Dependencies**: MSI package model (`MSIPACKAGE`, `MSIFILE`, `MSICOMPONENT`, media/cabinet APIs), Win32 file APIs, patch API (`ApplyPatchToFileW`), assembly helpers for GAC-related cases.
- **Integration role**: Core execution-phase engine translating MSI tables/media into concrete file system mutations and rollback-reboot-adjacent behavior (rename-on-reboot when locked).
- **Risks**: Complex branch logic across version/hash/size/attributes and component action state; many platform-specific paths (WOW64/sysnative); partial failure handling may leave mixed state; wildcard move and temporary-file flows are sensitive to path correctness and allocation failures.
- **Study notes**: Trace install happy path first: `ACTION_InstallFiles -> schedule_install_files -> ready_media/cabextract or source copy`; then compare with removal path and patch path to understand state transitions (`msifs_*`).

## `sources/gaming/wine/dlls/msi/font.c`
- **Purpose**: Font registration/unregistration actions and font metadata extraction (name/version) from TTF/OTF files.
- **Important symbols/config**: TrueType parsing structs (`offset_table`, `table_directory`, `name_record`), `load_ttf_name_id`, `font_name_from_file`, `msi_get_font_file_version`, `ACTION_RegisterFonts`, `ACTION_UnregisterFonts`.
- **Dependencies**: Raw file I/O, endian-swapping helpers (`SWAPWORD/SWAPLONG`), registry writes to Windows font keys, MSI file/component lookup and action state checks.
- **Integration role**: Supports `Font` table actions and provides font version parsing used elsewhere in file version comparison logic.
- **Risks**: Manual binary parsing with limited validation; assumes specific platform/encoding IDs; registry writes target HKLM and may fail under permission constraints; malformed font data can short-circuit silently.
- **Study notes**: Parsing logic specifically looks for `name` table records with platform ID 3 and encoding 0/1; version normalization outputs `major.minor.0.0`.

