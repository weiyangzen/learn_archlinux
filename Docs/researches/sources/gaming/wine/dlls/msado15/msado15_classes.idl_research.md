# Research: sources/gaming/wine/dlls/msado15/msado15_classes.idl

Source group: `group-019048-1e46f67e4e7b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/msado15/Makefile.in`
**Purpose:** Build definition for `msado15.dll` in Wine.

**Important symbols/configuration:**
- `MODULE = msado15.dll`
- `IMPORTS = oleaut32 ole32`
- `SOURCES` includes core COM/ADO implementation files plus IDL inputs.

**Dependencies:** OLE Automation and COM base libs (`oleaut32`, `ole32`).

**Integration role:** Declares compilation/link inputs for the whole ADODB compatibility DLL.

**Risks:** Build/source list drift (new code not added here won’t ship).

**Study notes:** Use this as the file-level map of implementation units.


## FILE: `sources/gaming/wine/dlls/msado15/client_cursor.c`
**Purpose:** In-memory client rowset/cursor implementation over OLE DB rowset-style interfaces.

**Important symbols/configuration:**
- `struct rowset` implements `IRowsetExactScroll`, `IColumnsInfo`, `IRowsetChange`, `IAccessor`, `IRowsetInfo`.
- `struct accessor` stores binding arrays.
- `dbtype_free()` and `dbtype_size()` manage DBTYPE lifecycle/sizing.
- `create_client_cursor()` builds a synthetic rowset from `DBCOLUMNINFO`.

**Dependencies:**
- OLE DB interfaces (`IRowset*`, `IAccessor`, `IDataConvert`).
- Conversion COM class `CLSID_OLEDB_CONVERSIONLIBRARY`.
- COM allocation rules (`CoTaskMemAlloc`, `SysFreeString`, `VariantClear`, etc.).

**Integration role:** Backend for disconnected/newly built recordsets (not provider-backed), used by `recordset.c` when creating local tables.

**Risks:**
- Many methods are partial (`E_NOTIMPL`) despite advertising related capabilities.
- Property reporting may overstate support (`IRowsetUpdate` flag true even when behavior is limited).
- Type conversion and binding ordinal handling are correctness-sensitive.

**Study notes:** Focus on `GetData/SetData`, accessor creation, row navigation (`GetNextRows`/bookmarks), and memory cleanup in `Release`.


## FILE: `sources/gaming/wine/dlls/msado15/command.c`
**Purpose:** COM implementation of ADO `_Command`, `Parameters`, and `_Parameter`.

**Important symbols/configuration:**
- `struct command` holds command text/type, active connection, and parameter list.
- `struct parameter` holds metadata/value (`datatype`, `direction`, `size`, `VARIANT value`).
- `Command_create()` is the class constructor.
- `command_put_CommandType()` validates enum values.

**Dependencies:**
- Type info dispatch helpers via `get_typeinfo(...)`.
- Wine `list` for parameter collection.
- ADO connection interface for `ActiveConnection`.

**Integration role:** Exposes scripting/automation-facing command object model; currently largely metadata container.

**Risks:**
- `Execute()` is `E_NOTIMPL` (major functional gap).
- Many collection/property methods missing (`get_Item`, `_NewEnum`, timeout/prepared/etc.).
- `CreateParameter` does not deeply validate inputs.

**Study notes:** Treat as a scaffold: automation plumbing is present; database execution pipeline is not.


## FILE: `sources/gaming/wine/dlls/msado15/connection.c`
**Purpose:** COM implementation of ADO `_Connection`, including connection points and construction interface.

**Important symbols/configuration:**
- `struct connection` stores state/timeouts/provider/mode/location/session/DSO.
- `connection_Open()` uses `IDataInitialize` + `IDBInitialize` + session creation.
- `ADOConnectionConstruction15_WrapDSOandSession()` configures DBINIT properties and binds DSO/session.
- Default provider initialized to `"MSDASQL"`.

**Dependencies:**
- OLE DB initialization/session APIs (`MSDAINITIALIZE`, `IDBCreateSession`).
- `IDBSchemaRowset` for `OpenSchema(adSchemaTables)`.
- `Recordset_create()` for `Connection.Execute`.

**Integration role:** Central provider/session owner feeding recordsets and schema rowsets; also event sink registration via `IConnectionPoint`.

**Risks:**
- Many transactional and metadata methods are stubs (`BeginTrans`, `Errors`, etc.).
- Connection event interfaces partially implemented (enum/getters missing).
- Username/password parameters noted but not fully integrated in open flow.

**Study notes:** Key path is `Open -> WrapDSOandSession -> Execute/OpenSchema`; track state transitions (`adStateClosed/Open`).


## FILE: `sources/gaming/wine/dlls/msado15/main.c`
**Purpose:** DLL class factory/typeinfo hub for `msado15.dll`.

**Important symbols/configuration:**
- Generic `msadocf` class factory wrapping object-specific creators.
- `DllGetClassObject()` maps CLSIDs: Connection, Recordset, Stream, Command.
- `load_typelib()` loads ADODB type library (`LIBID_ADODB`, version 2.8).
- `get_typeinfo()` caches `ITypeInfo` by enum `tid_t`.

**Dependencies:**
- COM class factory infrastructure.
- Registered ADODB typelib availability.

**Integration role:** Entry point for COM activation and automation dispatch metadata across all objects.

**Risks:**
- Runtime dependence on registered type library (failure breaks `IDispatch` behavior).
- Static cache lifetime/cleanup is implicit.

**Study notes:** When dispatch calls fail, inspect typelib loading and GUID-to-`tid` mapping first.


## FILE: `sources/gaming/wine/dlls/msado15/msado15.spec`
**Purpose:** Wine export definition for the DLL’s COM entry points.

**Important symbols/configuration:**
- Private stdcall exports: `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.

**Dependencies:** Wine loader/export mechanism.

**Integration role:** Declares externally visible DLL contract for COM registration/activation.

**Risks:** Missing/incorrect export signatures would block COM loading.

**Study notes:** Keep synchronized with implementation and IDL-generated registration behavior.


## FILE: `sources/gaming/wine/dlls/msado15/msado15_classes.idl`
**Purpose:** COM class registration metadata for ADODB coclasses.

**Important symbols/configuration:**
- `Command`, `Connection`, `Recordset`, `Stream` coclasses with canonical ADODB CLSIDs/progids.
- Threading model: `apartment` for Command/Connection, `both` for Recordset/Stream.
- `#pragma makedep register` for build-time registration generation.

**Dependencies:** IDL compilation/registration pipeline.

**Integration role:** Defines class identities used by `DllGetClassObject` and external COM clients.

**Risks:** CLSID/progid mismatch vs native ADODB breaks compatibility.

**Study notes:** Verify GUID/progid parity when debugging app compatibility issues.


## FILE: `sources/gaming/wine/dlls/msado15/msado15_private.h`
**Purpose:** Internal shared declarations for msado15 module units.

**Important symbols/configuration:**
- Factory prototypes: `Command_create`, `Connection_create`, `Recordset_create`, `Stream_create`.
- Cursor helpers: `create_client_cursor`, `create_server_cursor`.
- `tid_t` enum for `get_typeinfo`.
- `MAKE_ADO_HRESULT(err)` macro for FACILITY_CONTROL mapping.
- `dbtype_free()` declaration.

**Dependencies:** Central include for internal cross-file coupling.

**Integration role:** Common ABI contract within the DLL.

**Risks:** Enum/order mismatch with `tid_ids` in `main.c` can cause wrong typeinfo dispatch.

**Study notes:** Treat as authoritative for object creation and shared helper signatures.


## FILE: `sources/gaming/wine/dlls/msado15/msado15_tlb.idl`
**Purpose:** Type library build wrapper for ADODB backcompat interfaces.

**Important symbols/configuration:**
- `#pragma makedep regtypelib`
- Includes `msado15_backcompat.idl`.

**Dependencies:** IDL/type library generation toolchain.

**Integration role:** Produces typelib registration artifacts consumed by automation/typeinfo code.

**Risks:** If backcompat IDL diverges, runtime dispatch and scripting signatures can drift.

**Study notes:** Coupled directly to `LoadRegTypeLib(..., 2, 8, ...)` in `main.c`.


## FILE: `sources/gaming/wine/dlls/msado15/recordset.c`
**Purpose:** Core ADO `_Recordset` implementation, field collections/properties, navigation, update, find/seek, and OLE DB rowset adaptation.

**Important symbols/configuration:**
- `struct recordset` aggregates COM interfaces plus rowset/accessor/cache/property state.
- `struct field` / `struct fields` implement ADO `Field` and `Fields`.
- Cursor cache engine: `cache_get`, `cache_release`, bookmark helpers.
- Accessor cache via RB-tree (`hacc_cache_elem`) for repeated field projections.
- Open path:
  - Local schema-defined recordset -> `create_client_cursor`.
  - Provider-backed recordset -> `get_rowset(...)` then `create_server_cursor(...)` (for server cursor mode).
- `recordset_Supports()` maps ADO capabilities to rowset properties.
- `rsconstruction_put_Rowset()` binds external rowset and introspects DBPROP metadata.

**Dependencies:**
- Heavy OLE DB surface: `IRowset`, `IRowsetLocate`, `IRowsetFind`, `IRowsetChange`, `IRowsetUpdate`, `IRowsetIndex`, `IRowsetCurrentIndex`, `IColumnsInfo`, `IAccessor`, `IRowsetInfo`.
- Connection/session via `ADOConnectionConstruction15`.
- Wine `rbtree` and ADODB typeinfo dispatch.

**Integration role:** Main behavior engine for data access in this DLL; consumers typically interact with this object most.

**Risks:**
- Large partial implementation surface (`E_NOTIMPL` in many ADO APIs).
- Complex state machine (current row, BOF/EOF, bookmark, edit mode, cache direction) is bug-prone.
- Capability detection relies on provider property accuracy; fallbacks may produce subtle behavior differences.
- Multiple sentinel patterns (`NO_INTERFACE`) require careful release/branch handling.

**Study notes:** Prioritize understanding:
1. Lifecycle (`Open`/`Close`/`Release` cleanup),
2. Navigation/cache/bookmark interactions,
3. Update flow (`SetData` + optional `IRowsetUpdate` commit/undo),
4. Accessor caching and field mapping,
5. Property-driven feature gating (`Supports`, lock/cursor adjustments).

