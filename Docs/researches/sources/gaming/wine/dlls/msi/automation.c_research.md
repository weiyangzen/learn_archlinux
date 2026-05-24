# Research: sources/gaming/wine/dlls/msi/automation.c

Source group: `group-019098-23fc5e4323ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/msi/appsearch.c`
- **Purpose:** Implements MSI `AppSearch` and `CCPSearch` actions, resolving signatures to file/directory/property values.
- **Important symbols/configuration:** `struct signature`, `get_signature`, `search_components`, `search_reg`, `search_ini`, `search_dr`, `search_sig_name`, `ACTION_AppSearch`, `ACTION_CCPSearch`; locator type flags (`msidbLocatorType*`), 32/64-bit registry selection.
- **Dependencies:** MSI DB tables (`Signature`, `CompLocator`, `RegLocator`, `IniLocator`, `DrLocator`, `AppSearch`, `CCPSearch`), file/version APIs (`VerQueryValueW`, `DosDateTimeToFileTime`), registry APIs, path helpers (`shlwapi`), MSI internals.
- **Integration role:** Central discovery pipeline for populating MSI properties before later costing/feature/component decisions.
- **Risks:** Heavy `MAX_PATH`/manual path concatenation; registry value size allocation has explicit FIXME for sanity limits; nuanced behavior around version/language/time matching can diverge from Windows edge cases.
- **Study notes:** Search order is Component -> Registry -> INI -> Directory locator. Deferred DrLocator recursion is guarded by `locator->Seen` to avoid cycles. `SourceDir` updates trigger `msi_reset_source_folders`.

### `sources/gaming/wine/dlls/msi/assembly.c`
- **Purpose:** Handles assembly metadata loading, install/uninstall to GAC/WinSxS caches, and publish/unpublish registry bookkeeping.
- **Important symbols/configuration:** `init_assembly_caches`, `msi_destroy_assembly_caches`, `msi_load_assembly`, `msi_install_assembly`, `msi_uninstall_assembly`, `ACTION_MsiPublishAssemblies`, `ACTION_MsiUnpublishAssemblies`; CLR cache arrays and fusion DLL handles.
- **Dependencies:** `mscoree.dll`, `fusion.dll` exports, `IAssemblyCache`/`IAssemblyEnum` COM interfaces, MSI tables (`MsiAssembly`, `MsiAssemblyName`), registry.
- **Integration role:** Bridges MSI component actions with .NET/Win32 assembly servicing and installer registration descriptors.
- **Risks:** Dynamic export loading is brittle across runtime versions; partial failures may only warn; behavior depends on correct CLR version detection and cache availability.
- **Study notes:** Distinguishes global vs local assemblies (`application` field). Publishes base85-encoded product/component descriptors into machine/user hive paths based on install context.

### `sources/gaming/wine/dlls/msi/automation.c`
- **Purpose:** Implements COM Automation (`IDispatch`) layer for Windows Installer objects (Installer, Session, Database, View, Record, SummaryInfo, StringList).
- **Important symbols/configuration:** `struct automation_object`, `tid_ids`, `AutomationObject_Invoke`, per-object `*_invoke` handlers, `create_msiserver`, `create_session`, type library loader (`get_typeinfo`).
- **Dependencies:** OLE Automation (`IDispatch`, `ITypeLib`, `ITypeInfo`), `msiserver.tlb`/registered typelib, MSI public APIs, registry APIs for `RegistryValue`.
- **Integration role:** Exposes MSI engine to script/COM clients (VBScript/JScript/automation host scenarios).
- **Risks:** Several methods are stubs (`FIXME`) and return placeholder behavior; loose `IDispatch*` casting assumptions for method args; lifetime coupling of session/installer pointers is subtle.
- **Study notes:** Includes custom `DispGetParam_CopyOnly` to preserve ambiguous variant types. `Invoke` enriches COM exceptions with parameter-name metadata when possible.

### `sources/gaming/wine/dlls/msi/classes.c`
- **Purpose:** Loads class/progid/extension/mime/appid metadata from MSI tables and performs register/unregister actions in registry.
- **Important symbols/configuration:** `load_*` graph (`load_class`, `load_progid`, `load_extension`, `load_mime`, etc.), `load_classes_and_such`, action entrypoints `ACTION_Register*`/`ACTION_Unregister*`, `register_verb`.
- **Dependencies:** MSI tables (`Class`, `ProgId`, `Extension`, `Verb`, `MIME`, `AppId`), feature/component state APIs, registry (`HKCR`) operations.
- **Integration role:** Implements shell/COM association side effects during install/remove phases.
- **Risks:** Deletes full registry trees/keys (possible over-removal if shared/customized); relation resolution can be ambiguous with multi-key class rows; extension-removal logic appears fragile when multiple extensions share a ProgID.
- **Study notes:** Decision gates are mostly feature-action driven, not only component-action driven. Supports advertised verb command metadata via MSI-specific multi-string values.

### `sources/gaming/wine/dlls/msi/cond.y`
- **Purpose:** Bison grammar + lexer for MSI condition language evaluation (`MsiEvaluateCondition*`).
- **Important symbols/configuration:** Grammar rules for logical/comparison/substr operators, `value` resolution (`property`, `%env`, `$/?/&/!` state operators), `compare_int`, `compare_string`, `compare_substring`, `MSI_EvaluateConditionW`.
- **Dependencies:** MSI property/state APIs, Bison/Flex-style parser interface, Wine list utilities for tracked allocations, remote handle RPC fallback.
- **Integration role:** Core evaluator used across action conditions, feature logic, and sequencing checks.
- **Risks:** Numeric tokenization accepts `-`/`.` patterns but numeric conversion uses `wcstol` (edge-case coercion); behavior for null/empty operands is intentionally non-obvious and can surprise callers.
- **Study notes:** Empty condition returns `MSICONDITION_NONE`; parser failure returns `MSICONDITION_ERROR`. Memory tracking is explicit and cleaned after parse, with warnings if leaked in non-error paths.

### `sources/gaming/wine/dlls/msi/create.c`
- **Purpose:** Implements SQL `CREATE TABLE` view node in MSI query engine.
- **Important symbols/configuration:** `struct create_view`, `CREATE_execute`, `CREATE_CreateView`, `check_columns`, `create_ops`.
- **Dependencies:** MSI DB/query internals (`MSIVIEW`, `column_info`, `msi_create_table`), query planner (`query.h`).
- **Integration role:** Non-row-producing execution node used by parser/planner when handling table creation statements.
- **Risks:** Most view operations intentionally return `ERROR_FUNCTION_FAILED`; callers must only use supported op path (`execute`). Validation is limited to duplicate columns and temp/non-temp key consistency.
- **Study notes:** `hold` and temporary-table flags alter whether execution actually materializes the table and whether persistence flag is false/true.

### `sources/gaming/wine/dlls/msi/custom.c`
- **Purpose:** Executes MSI custom actions (DLL/EXE/script/property/set-target/etc.), including deferred/commit/rollback scheduling and async lifecycle.
- **Important symbols/configuration:** `ACTION_CustomAction`, `CUSTOM_ACTION_TYPE_MASK`, per-type handlers (`HANDLE_CustomType*`), `defer_custom_action`, `set_deferred_action_props`, `ACTION_FinishCustomActions`, RPC helpers for out-of-proc/custom-arch execution.
- **Dependencies:** MSI tables (`CustomAction`, `Binary`, `Error`), process/thread APIs, RPC, named pipes, COM storage (`IStorage`), script bridge (`call_script`), msiexec embedding for server process.
- **Integration role:** Primary dispatcher for all custom action semantics in install UI/execute/rollback/commit scripts.
- **Risks:** High-complexity concurrency and cross-process coordination; several flags only partially handled (`NoImpersonate`, `TSAware` warnings); command execution and script loading from package content are security-sensitive.
- **Study notes:** Deferred payload format is `[CustomActionData<=>UserSID<=>ProductCode]Action`. Supports architecture-aware custom action servers (32/64-bit) and tracks pending/running actions for end-of-sequence cleanup.

