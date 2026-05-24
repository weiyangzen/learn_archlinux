# Research: sources/gaming/wine/include/systemmediatransportcontrolsinterop.idl

Source group: `group-019952-2821f69e51ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/include/sqlext.h`
- **Purpose:** Main ODBC extension header for Wine; defines ODBC 2.x/3.x constants, attributes, info codes, type codes, capability bitmasks, and extension APIs.
- **Important symbols/config:** Heavy `#if (ODBCVER ...)` gating; `SQL_ATTR_*`, `SQL_DESC_*`, `SQL_CVT_*`, `SQL_FN_*`, `SQL_CA*`, `SQL_API_*`; compatibility aliases; `SQL_LEN_DATA_AT_EXEC()`, `SQL_LEN_BINARY_ATTR()`.
- **Dependencies/integration:** Includes `sql.h` and `sqlucode.h`; relies on typedefs/macros like `SQLHSTMT`, `SQLLEN`, `__MSABI_LONG`; declares core extension entry points (`SQLDriverConnect`, `SQLBindParameter`, `SQLSetPos`, etc.).
- **Risks/study notes:** Very ABI-sensitive macro map; ODBC version conditionals can silently change values/aliases; mixed legacy/modern constants make regressions easy when refactoring driver-manager compatibility.

## `sources/gaming/wine/include/sqltypes.h`
- **Purpose:** Canonical ODBC scalar/handle/structure typedef layer used by all SQL headers.
- **Important symbols/config:** Default `ODBCVER 0x0351`; defines `SQLCHAR/SQLWCHAR/SQLTCHAR`, handles (`SQLHENV/HDBC/HSTMT/HDESC`), width-dependent `SQLLEN/SQLULEN/SQLSETPOSIROW`, date/time/interval structs, `SQL_NUMERIC_STRUCT`, optional `SQLGUID`.
- **Dependencies/integration:** Base dependency for `sql.h`/`sqlext.h`/Unicode API headers; coordinates ANSI/Unicode and 32/64-bit layout.
- **Risks/study notes:** Type-width and packing mismatches are high-impact; `SQLWCHAR` selection depends on compiler macros; verify cross-toolchain behavior (MSVC/MinGW/clang).

## `sources/gaming/wine/include/sqlucode.h`
- **Purpose:** ODBC Unicode extension declarations (`...W` APIs) and wide SQL type constants.
- **Important symbols/config:** `SQL_WCHAR/SQL_WVARCHAR/SQL_WLONGVARCHAR`; `SQL_C_TCHAR` macro switching by `UNICODE`; wide variants for connect/metadata/statement APIs.
- **Dependencies/integration:** Includes `sqlext.h` (and indirectly base SQL types); supplies wide entry points used by ODBC clients expecting Unicode behavior.
- **Risks/study notes:** Include-order circularity is guarded but fragile; ensure A/W macro expectations match caller build flags.

## `sources/gaming/wine/include/srcrst.idl`
- **Purpose:** IDL for OLE DB `ISourcesRowset` interface used to enumerate data sources/enumerators.
- **Important symbols/config:** `DBSOURCETYPE` enums across OLE DB versions; `GetSourcesRowset` plus `RemoteGetSourcesRowset` with `[call_as]` marshalling shape.
- **Dependencies/integration:** Uses COM/OLE DB types (`IUnknown`, `REFIID`, `DBPROPSET`, `DBPROPSTATUS`, `IErrorInfo`); consumed by MIDL-generated proxies/stubs.
- **Risks/study notes:** Remote signature includes flattened property/status arrays; marshalling mismatches here break COM remoting compatibility.

## `sources/gaming/wine/include/srrestoreptapi.h`
- **Purpose:** System Restore API declarations and data structures.
- **Important symbols/config:** Event/type constants (`BEGIN_NESTED_SYSTEM_CHANGE`, `APPLICATION_INSTALL`), packed structs `RESTOREPOINTINFOA/W/EX`, `STATEMGRSTATUS`, APIs `SRSetRestorePointA/W`, `SRRemoveRestorePoint`.
- **Dependencies/integration:** Windows base types (`DWORD`, `INT64`, `FILETIME`, `WCHAR`), A/W macro aliasing via `WINELIB_NAME_AW`.
- **Risks/study notes:** `#pragma pack(push,1)` makes layout strict; wrong packing or string buffer expectations can corrupt interop.

## `sources/gaming/wine/include/sspi.h`
- **Purpose:** Full SSPI surface (credentials, contexts, buffers, package metadata, function table dispatch).
- **Important symbols/config:** `SecHandle` validity macros, `SecBuffer/SecBufferDesc`, credential/context APIs (`AcquireCredentialsHandle`, `InitializeSecurityContext`, `AcceptSecurityContext`), many `ISC_REQ/ASC_REQ` and `SECPKG_ATTR_*` flags, `SecurityFunctionTableA/W`.
- **Dependencies/integration:** Uses Win32 security primitives (`LUID`, `HANDLE`, `UNICODE_STRING`, `LARGE_INTEGER`); central to TLS/NTLM/Kerberos plumbing and providers exporting `InitSecurityInterface`.
- **Risks/study notes:** Contract-heavy ABI with many pointer-out params and flags; incorrect buffer types/attr IDs cause subtle auth failures; lifetime rules (`FreeContextBuffer`, handle invalidation) are critical.

## `sources/gaming/wine/include/stamp-h.in`
- **Purpose:** Build-stamp template placeholder (`timestamp`).
- **Dependencies/integration:** Typically expanded/generated during build scripts for change tracking.
- **Risks/study notes:** Minimal code risk; mainly relevant for reproducible-build and regeneration workflows.

## `sources/gaming/wine/include/stgprop.h`
- **Purpose:** Defines Storage property set GUID and property IDs.
- **Important symbols/config:** `PSGUID_STORAGE`, `PID_STG_*` constants (directory, classid, size, times, path, etc.).
- **Dependencies/integration:** Expects `PROPID` type from property-system headers; used when reading/writing structured storage metadata.
- **Risks/study notes:** Pure constants, but numeric ID drift would break metadata interpretation.

## `sources/gaming/wine/include/sti.h`
- **Purpose:** Still Image (STI) COM interface declarations (scanner/camera legacy subsystem).
- **Important symbols/config:** `CLSID_Sti`, `IID_IStillImageA/W`; `StiCreateInstanceA/W`; `IStillImageW` vtable methods for device enumeration/config/notifications; `STI_DEVICE_INFORMATIONW`.
- **Dependencies/integration:** COM base (`objbase.h`), GUID definitions, Winelib A/W dispatch macros.
- **Risks/study notes:** Interface completeness/versioning matters for legacy imaging apps; some methods are declared without `PURE` (implementation expectations should be checked).

## `sources/gaming/wine/include/storage.h`
- **Purpose:** Compatibility shim; marks `storage.h` obsolete and redirects to `objbase.h`.
- **Dependencies/integration:** Keeps older code compiling while centralizing storage COM definitions in `objbase.h`.
- **Risks/study notes:** Low runtime risk; cleanup target for deprecating legacy include paths.

## `sources/gaming/wine/include/strmif.idl`
- **Purpose:** Aggregator IDL for DirectShow/streaming interfaces.
- **Important symbols/config:** Imports base COM IDLs and includes `devenum.idl`, `axcore.idl`, `axextend.idl`, `dyngraph.idl`, `vmrender.idl`, `dvdif.idl`.
- **Dependencies/integration:** Acts as umbrella include for graph/media interface definitions in MIDL builds.
- **Risks/study notes:** Include order controls type visibility; failures usually appear as MIDL compile conflicts/missing symbols.

## `sources/gaming/wine/include/strongname.h`
- **Purpose:** CLR strong-name verification/token API declarations.
- **Important symbols/config:** Flags `SN_INFLAG_*`, `SN_OUTFLAG_WAS_VERIFIED`; APIs `StrongNameSignatureVerification`, `StrongNameSignatureVerificationEx`, `StrongNameTokenFromAssembly`.
- **Dependencies/integration:** Pulls `windows.h`, `wincrypt.h`, `ole2.h`, `corerror.h`; used by .NET/CLR hosting or tooling compatibility layers.
- **Risks/study notes:** Security-sensitive surface; behavior mismatches vs .NET expectations can cause false trust/failure decisions.

## `sources/gaming/wine/include/strsafe.h`
- **Purpose:** Safe string utility library (mingw-w64 style) with inline `StringCch*`/`StringCb*` APIs plus worker implementations.
- **Important symbols/config:** Flag model (`STRSAFE_IGNORE_NULLS`, `STRSAFE_FILL_ON_FAILURE`, etc.), error codes (`STRSAFE_E_*`), extensive A/W variants and `WINELIB_NAME_AW` aliases; optional external worker mode via `STRSAFE_LIB[_IMPL]`.
- **Dependencies/integration:** Depends on libc (`vsnprintf`, `vswprintf`, `memset`, stdio input) and `specstrings.h`; often included broadly by Win32 code.
- **Risks/study notes:** Large inline implementation means ODR/behavior consistency matters; subtle size-unit (`cch` vs `cb`) misuse is common; some EOF/insufficient-buffer paths deserve focused tests.

## `sources/gaming/wine/include/structuredquerycondition.idl`
- **Purpose:** Defines structured query condition enums used by search/query COM APIs.
- **Important symbols/config:** `CONDITION_TYPE` and `CONDITION_OPERATION` (`CT_*`, `COP_*`) enums.
- **Dependencies/integration:** Imports OLE/COM/property IDLs for broader query object model compatibility.
- **Risks/study notes:** Enum value stability is key for serialized/query-parsed interop.

## `sources/gaming/wine/include/svrapi.h`
- **Purpose:** Legacy server/share API struct definitions (LAN Manager style).
- **Important symbols/config:** Packed `share_info_1`, `share_info_50` with `LM20_NNLEN`, `SHPWLEN`-sized fields.
- **Dependencies/integration:** Includes `lmcons.h`, `lmerr.h`; used by old networking/admin code paths.
- **Risks/study notes:** `#pragma pack(push,1)` and old pointer-containing structs can be fragile across architectures.

## `sources/gaming/wine/include/synchapi.h`
- **Purpose:** Synchronization API declarations (WaitOnAddress + barrier wrappers).
- **Important symbols/config:** `WaitOnAddress`, `WakeByAddressAll/Single`; `SYNCHRONIZATION_BARRIER` aliases to `RTL_BARRIER`; barrier flags and lifecycle APIs.
- **Dependencies/integration:** Relies on NT RTL barrier type definitions from lower-level headers.
- **Risks/study notes:** Correct memory ordering semantics are outside this header but essential; misuse can produce rare race bugs.

## `sources/gaming/wine/include/sysinfoapi.h`
- **Purpose:** System information/time/version/computer-name API declarations and related structs.
- **Important symbols/config:** `SYSTEM_INFO`, `MEMORYSTATUSEX`, `COMPUTER_NAME_FORMAT`; functions for system directories, tick count, firmware table, logical processors, time APIs, computer name getters/setters.
- **Dependencies/integration:** Includes `minwindef.h`/`minwinbase.h`; exports many WinBase-style entry points with A/W aliases.
- **Risks/study notes:** Version/time APIs have compatibility quirks (`GetVersionEx` legacy behavior); structure packing and size initialization (e.g., `MEMORYSTATUSEX.dwLength`) are mandatory in callers.

## `sources/gaming/wine/include/systemmediatransportcontrolsinterop.idl`
- **Purpose:** WinRT interop interface to obtain system media transport controls for an HWND.
- **Important symbols/config:** `ISystemMediaTransportControlsInterop` with `GetForWindow(HWND, REFIID, void**)`.
- **Dependencies/integration:** Imports `inspectable.idl`; bridges classic Win32 window handles with WinRT media-control objects.
- **Risks/study notes:** `iid_is(riid)` out-parameter typing requires correct caller IID handling.

## `sources/gaming/wine/include/t2embapi.h`
- **Purpose:** TrueType embedding/load API declarations and related policy constants.
- **Important symbols/config:** Charset/license constants, `TTLOADINFO`/`TTEMBEDINFO`, callback types `READEMBEDPROC`/`WRITEEMBEDPROC`, APIs `TTLoadEmbeddedFont`, `TTDeleteEmbeddedFont`, `TTGetEmbeddingType`, enablement checks.
- **Dependencies/integration:** Uses GDI/Win32 types (`HDC`, `HANDLE`, `LPWSTR`); supports font embedding workflows and policy checks.
- **Risks/study notes:** Return values are custom (`E_*` macros), not COM `HRESULT`; callback and privilege handling need strict contract testing.

## `sources/gaming/wine/include/tapi.h`
- **Purpose:** Large Telephony API header covering line/phone handles, constants, structs, callbacks, and function prototypes.
- **Important symbols/config:** Extensive error/message/state flags (`LINEERR_*`, `LINECALLSTATE_*`, etc.), many variable-size structs with `dwTotalSize/dwNeededSize/dwUsedSize`, A/W APIs for line/phone operations.
- **Dependencies/integration:** Includes `windows.h`, `basetsd.h`, `oaidl.h`; core interface layer for legacy modem/PBX/telephony software compatibility.
- **Risks/study notes:** High complexity and legacy breadth; variable-offset buffer structs are error-prone; callback/event sequencing semantics are critical for correctness.

