# Research: sources/gaming/wine/include/ieautomation.idl

Source group: `group-019935-70f86d7c28cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/include/icu.h`
- **Purpose:** Wine-facing ICU C API surface header: core Unicode scalar/string types, hundreds of enums/constants, opaque ICU handle types, callback typedefs, and function prototypes across bidi, collation, normalization, regex, locale, formatting, conversion, calendars, spoofing, transliteration, etc.
- **Important symbols/config:** `UErrorCode` (central status contract), `UChar`/`UChar32`, `UVersionInfo`, many option enums (`UProperty`, `UScriptCode`, `UBlockCode`, `UDateFormatStyle`, `UColAttributeValue`, etc.), callback signatures (`UConverterToUCallback`, `URegexMatchCallback`), and `__cdecl` ABI on exported signatures.
- **Dependencies:** Requires Windows/Wine base typedefs/macros (`WCHAR`, `GUID`, `__cdecl`, `va_list`, integer typedefs). No implementation here; this is declaration-only.
- **Integration role:** Acts as the ABI contract between Wine components and ICU-backed implementations, enabling Unicode/locale-heavy Win32/COM behavior to map onto ICU primitives.
- **Risks:** Very high ABI/enum drift risk versus upstream ICU; wrong numeric enum values or calling convention breaks binary compatibility. Large aliasing/legacy enum mapping increases maintenance error potential.
- **Study notes:** Treat as canonical compatibility map, not logic. When debugging behavior, pair this with implementation stubs/wrappers and ICU versioning code paths.

### `sources/gaming/wine/include/idispids.h`
- **Purpose:** Defines selected `DISPID_*` constants used by COM `IDispatch` automation (notably IE/ambient properties/events).
- **Important symbols/config:** `DISPID_READYSTATE`, `DISPID_READYSTATECHANGE`, ambient DISPIDs (`...TRANSFERPRIORITY`, `...OFFLINEIFNOTCONNECTED`, `...SILENT`), guarded fallback definitions for `DISPID_AMBIENT_CODEPAGE` and `...CHARSET`.
- **Dependencies:** None beyond standard preprocessor; guarded to avoid duplicate macro definition conflicts.
- **Integration role:** Keeps dispatch ID values stable across host components and script/ActiveX automation handlers.
- **Risks:** Numeric mismatch with native expectations causes wrong property/event binding.
- **Study notes:** Small but compatibility-critical header; verify values against consumers before changing.

### `sources/gaming/wine/include/ieautomation.idl`
- **Purpose:** IDL contract for IE automation manager object creation.
- **Important symbols/config:** `INTERNETEXPLORERCONFIGURATION` flags (`HOST`, `WEB_DRIVER`, `WEB_DRIVER_EDGE`), `IInternetExplorerManager::CreateObject(...)`, coclass `InternetExplorerManager`.
- **Dependencies:** Imports `ocidl.idl`; relies on COM types (`IUnknown`, `REFIID`, `LPCWSTR`).
- **Integration role:** Defines COM activation/interop boundary for creating IE-related automation objects under different config modes.
- **Risks:** Flag semantics and returned interface identity must match expected COM server behavior; otherwise automation clients fail at runtime.
- **Study notes:** Key is interface UUID stability and `CreateObject` parameter contract.

### `sources/gaming/wine/include/iextag.idl`
- **Purpose:** IDL for `IClientCaps` automation interface (browser/client capability exposure).
- **Important symbols/config:** Many `propget` and method IDs (`javaEnabled`, `cookieEnabled`, language/platform/screen metrics, component version/query APIs), library `IEXTagLib`, coclass `ClientCaps`.
- **Dependencies:** Imports `oaidl.idl`, `ocidl.idl`; uses `IDispatch`, `BSTR`, `VARIANT_BOOL`.
- **Integration role:** Exposes IE-style capability object to script/COM clients using fixed dispatch IDs.
- **Risks:** DISPIDs and signature shape are compatibility-sensitive; returning inconsistent values can break feature-detection logic in legacy web content.
- **Study notes:** Focus on dispatch ID stability and BSTR/VARIANT lifetime correctness in implementations.

### `sources/gaming/wine/include/ifdef.h`
- **Purpose:** Windows network-interface definition header clone for interface IDs, status enums, LUID layout, physical address/location structs, and NDIS interface stats.
- **Important symbols/config:** `NET_LUID` bitfield layout, interface/admin/oper/media enums, `IF_COUNTED_STRING`, `IF_PHYSICAL_ADDRESS`, `NDIS_INTERFACE_INFORMATION`, many `NET_IF_*` constants.
- **Dependencies:** Includes `ipifcons.h`; depends on Win32 basic/network typedefs.
- **Integration role:** Base type layer used by higher-level IP helper/MIB APIs to represent interfaces consistently.
- **Risks:** Bitfield packing and struct layout are ABI-critical; macro placeholders like `NET_SET_UNSPECIFIED_NETWORK_GUID(x)` are no-op here and may surprise callers expecting behavior.
- **Study notes:** Verify packing/size against Windows headers for cross-arch correctness.

### `sources/gaming/wine/include/ifmib.h`
- **Purpose:** Defines classic interface MIB structs (`MIB_IFROW`, `MIB_IFTABLE`, `MIB_IFNUMBER`) for IP Helper-style API consumers.
- **Important symbols/config:** `MAX_INTERFACE_NAME_LEN`, `MAXLEN_PHYSADDR`, `MAXLEN_IFDESCR`, `MIB_IFROW` traffic/error counters and metadata.
- **Dependencies:** Includes `ifdef.h`; uses `INTERNAL_IF_OPER_STATUS` from dependent headers.
- **Integration role:** Data contract for enumerating/querying interface statistics.
- **Risks:** Fixed-size buffers and legacy 32-bit counters can truncate modern data; type mismatch of `INTERNAL_IF_OPER_STATUS` across headers would break ABI.
- **Study notes:** Treat as legacy compatibility structure; newer APIs may use richer 64-bit variants elsewhere.

### `sources/gaming/wine/include/iimgctx.idl`
- **Purpose:** IDL for `IImgCtx`, an image download/render context interface used by legacy IE/MSHTML paths.
- **Important symbols/config:** State/change bitmasks (`IMGCHG_*`, `IMGLOAD_*`, `IMGBITS_*`, etc.), download flags (`DWN_*`), callback `PFNIMGCTXCALLBACK`, rendering methods (`Draw`, `Tile`, `StretchBlt`).
- **Dependencies:** Imports `unknwn.idl`; uses GDI types (`HDC`, `RECT`, `SIZE`, `HPALETTE`), marked `local`.
- **Integration role:** Defines asynchronous image loading + paint integration boundary for document/rendering hosts.
- **Risks:** `local` interface and raw pointers/callbacks demand strict in-proc assumptions; state-bit interpretation mismatches can cause redraw or load-state bugs.
- **Study notes:** Implementation correctness centers on state transitions and callback ordering.

### `sources/gaming/wine/include/imagehlp.h`
- **Purpose:** Large Win32 ImageHlp/DbgHelp-style API declaration header: PE image handling, symbol loading, stack walking, source mapping, certificates, module/type inspection.
- **Important symbols/config:** `IMAGEAPI` import macro, `API_VERSION_NUMBER`, many option flags (`SYMOPT_*`, `UNDNAME_*`), key structs (`LOADED_IMAGE`, `STACKFRAME64`, `SYMBOL_INFO`, `IMAGEHLP_MODULE64`, etc.), ANSI/Wide + 32/64 API variants.
- **Dependencies:** Includes `wintrust.h`, `minidumpapiset.h`; relies on PE/NT types and debug structures from Windows headers.
- **Integration role:** Compatibility surface for debuggers, crash tooling, symbolication, and PE manipulation in Wine.
- **Risks:** Very high ABI complexity; mixed legacy/new APIs, A/W and 32/64 variants, variable-length structs, callback contracts, and struct `SizeOfStruct` requirements are common failure points.
- **Study notes:** When implementing/calling, always initialize size/version fields and select matching A/W + pointer-width path.

### `sources/gaming/wine/include/ime.h`
- **Purpose:** Legacy IME interface/header (older message-oriented API surface, partly from mingw public-domain definitions).
- **Important symbols/config:** `IMESTRUCT`, `UNDETERMINESTRUCT`, `STRINGEXSTRUCT`; many `IME_*`, `IR_*`, `WM_IME*`, `VK_DBE_*` constants; `SendIMEMessageExA/W`.
- **Dependencies:** Basic Win32 types/macros; compatibility with classic IME message model.
- **Integration role:** Supports older IME message protocols and mode/control constants used by legacy apps.
- **Risks:** Regional conditionals (`#ifdef KOREA`) change constant semantics; overlaps with modern IMM32 concepts can cause confusion if mixed incorrectly.
- **Study notes:** Best treated as legacy compatibility layer; prefer IMM32 APIs where applicable.

### `sources/gaming/wine/include/imm.h`
- **Purpose:** Public IMM32 API declarations for input method management.
- **Important symbols/config:** Core handles (`HIMC`, `HIMCC`), candidate/composition/menu structs, extensive `GCS_*`, `IME_CMODE_*`, `IMN_*`, `IMR_*`, hotkey and property constants, and full `Imm*` function surface.
- **Dependencies:** Win32 USER/GDI types; uses A/W macro dispatch (`WINELIB_NAME_AW`, `DECL_WINELIB_TYPE_AW`).
- **Integration role:** Main app-facing IME API contract for context handling, composition, candidate UI, registration, and notification flows.
- **Risks:** A/W mixing, buffer-size contracts, and stateful IME context ownership are common bug sources; many APIs depend on precise message sequencing with window thread context.
- **Study notes:** Track composition lifecycle (`GCS_*`, `WM_IME_*`) and context acquisition/release discipline (`ImmGetContext`/`ImmReleaseContext`).

### `sources/gaming/wine/include/immdev.h`
- **Purpose:** Lower-level/developer IMM internals and IME-provider entrypoints.
- **Important symbols/config:** Internal structs (`INPUTCONTEXT`, `COMPOSITIONSTRING`, `GUIDELINE`, `CANDIDATEINFO`, `TRANSMSGLIST`), IMCC/IMC lock/manage APIs, IME engine callbacks (`ImeInquire`, `ImeProcessKey`, `NotifyIME`, etc.).
- **Dependencies:** Assumes `imm.h`/Win32 IME types and structures are available.
- **Integration role:** Bridge between IMM manager and IME module implementations; exposes memory-handle and context internals not typically used by apps.
- **Risks:** Struct binary layout and lock-count semantics are fragile; duplicated constants (`NI_*`) must stay aligned with `imm.h`.
- **Study notes:** Critical for engine/runtime integration; validate reallocation/locking patterns for `HIMCC` buffers carefully.

### `sources/gaming/wine/include/imnact.idl`
- **Purpose:** COM IDL for account-management interfaces (historically Internet Mail/News style account manager).
- **Important symbols/config:** `SMTPAUTHTYPE`, max-length constants (`CCHMAX_*`), interfaces `IImnAccountManager`, `IImnAccountManager2`, `IImnAccount`, `IPropertyContainer`, enum/account advisory interfaces, plus exported helper prototypes in `cpp_quote`.
- **Dependencies:** Imports `objidl.idl`; relies on COM, Win32 string/window/message types.
- **Integration role:** Defines automation/configuration object model for creating/enumerating/editing mail/news/directory service accounts.
- **Risks:** ANSI-string-heavy interface (`LPSTR`) and fixed-size conventions are error-prone; property tag/type handling must remain consistent across implementations.
- **Study notes:** Understand inheritance chain (`IPropertyContainer` -> `IImnAccount`) and manager/enumerator lifecycle before touching implementation.

