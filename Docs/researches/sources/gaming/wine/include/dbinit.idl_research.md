# Research: sources/gaming/wine/include/dbinit.idl

Source group: `group-019925-00ce63be9198`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/d3dx9tex.h`
- **Purpose:** Declares D3DX9 texture/image utility API surface (image info, load/save surfaces/volumes/textures, filtering/filling, normal-map generation) for Wine compatibility with Direct3D 9-era apps.
- **Important symbols/config:** `D3DX_FILTER_*`, `D3DX_SKIP_DDS_MIP_LEVELS(...)`, `D3DX_NORMALMAP_*`, channel flags, `D3DXIMAGE_FILEFORMAT`, `D3DXIMAGE_INFO`, callback typedefs `LPD3DXFILL2D/3D`.
- **Dependencies:** `d3dx9.h`; heavy use of D3D9 COM types (`IDirect3DDevice9`, `IDirect3DTexture9`, etc.), Win32 types (`HMODULE`, `RECT`, `PALETTEENTRY`).
- **Integration role:** Header-level contract for ANSI/Unicode (`A/W`) and in-memory/resource/file variants; central for loaders/converters used by game engines and asset pipelines.
- **Risks:** Very broad API matrix (file/resource/memory + Ex variants) increases ABI/behavior parity risk; filter/mip flag semantics must exactly match native D3DX behavior.
- **Study notes:** Treat as declarations-only; implementation lookup should focus on parameter validation paths, format conversion, mip generation, and A/W thunk consistency.

## `sources/gaming/wine/include/d3dx9xof.h`
- **Purpose:** Declares D3DX `.x` file COM interfaces for loading/enumerating/saving hierarchical mesh/template data.
- **Important symbols/config:** `D3DXF_FILEFORMAT_*`, `D3DXF_FILELOADOPTIONS`, `D3DXF_FILELOADRESOURCE/MEMORY`; COM IIDs for `ID3DXFile*`; `D3DXFERR_*` HRESULT family.
- **Dependencies:** `d3dx9.h`, COM base (`IUnknown`, `GUID`, `REFIID` conventions).
- **Integration role:** Compatibility layer for legacy DirectX `.x` content import/export and template registration in old game tooling/runtime paths.
- **Risks:** COM lifetime/ownership correctness is critical; `Lock/Unlock` and object graph traversal can easily diverge from native behavior.
- **Study notes:** Verify method ordering and IID fidelity first; then test common flows (`D3DXFileCreate` -> enum object -> child/data traversal).

## `sources/gaming/wine/include/davclnt.h`
- **Purpose:** Defines minimal WebDAV client auth/path-conversion API (`davclnt`) used by Windows-compatible networking stacks.
- **Important symbols/config:** auth scheme bitflags (`DAV_AUTHN_SCHEME_*`), callback credential structs (`DAV_CALLBACK_CRED`), callback typedefs, `DavGetHTTPFromUNCPath`, `DavGetUNCFromHTTPPath`, auth callback register/unregister.
- **Dependencies:** Win32 scalar/string types (`DWORD`, `LPWSTR`, `LPCWSTR`, `PVOID`).
- **Integration role:** Bridge between UNC paths and WebDAV URLs plus pluggable auth prompt/caching behavior.
- **Risks:** Sensitive credential memory handling and callback ownership/freeing (`PFNDAVAUTHCALLBACK_FREECRED`) can cause leaks/security issues if mismatched.
- **Study notes:** Confirm exact buffer-length semantics for path conversion and callback lifecycle in implementation/tests.

## `sources/gaming/wine/include/dbccmd.idl`
- **Purpose:** OLE DB IDL for `IDBCreateCommand`, enabling providers/sessions to create command objects.
- **Important symbols/config:** Interface UUID `0c733a1d-...`; local method `CreateCommand`; RPC surrogate `RemoteCreateCommand` with `IErrorInfo**`.
- **Dependencies:** COM/OLE DB IDL ecosystem (`IUnknown`, `REFIID`, `iid_is`, `IErrorInfo`).
- **Integration role:** MIDL-generated proxy/stub contract for remoted command creation.
- **Risks:** `call_as` dual-method pattern requires strict marshaling parity; wrong `riid` handling breaks cross-apartment/provider interop.
- **Study notes:** Compare generated headers/proxies against Microsoft OLE DB definitions for UUID/method signature exactness.

## `sources/gaming/wine/include/dbcses.idl`
- **Purpose:** OLE DB IDL for `IDBCreateSession`, creating DB session objects from data-source objects.
- **Important symbols/config:** UUID `0c733a5d-...`; `CreateSession` and `RemoteCreateSession` pattern.
- **Dependencies:** COM/OLE DB IDL base types.
- **Integration role:** Core construction step in OLE DB object chain (data source -> session).
- **Risks:** Same `call_as` remoting/marshaling correctness concerns as `dbccmd.idl`.
- **Study notes:** Validate interface inheritance and vtable slot ordering in generated artifacts.

## `sources/gaming/wine/include/dbdsad.idl`
- **Purpose:** OLE DB admin interface `IDBDataSourceAdmin` for creating/destroying/modifying data sources and querying creation properties.
- **Important symbols/config:** UUID `0c733a7a-...`; property-centric methods with `DBPROPSET`, `DBPROPINFOSET`, `DBPROPIDSET`, `DBPROPSTATUS`; complex remote variants carrying offset/count buffers.
- **Dependencies:** OLE DB property model types and COM remoting metadata attributes (`size_is`, `unique`, `annotation`).
- **Integration role:** Administrative/configuration contract for provider setup and mutable datasource metadata.
- **Risks:** High marshaling complexity (multi-buffer offset arrays) can cause memory corruption or incompatible wire format if any size/count contract is wrong.
- **Study notes:** Prioritize RPC boundary tests for `RemoteGetCreationProperties`; verify descriptor-buffer offset math.

## `sources/gaming/wine/include/dbgeng.h`
- **Purpose:** Large COM API surface for Debug Engine (`dbgeng`) clients, controls, symbols, data spaces, callbacks, and system objects.
- **Important symbols/config:** Dozens of `IID_*`; engine/session/status flags (`DEBUG_ENGOPT_*`, `DEBUG_STATUS_*`, `DEBUG_CES_*`, etc.); core structs (`DEBUG_STACK_FRAME`, `DEBUG_VALUE`, `DEBUG_SYMBOL_ENTRY`, etc.); versioned interfaces `IDebugClient`..`IDebugClient7`, `IDebugControl`..`IDebugControl4`, `IDebugSymbols`..`IDebugSymbols3`.
- **Dependencies:** `objbase.h`, COM ABI macros (`DECLARE_INTERFACE_`), WinDbg/NT debugging types (`EXCEPTION_RECORD64`, `ULONG64`, etc.).
- **Integration role:** ABI contract enabling debugger frontends/extensions to talk to Wine’s dbgeng-compatible backend.
- **Risks:** Extremely high ABI fragility from interface versioning and strict method order; A/W method duplication and conditional `__ms_va_list` blocks can cause compiler/platform divergence; any signature mismatch breaks binary compatibility.
- **Study notes:** For implementation tracing, segment by subsystem (client/control/symbol/data spaces). Validate GUIDs and vtable layouts before behavior-level debugging.

## `sources/gaming/wine/include/dbghelp.h`
- **Purpose:** Declares `dbghelp`/`imagehlp` symbol, module, source, stack-walk, and symbol-server APIs for debugger/tooling compatibility.
- **Important symbols/config:** Architecture aliasing (`_IMAGEHLP64` macro remaps), symbol options (`SYMOPT_*`), key structs (`SYMBOL_INFO`, `IMAGEHLP_MODULE64`, `STACKFRAME64`, `KDHELP64`), callbacks (`PSYM_ENUM*`, memory readers), symbol-server option flags (`SSRVOPT_*`), Wine extensions under `__WINESRC__`.
- **Dependencies:** `minidumpapiset.h`, PE headers/types, Win32 handles/strings, conditional 32/64-bit API mapping.
- **Integration role:** Primary public ABI for symbol loading/resolution and stack walking; foundational for debuggers, crash analyzers, and Wine diagnostic tools.
- **Risks:** Macro-based 32/64 redirection and ANSI/Unicode dual APIs are easy to misuse; struct size/version fields must be exact; option-flag behavior parity (especially symbol path/network/security) is compatibility-sensitive.
- **Study notes:** Track code paths by capability cluster: module load, symbol lookup, source mapping, stack walking, symsrv. Verify struct `SizeOfStruct` contracts in all callers.

## `sources/gaming/wine/include/dbinit.idl`
- **Purpose:** OLE DB initialization interface `IDBInitialize` contract.
- **Important symbols/config:** UUID `0c733a8b-...`; `Initialize`/`Uninitialize` with `Remote*` counterparts returning `IErrorInfo`.
- **Dependencies:** COM/OLE DB IDL basics.
- **Integration role:** Lifecycle gate for provider/data-source readiness and teardown.
- **Risks:** Incorrect state-machine behavior around repeated init/uninit calls can break provider interoperability.
- **Study notes:** Cross-check HRESULT/state transitions against OLE DB expectations, especially remote error propagation via `IErrorInfo`.

