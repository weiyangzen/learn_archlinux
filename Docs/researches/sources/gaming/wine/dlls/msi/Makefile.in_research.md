# Research: sources/gaming/wine/dlls/msi/Makefile.in

Source group: `group-019097-399a09152134`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msi/Makefile.in`
- **Purpose**: Build definition for Wine’s `msi.dll` module (Microsoft Installer implementation).
- **Important symbols/configuration**:
  - `MODULE = msi.dll`, `IMPORTLIB = msi`.
  - `IMPORTS` pulls in broad Win32/COM/installer dependencies (`ole32`, `oleaut32`, `cabinet`, `sxs`, `mspatcha`, `odbccp32`, `wintrust`, `crypt32`, etc.).
  - `EXTRAIDLFLAGS = --prefix-server=s_` affects generated IDL server-side symbol naming.
  - `VER_PRODUCTVERSION = 4,5,6001,22308` sets DLL product version metadata.
  - `SOURCES` lists core engine files, SQL/condition parsers (`sql.y`, `cond.y`), and COM/IDL surfaces (`msiserver.idl`, `winemsi.idl`).
- **Dependencies**: Wine build system + many Win32 subsystem DLL imports.
- **Integration role**: Declares compilation/linkage boundary of MSI engine; source list maps high-level MSI domains (database/query/actions/patching/UI/automation).
- **Risks**: Heavy import surface increases ABI coupling; parser/IDL files imply generated-code dependencies that can silently break if toolchain assumptions change.
- **Study notes**: Use this file as the module map before diving into per-table/action implementation files.

## `sources/gaming/wine/dlls/msi/action.c`
- **Purpose**: Central MSI execution engine: parses command line properties, resolves install state, runs sequence tables, executes standard/custom actions, and coordinates rollback/commit/finalization.
- **Important symbols/configuration**:
  - Progress constants: `REG_PROGRESS_VALUE`, `COMPONENT_PROGRESS_VALUE`.
  - Action/UI plumbing: `ui_actionstart`, `ui_actioninfo`, `msi_ui_progress`.
  - Command-line parsing: `parse_prop`, `remove_quotes`, `msi_parse_command_line`, `msi_get_command_line_option`.
  - Core orchestrators: `MSI_Sequence`, `ACTION_ProcessExecSequence`, `ACTION_ProcessUISequence`, `ACTION_PerformAction`, `ACTION_HandleStandardAction`.
  - Top-level entry: `MSI_InstallPackage`.
  - Standard action registry: `StandardActions[]` maps action name -> handler + rollback companion action.
  - State engines: `MSI_SetFeatureStates`, component/feature loaders, costing (`ACTION_CostInitialize`, `ACTION_CostFinalize`, `calculate_file_cost`), context detection (`msi_set_context`).
- **Dependencies**:
  - Deep internal MSI helpers (`msipriv.h` and many `msi_*`/`MSIREG_*` calls).
  - Win32 APIs: registry, services, COM (`IShellLink`, `ITypeLib`), ODBC installer APIs, `BindImage`, file/version APIs, process creation (`CreateProcessW`).
  - MSI database schema tables (`Feature`, `Component`, `File`, `Media`, `Registry`, `Shortcut`, `ServiceInstall`, `ServiceControl`, `Upgrade`, etc.).
- **Integration role**:
  - Runtime hub between MSI database data and concrete machine actions.
  - Bridges sequence tables to handler functions and UI/log messaging.
  - Owns install lifecycle transitions: initialize -> validate -> execute script -> finalize/rollback -> publish/unpublish product metadata.
- **Risks/limitations**:
  - Very high complexity and side-effect density (filesystem/registry/services/process spawning).
  - Multiple `FIXME`/partial stubs (`ComPlus`, `SFPCatalog`, feature migration details, some ODBC/INI behaviors).
  - Some failure paths intentionally downgrade to `ERROR_SUCCESS` after warnings, which can mask partial failures.
  - Uses external tools (`regsvr32`, nested `msiexec`) and recursive registry/path operations; behavior can diverge across environments.
- **Study notes**:
  - Start reading from `MSI_InstallPackage` -> `ACTION_PerformAction` -> `StandardActions[]`.
  - Treat `StandardActions[]` as the control-plane index for which action handlers to inspect.
  - Track `package->script`, `need_rollback`, `need_reboot_now/at_end`, and feature/component `ActionRequest` transitions to understand outcomes.

## `sources/gaming/wine/dlls/msi/alter.c`
- **Purpose**: Implements an MSI query “ALTER view” command object used for table alteration and table-hold/free operations.
- **Important symbols/configuration**:
  - `struct alter_view` wraps base `MSIVIEW`, backing table view, optional `column_info`, and `hold` mode.
  - `ALTER_execute` is the only meaningful operator:
    - If `colinfo` exists: delegates to `table->ops->add_column(...)`.
    - Else `hold == 1`: `add_ref` table.
    - Else `hold == -1`: `release` table and clear pointer at refcount zero.
  - `ALTER_CreateView` constructs this wrapper around `TABLE_CreateView`.
- **Dependencies**:
  - Internal query engine interfaces (`MSIVIEW`, `MSIVIEWOPS`, `TABLE_CreateView`, `query.h`).
  - MSI DB internal types (`msipriv.h`).
- **Integration role**:
  - Non-row-producing query node used by SQL layer for `ALTER TABLE` semantics (e.g., add column, hold/free table handles).
  - Called via generic view execution path; most read/modify callbacks intentionally stubbed as unsupported.
- **Risks/limitations**:
  - Many ops return `ERROR_FUNCTION_FAILED` (`fetch`, `dimensions`, `column info`, `modify`), so misuse by callers expecting row semantics will fail.
  - `hold` values are magic-number driven (`1`, `-1`) with minimal validation.
- **Study notes**:
  - This file is control-operation plumbing, not data retrieval logic.
  - Cross-reference with parser/query construction to see where `hold` and `colinfo` are assigned.

