# Research: sources/gaming/wine/dlls/msdaps/row_server.idl

Source group: `group-019065-38abd73f5e37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/msdaps/Makefile.in`
- **Purpose:** Build definition for `msdaps.dll` (Wine OLE DB provider/proxy support module).
- **Important symbols/config:** `MODULE=msdaps.dll`; `IMPORTS=uuid oleaut32 ole32 rpcrt4 advapi32`; sources include core init (`main.c`), RPC/COM IDL (`msdaps.idl`, `row_server.idl`), server/proxy logic (`row_server.c`), and user marshal helpers (`usrmarshal.c`).
- **Build/marshalling config:** `dlldata_EXTRADEFS` sets proxy DLL registration macros (`WINE_REGISTER_DLL`, `PROXY_CLSID=CLSID_PSFactoryBuffer`, `ENTRY_PREFIX=msdaps_`); `--packing=2` for `i386` and `arm` IDL alignment compatibility.
- **Integration role:** Wires MIDL-generated proxy/stub code with hand-written COM wrappers and marshal helpers.
- **Risks:** ABI fragility if packing or proxy CLSID macros diverge from IDL/runtime expectations.

## `sources/gaming/wine/dlls/msdaps/main.c`
- **Purpose:** DLL entry/export bridge plus class-factory dispatch for Wine row/rowset server and proxy classes.
- **Important symbols:** `DllMain`, `DllGetClassObject`, `DllCanUnloadNow`, `DllRegisterServer`, `DllUnregisterServer`; local `cf` class-factory type and static factories `row_server_cf`, `row_proxy_cf`, `rowset_server_cf`, `rowset_proxy_cf`.
- **Behavior:** `DllGetClassObject` intercepts Wine-specific CLSIDs (`CLSID_wine_row_*`) and otherwise delegates to generated `msdaps_DllGetClassObject`.
- **Dependencies:** `row_server.h` creators (`create_row_server`, `create_row_marshal`, `create_rowset_server`, `create_rowset_marshal`), COM base APIs, Wine debug infra.
- **Integration role:** Central router between COM activation and implementation objects from `row_server.c`.
- **Risks:** `CF_AddRef/Release` are hardcoded (`2/1`), acceptable for static factory pattern but nonstandard; `CF_CreateInstance` ignores aggregation checks itself and relies on callee behavior.

## `sources/gaming/wine/dlls/msdaps/msdaps.idl`
- **Purpose:** Declares proxy/stub registration anchor coclass for this DLL.
- **Important symbols/config:** `#pragma makedep proxy`, `#pragma makedep register`; coclass `PSFactoryBuffer` with UUID `06210e88-01f5-11d1-b512-0080c781c384`.
- **Dependencies:** `oledb.idl` for OLE DB interface/type universe.
- **Integration role:** Enables generated proxy DLL plumbing and registration metadata.
- **Risks:** UUID overlap with same PSFactoryBuffer declaration in `row_server.idl` means consistency is required; accidental drift would break marshalling registration.

## `sources/gaming/wine/dlls/msdaps/msdaps.spec`
- **Purpose:** Wine export specification for private COM entry points.
- **Important symbols:** Private stdcall exports for `DllCanUnloadNow`, `DllGetClassObject`, `DllRegisterServer`, `DllUnregisterServer`.
- **Integration role:** Ensures loader-visible export surface expected by COM registration/runtime.
- **Risks:** Mis-specified calling convention or visibility would break COM activation/registration flows.

## `sources/gaming/wine/dlls/msdaps/row_server.c`
- **Purpose:** Core implementation of Wine row/rowset server-proxy architecture plus custom `IMarshal` adapter to move `IWineRowServer` across COM boundaries.
- **Important symbols:**
- `db_type_size()` maps selected `DBTYPE` to byte widths.
- `server` (`IWineRowServer`) forwards to inner OLE DB object (`inner_unk`) for `IRow`, `IRowChange`, `IRowset`, `IRowsetLocate`, `IRowsetInfo`, `IAccessor` operations.
- `row_proxy` exposes `IRow`/`IRowChange`; `rowset_proxy` exposes `IRowsetLocate`/`IRowsetInfo`/`IAccessor`.
- `marshal` object implements `IMarshal` and unmarshals into appropriate proxy class via `create_proxy()`.
- Factory helpers: `create_row_server`, `create_rowset_server`, `create_row_marshal`, `create_rowset_marshal`.
- **Dependencies:** COM (`CoMarshalInterface`, `CoUnmarshalInterface`, `CoCreateInstance`), OLE DB interfaces and structs, GUIDs from generated headers, Wine memory/debug utilities.
- **Integration role:** Runtime bridge that lets remote/local OLE DB row/rowset objects be surfaced as local proxies while preserving interface semantics.
- **Risks:**
- Extensive `E_NOTIMPL` stubs (`GetSourceRowset`, `RestartPosition`, bookmarks/hash, referenced rowset/spec, accessor AddRef, etc.) leave partial interface coverage.
- Data marshalling copies raw bytes into/out of `VARIANT` storage (`V_I1`/`memcpy`) and relies on `db_type_size`; unsupported/complex types or length mismatches can corrupt behavior.
- Some allocations (`CoTaskMemAlloc`) are unchecked before use in multiple paths.
- Aggregation generally unsupported in proxy paths (`CLASS_E_NOAGGREGATION`).
- **Study notes:** Trace logs (`WINE_DEFAULT_DEBUG_CHANNEL(oledb)`) are rich and useful for callflow reconstruction; focus first on `server_Open`, `marshal_UnmarshalInterface`, and `rowsetlocate_GetData` for end-to-end behavior.

## `sources/gaming/wine/dlls/msdaps/row_server.idl`
- **Purpose:** Defines `IWineRowServer` RPC contract and coclasses for Wine row/rowset server/proxy activation.
- **Important symbols/config:**
- Interface `IWineRowServer` UUID `38248178-cf6d-11de-abe5-000c2916d865`.
- RPC structs `wine_getcolumns_in/out`, `wine_setcolumns_in`.
- Methods mirror slices of `IRow`, `IRowChange`, `IRowset`, `IRowsetLocate`, `IRowsetInfo`, `IAccessor`, plus local-only `SetInnerUnk` and `GetMarshal`.
- Coclasses: `wine_row_server`, `wine_row_proxy`, `wine_rowset_server`, `wine_rowset_proxy`.
- `cpp_quote` extern creator declarations link generated code to C implementations.
- **Dependencies:** `oledb.idl` types and interfaces; MIDL proxy/register generation.
- **Integration role:** Contract boundary enabling generated marshalling and CLSID/IID definitions used by `main.c` and `row_server.c`.
- **Risks:** Mixed `[local]` and remote methods require strict caller discipline; pointer/size attributes (notably `size_is(,(ULONG)cRows)` patterns) are subtle and error-prone if implementation assumptions drift.

## `sources/gaming/wine/dlls/msdaps/usrmarshal.c`
- **Purpose:** Hand-written proxy/stub helpers for many OLE DB interfaces, mainly to preserve `IErrorInfo`, flatten complex params, and inject Wine row/rowset server marshalling where needed.
- **Important symbols/patterns:**
- Repeated proxy/stub wrappers for interfaces like `IDBCreate*`, `IDBProperties`, `IBindResource`, `ICreateRow`, `IAccessor`, `IRowsetInfo`, `ICommand*`, async and error-record interfaces.
- Error propagation pattern: call `*_Remote..._Proxy`, then `SetErrorInfo` if returned `IErrorInfo*` exists.
- Property-status flattening pattern: allocate temporary `DBPROPSTATUS[]`, round-trip remote call, copy status back into nested property sets.
- Critical integration hooks: `IBindResource_Bind_Stub`, `ICreateRow_CreateRow_Stub`, `ICommand_Execute_Stub` create Wine row/rowset servers and pass their marshal object as outer unknown to obtain proxy-capable results.
- **Dependencies:** Generated remote proxy entrypoints, OLE DB COM interfaces, `row_server.h` creators, COM error APIs.
- **Integration role:** Compatibility layer between standard OLE DB RPC patterns and Wine’s row/rowset proxy model.
- **Risks:**
- Very large number of explicit `E_NOTIMPL` stubs across advanced interfaces (schema, row position, transactions, columns metadata, parameter metadata, view APIs, etc.).
- Manual status/error and array bookkeeping has high maintenance risk.
- Aggregation frequently rejected.
- **Study notes:** High-value implemented paths are command/session/property operations plus bind/create row and accessor/property wrappers; stubbed regions can be triaged by application compatibility needs.

