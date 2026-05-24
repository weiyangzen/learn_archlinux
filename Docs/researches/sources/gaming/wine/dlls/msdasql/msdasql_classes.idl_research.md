# Research: sources/gaming/wine/dlls/msdasql/msdasql_classes.idl

Source group: `group-019066-78bb42cf303a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/gaming/wine/dlls/msdasql/Makefile.in`
- Purpose: Builds Wine’s `msdasql.dll` (OLE DB provider over ODBC).
- Important config: `MODULE = msdasql.dll`; `IMPORTS = uuid ole32 oleaut32 odbc32`; `EXTRADLLFLAGS = -Wb,--prefer-native`; sources are `msdasql_main.c` + `session.c` + resource/IDL.
- Dependencies: COM/OLE (`ole32`, `oleaut32`), GUIDs (`uuid`), ODBC runtime (`odbc32`).
- Integration role: Wires provider runtime, registration metadata, and COM class definitions into one DLL.
- Risks: `--prefer-native` may change behavior if a native `msdasql.dll` is present; test expectations can differ between builtin/native paths.
- Study notes: This file is the quickest map of module boundaries and link-time dependencies.

### FILE: `sources/gaming/wine/dlls/msdasql/msdasql.rc`
- Purpose: Resource script that injects registry data during DLL registration.
- Important config: `2 WINE_REGISTRY msdasql.rgs`; `@makedep` tracks `msdasql.rgs`.
- Dependencies: Wine resource/registration tooling.
- Integration role: Bridges build output with COM registration data consumed by `DllRegisterServer`.
- Risks: If `msdasql.rgs` is incomplete, COM activation may partially work even if code is correct.
- Study notes: Very small but critical for discoverability via COM.

### FILE: `sources/gaming/wine/dlls/msdasql/msdasql.rgs`
- Purpose: Declares CLSID registry entries for provider class.
- Important symbols/config: Registers `HKCR\CLSID\{c8b522cb-5cf3-11ce-ade5-00aa0044773d}` with display name `MSDASQL`; sets `OLEDB_SERVICES = 0xFFFFFFFF`; provider description string.
- Dependencies: Windows/Wine registry + OLE DB class activation.
- Integration role: Enables consumers to instantiate provider by CLSID/ProgID mapping.
- Risks: Enumerator CLSID (`...2cd...`) is not present here; if not registered elsewhere, enumerator activation may fail.
- Study notes: Compare with IDL coclass list to ensure registration parity.

### FILE: `sources/gaming/wine/dlls/msdasql/msdasql.spec`
- Purpose: Declares exported DLL entrypoints.
- Important symbols: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer` (all `-private` stdcall).
- Dependencies: Wine spec export mechanism + COM loader expectations.
- Integration role: Exposes canonical COM server lifecycle functions.
- Risks: `DllCanUnloadNow` appears exported but not implemented in provided C source snippet; verify in full tree/link stage.
- Study notes: Good checklist for required COM server surface.

### FILE: `sources/gaming/wine/dlls/msdasql/msdasql_classes.idl`
- Purpose: Defines COM coclasses and ProgIDs.
- Important symbols/config: `MSDASQL` CLSID `{c8b522cb-...73d}` and `MSDASQLEnumerator` CLSID `{c8b522cd-...73d}`; `threading(both)`; `progid` + `vi_progid`; `#pragma makedep register`.
- Dependencies: MIDL/IDL generation pipeline, COM registration metadata generation.
- Integration role: Authoritative class identity definitions consumed by code and registration.
- Risks: Threading model claims `both`, but implementation quality for thread-safety is mixed (many stubs/static factories).
- Study notes: Treat this as source of truth for CLSIDs/ProgIDs.

### FILE: `sources/gaming/wine/dlls/msdasql/msdasql_main.c`
- Purpose: Core COM server/data-source implementation: class factories, provider object, DB init/property handling, and a minimal sources enumerator rowset.
- Important symbols/config:
- `DllGetClassObject` routes CLSIDs to two static class factories.
- Provider object `struct msdasql` implements `IUnknown`, `IDBProperties`, `IDBInitialize`, `IDBCreateSession`, `IPersist`.
- `dbproperties[]` maps OLE DB init property names to `DBPROPID` and `VARTYPE`.
- `dbinit_Initialize()` composes ODBC connection string (`DSN` + provider string) and calls `SQLDriverConnectW`.
- Enumerator path: `struct msdasql_enum` (`ISourcesRowset`) + minimal `IRowset`/`IAccessor` stubs.
- Dependencies: ODBC APIs (`SQLAllocHandle`, `SQLDriverConnectW`, diagnostics), OLE DB COM interfaces/types, Wine debug macros.
- Integration role: Entrypoint from COM activation into live ODBC-backed datasource/session creation (`create_db_session` from `session.c`).
- Risks:
- High stub density (`FIXME`, `E_NOTIMPL`) means partial provider behavior.
- `dbprops_GetProperties()` reads `rgPropertyIDSets[0]` without guarding `cPropertyIDSets==0`.
- `struct msdasql_prop` uses `VARTYPE id` for property IDs (type mismatch vs `DBPROPID`).
- Weak error checks around ODBC handle allocation and partial cleanup paths.
- Enumerator rowset is mostly placeholder (`DB_S_ENDOFROWSET`, fake accessor handle).
- Study notes: Start here for activation/init flow, then follow session/command path in `session.c`.

### FILE: `sources/gaming/wine/dlls/msdasql/msdasql_private.h`
- Purpose: Internal cross-file interface.
- Important symbols: `create_db_session(...)`; `dump_sql_diag_records(...)`.
- Dependencies: Shared ODBC/OLE DB types included in C units.
- Integration role: Connects datasource layer (`msdasql_main.c`) to session/command layer (`session.c`).
- Risks: Minimal; correctness depends on callers honoring ownership/lifetime.
- Study notes: This header defines the module seam.

### FILE: `sources/gaming/wine/dlls/msdasql/session.c`
- Purpose: Session/command/rowset implementation over ODBC, including metadata/property plumbing.
- Important symbols/config:
- `msdasql_session` implements `IGetDataSource`, `IOpenRowset`, `ISessionProperties`, `IDBCreateCommand`, `ITransactionJoin`, `ITransaction`.
- `command` implements `ICommandText`, `ICommandProperties`, `IColumnsInfo`, `IConvertType`, `ICommandPrepare`, `ICommandWithParameters`.
- `msdasql_rowset` implements `IRowset`, `IRowsetInfo`, `IColumnsInfo`, `IAccessor`, `IColumnsRowset`.
- `command_Execute()` runs `SQLExecDirectW`; if SQL starts with `"select "`, wraps result in rowset object.
- `rowset_colsinfo_GetColumnInfo()` maps ODBC column metadata to OLE DB `DBCOLUMNINFO`.
- `msdasql_init_props[]` seeds many provider/rowset property defaults.
- Dependencies: ODBC statement/metadata APIs, OLE DB interfaces, COM lifetime model.
- Integration role: Main execution plane after datasource initialization; turns SQL text into rowset + metadata surfaces.
- Risks:
- Many unimplemented operations (`E_NOTIMPL`) across row fetching, accessors, transactions, parameter APIs.
- `command_Execute()` treats only `SQL_SUCCESS` as success (not `SQL_SUCCESS_WITH_INFO`).
- `command_prop_GetProperties()` has likely index/value bugs in selective-property branch (`i/j/k` mixups, wrong target index).
- `sqltype_to_bindtype()` maps `SQL_DATE` and `SQL_TIME` to unexpected DBTYPEs (possible swap risk).
- Some allocations/copies lack robust failure checks (e.g., `command->properties` malloc not checked before `memcpy`).
- Study notes: Best file for compatibility gap analysis; focus on `FIXME` paths and property-mapping correctness first.

